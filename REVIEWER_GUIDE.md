# Reviewer guide

## Reproduce the synthetic agreement

Use two different Studio accounts. Assign the supplier as `obligated_party` and the client as `counterparty`. Use a `base_deadline` equal to the current Hosted Studio RPC timestamp plus `3600` seconds, and set `extension_cap` to `1800` seconds. Copy the `policy` string and `dependencies` object from [fixtures/demo.json](fixtures/demo.json) exactly. The preflight helper calculates a fresh example deadline. For an approved deployment, recalculate the deadline before entering the constructor arguments.

```sh
.venv/bin/python scripts/studio.py preflight "$SUPPLIER" "$CLIENT"
```

This runs the exact constructor and separate write rehearsals with synthetic state. The write rehearsals use an unsigned constructor harness built in memory. Use the pinned [contract source](contracts/notice_clock.py) for deployment.

Use `addr#` followed by the 40 hexadecimal characters after `0x` for both Studio role fields. The corrected deployment verified the browser-equivalent address types and exact constructor bytes before submission. The standard Studio form automatically re-estimates fees. See the [verification evidence](VERIFICATION_EVIDENCE.md) for both attempts and the fee reconciliation.

## Replay the expected workflow

Enter each method and argument exactly as listed in the `writes` array of [fixtures/demo.json](fixtures/demo.json). Wait for each receipt to reach `FINALIZED` and verify successful GenVM execution and the actual return verdict. Read `get_clock` and the affected blocker against finalized state after every action.

| Step | Role and action | Expected verdict | Expected revision and clock effect |
|---:|---|---|---|
| 1 | Supplier opens `staging` for inactive reviewer access | `APPROVE` | 1, one blocker active, pause begins |
| 2 | Supplier requests a `spec` extension for a staffing delay | `REJECT` | 1, pause state and its start preserved |
| 3 | Supplier supplies an ambiguous `spec` notice | `INSUFFICIENT` | 1, pause state and its start preserved |
| 4 | Supplier opens `spec` because only an unsigned draft arrived | `APPROVE` | 2, two blockers share the existing pause |
| 5 | Client supplies only part of the `staging` fix | `REJECT` | 2, two active blockers |
| 6 | Client supplies the complete `staging` fix | `APPROVE` | 3, `spec` remains active and the pause continues |
| 7 | Client supplies signed `NC-V2` criteria | `APPROVE` | 4, zero active blockers and settled extension |

The expected `PAUSED` states assume the cap still has room. Fresh views can show a greater provisional extension while an existing pause continues, even after a rejected write. Compare the revision, lifecycle, active count, pause start, and settled extension to verify that a rejection made no state changes.

## Check finalized state and time

```sh
.venv/bin/python scripts/studio.py receipt "$TX_HASH"
.venv/bin/python scripts/studio.py view "$CONTRACT" get_agreement
.venv/bin/python scripts/studio.py view "$CONTRACT" get_clock
.venv/bin/python scripts/studio.py view "$CONTRACT" get_blocker staging
.venv/bin/python scripts/studio.py view "$CONTRACT" get_blocker spec
.venv/bin/python scripts/studio.py code-hash "$CONTRACT"
shasum -a 256 contracts/notice_clock.py
```

`view` uses `gen_call` with `status: finalized`. `as_of` is the time of the fresh view. `opened_at` and `resolved_at` are integer UTC Unix seconds from their original write executions. Independently compute `min(extension_cap, spec.resolved_at - staging.opened_at)` for this connected interval. Compare it with `settled_extension` and verify `effective_deadline = base_deadline + settled_extension`. Confirm the code digests match. [Hosted Studio Explorer](https://explorer-studio.genlayer.com/)

The corrected deployment and all seven writes finalized successfully. The final resolution credited 471 seconds, set the effective deadline to `1796224031`, and left both blockers resolved at revision 4. A later clock view evaluates status at its own `as_of` timestamp. [Hosted Studio contract](https://explorer-studio.genlayer.com/address/0x03DE73621F0eA60C88Ec25f7Eadf02926aB38747) · [Full receipt and accounting evidence](VERIFICATION_EVIDENCE.md)
