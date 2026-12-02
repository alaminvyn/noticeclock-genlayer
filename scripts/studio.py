"""Unsigned preflight and readback for NoticeClock on Hosted Studionet."""

import argparse
import base64
import binascii
import hashlib
import json
import re
from pathlib import Path

import requests
from eth_utils import is_address, to_checksum_address
from genlayer_py.abi import calldata
from genlayer_py.abi.transactions import serialize
from genlayer_py.contracts.utils import make_calldata_object
from genlayer_py.types import CalldataAddress


ROOT = Path(__file__).resolve().parents[1]
ENDPOINT = "https://studio.genlayer.com/api"
CHAIN_ID = 61999
ZERO = "0x" + "0" * 40


def safe_user_error(receipt):
    try:
        result = base64.b64decode(receipt.get("result", ""), validate=True)
        if result[:1] == b"\x01":
            label = result[1:].decode("ascii")
            if re.fullmatch(r"[A-Z_]{1,60}(:[A-Z_]{1,25})?", label):
                return label
    except (TypeError, binascii.Error, UnicodeError):
        pass
    return None


def rpc(method, *params):
    response = requests.post(
        ENDPOINT,
        json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
        timeout=(10, 90),
    )
    response.raise_for_status()
    payload = response.json()
    if "error" in payload:
        error = payload["error"]
        receipt = (error.get("data") or {}).get("receipt") or {}
        detail = safe_user_error(receipt)
        message = error["message"].splitlines()[0][:160]
        raise RuntimeError(f"{method}: {message}" + (f" ({detail})" if detail else ""))
    return payload["result"]


def address(text):
    if not is_address(text) or not text.startswith("0x") or text.lower() == ZERO:
        raise argparse.ArgumentTypeError("provide a nonzero hexadecimal address")
    return to_checksum_address(text)


def call_data(method, args):
    return serialize([calldata.encode(make_calldata_object(method, args)), b"\x00"])


def deploy_call(source, sender, args):
    constructor = calldata.encode(make_calldata_object(args=args))
    return {
        "type": "deploy",
        "from": sender,
        "to": ZERO,
        "data": serialize([source, constructor, b"\x00"]),
    }


def quote(call):
    response = rpc("sim_estimateTransactionFees", call)
    execution = response["receipt"].get("execution_result")
    if execution != "SUCCESS":
        raise RuntimeError(f"unsigned simulation execution result: {execution!r}")
    fee_wei = int(response["recommendedPreset"]["feeValue"])
    if fee_wei <= 0:
        raise RuntimeError("Studio returned an invalid fee deposit")
    return {"execution": execution, "deposit_wei": fee_wei}


def rehearsal_source(source, demo, index):
    # A predeployment write needs state. Add a constructor-only scenario in memory.
    # The exact deployable source is separately simulated, without an epilogue.
    write = demo["writes"][index]
    dependency, evidence, revision = write["args"]
    setup = ""
    if revision:
        if revision not in (1, 2):
            raise ValueError("rehearsal expects one or two active blockers")
        approved_claims = [demo["writes"][i]["args"][:2] for i in (0, 3)][:revision]
        setup = f"""
        for dependency_id, claim in {approved_claims!r}:
            blocker = self._get_blocker(dependency_id)
            self.blockers[dependency_id] = Blocker(blocker.requirement, "ACTIVE", claim, u64(now), u64(0))
        self.active_count = u64({revision})
        self.pause_started_at = u64(now)
        self.revision = u64({revision})
"""
    exercise = f"""
        outcome = self.{write['method']}({dependency!r}, {evidence!r}, {revision})
        if outcome["verdict"] != {write['expected']!r}:
            raise gl.vm.UserError("UNEXPECTED_REHEARSAL_VERDICT:" + outcome["verdict"])
"""
    anchor = b"\n    def _as_of(self) -> int:"
    if source.count(anchor) != 1:
        raise RuntimeError("Could not locate the exact constructor rehearsal insertion point")
    return source.replace(anchor, (setup + exercise).encode() + anchor, 1)


def preflight(obligated, counterparty):
    if obligated == counterparty:
        raise ValueError("two distinct role addresses are required")
    source = (ROOT / "contracts" / "notice_clock.py").read_bytes()
    sample = json.loads((ROOT / "fixtures" / "demo.json").read_text())
    schema = rpc("gen_getContractSchemaForCode", "0x" + source.hex())
    block = rpc("eth_getBlockByNumber", "latest", False)
    base_deadline = int(block["timestamp"], 16) + sample["base_deadline_offset_seconds"]
    constructor_args = [
        CalldataAddress(obligated), CalldataAddress(counterparty), base_deadline,
        sample["extension_cap"], sample["policy"], sample["dependencies"],
    ]
    result = {
        "sha256": hashlib.sha256(source).hexdigest(),
        "schema_methods": sorted(schema["methods"]),
        "balances_wei": {
            role: int(rpc("eth_getBalance", account, "latest"), 16)
            for role, account in (("obligated", obligated), ("counterparty", counterparty))
        },
        "network_timestamp": int(block["timestamp"], 16),
        "simulated_base_deadline": base_deadline,
        "default_deposit_wei": int(rpc("sim_getFeeConfig")["defaultFees"]["feeValue"]),
        "deployment": quote(deploy_call(source, obligated, constructor_args)),
    }
    print(json.dumps(result), flush=True)
    failures = []
    for index, name, sender in (
        (0, "opening_approval", obligated),
        (1, "false_excuse_rejection", obligated),
        (2, "insufficient_evidence", obligated),
        (4, "partial_resolution_rejection", counterparty),
        (5, "resolution_approval", counterparty),
    ):
        scenario = rehearsal_source(source, sample, index)
        try:
            result = quote(deploy_call(scenario, sender, constructor_args))
        except RuntimeError as error:
            result = {"error": str(error)}
            failures.append(name)
        print(json.dumps({name: result}), flush=True)
    if failures:
        raise SystemExit("Unsuccessful write rehearsals: " + ", ".join(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    pre = commands.add_parser("preflight")
    pre.add_argument("obligated", type=address)
    pre.add_argument("counterparty", type=address)
    view = commands.add_parser("view")
    view.add_argument("contract", type=address)
    view.add_argument("method", choices=("get_agreement", "get_clock", "get_blocker"))
    view.add_argument("args", nargs="*")
    receipt = commands.add_parser("receipt")
    receipt.add_argument("tx_hash")
    compare = commands.add_parser("code-hash")
    compare.add_argument("contract", type=address)
    target = commands.add_parser("quote-write")
    target.add_argument("contract", type=address)
    target.add_argument("sender", type=address)
    target.add_argument("step", type=int, choices=range(1, 8))
    options = parser.parse_args()

    chain_id = int(rpc("eth_chainId"), 16)
    if chain_id != CHAIN_ID:
        raise RuntimeError(f"Expected chain {CHAIN_ID}, got {chain_id}")

    if options.command == "preflight":
        preflight(options.obligated, options.counterparty)
        return
    if options.command == "view":
        result = rpc("gen_call", {
            "type": "read", "from": ZERO, "to": options.contract,
            "status": "finalized", "data": call_data(options.method, options.args),
        })
        result = calldata.decode(bytes.fromhex(result.removeprefix("0x")))
    elif options.command == "receipt":
        tx = rpc("gen_getStudioTransactionByHash", options.tx_hash, True)
        consensus = tx.get("consensus_data") or {}
        result = {
            "hash": tx.get("tx_id"),
            "status": tx.get("status"),
            "execution_result": tx.get("txExecutionResultName"),
            "to_address": tx.get("recipient"),
            "from_address": tx.get("sender"),
            "created_timestamp": tx.get("created_timestamp"),
            "execution_mode": tx.get("execution_mode"),
            "votes": consensus.get("votes"),
            "leader_executions": [
                execution_summary(item)
                for item in consensus.get("leader_receipt", [])
                if item.get("mode") == "leader"
            ],
            "fees": tx.get("fees"),
        }
    elif options.command == "code-hash":
        deployed = rpc("gen_getContractCode", options.contract)
        code = bytes.fromhex(deployed[2:]) if deployed.startswith("0x") else base64.b64decode(deployed, validate=True)
        result = {"sha256": hashlib.sha256(code).hexdigest()}
    else:
        sample = json.loads((ROOT / "fixtures" / "demo.json").read_text())
        write = sample["writes"][options.step - 1]
        result = quote({
            "type": "write", "from": options.sender, "to": options.contract,
            "status": "finalized", "data": call_data(write["method"], write["args"]),
        })
    print(json.dumps(result, indent=2))


def execution_summary(receipt):
    raw = base64.b64decode(receipt.get("result") or "", validate=True)
    result = {"execution": receipt.get("execution_result")}
    if raw[:1] == b"\x00" and len(raw) > 1:
        result["return_value"] = calldata.decode(raw[1:])
    elif error := safe_user_error(receipt):
        result["error"] = error
    return result


if __name__ == "__main__":
    main()
