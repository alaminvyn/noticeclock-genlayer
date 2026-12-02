# NoticeClock

NoticeClock is a standalone GenLayer Intelligent Contract for a bilateral service obligation. A supplier can request a pause when a required client dependency blocks acceptance testing. The client can submit a response that clears the blocker. The agreement defines eligible dependencies in advance, and the deadline extension has a fixed upper bound.

The contract uses GenLayer because deciding whether a narrative establishes a qualifying blocker or supplies a complete response calls for judgment. Each validator independently classifies the same frozen policy and evidence as `APPROVE`, `REJECT`, or `INSUFFICIENT`. A single JSON `verdict` field carries the token to avoid truncated text responses observed on Studio. Authorization, state transitions, timestamps, and arithmetic run deterministically. Only an agreed `APPROVE` changes the clock or a blocker. [GenLayer nondeterminism](https://docs.genlayer.com/developers/intelligent-contracts/features/non-determinism)

## How the clock works

One contract instance represents one obligation. The constructor freezes the two role addresses, base deadline, total extension cap, policy, and up to eight eligible dependencies. Each dependency can move from `UNUSED` to `ACTIVE` to `RESOLVED` once.

The first active blocker starts a pause. Additional blockers share that interval. The final resolution settles it once. For a read at time `t`, credited extension is the settled total plus the smaller of the current pause's elapsed time and the remaining cap. The effective deadline is the base deadline plus credited extension. The clock resumes at the cap even if blockers are active. At `t >= effective_deadline`, the agreement is expired and write methods reject. A fresh read derives status without a scheduled transaction.

| Method | Behavior |
|---|---|
| `open_blocker(dependency_id, evidence, expected_revision)` | The obligated party submits a claim about an unused eligible dependency. |
| `resolve_blocker(dependency_id, response, expected_revision)` | The designated counterparty submits a response tied to the active blocker and its original claim. |
| `get_agreement()` | Returns the frozen parties, deadlines, policy, and dependencies. |
| `get_clock()` | Returns the as-of time, deadlines, extension accounting, active count, revision, and derived status. |
| `get_blocker(dependency_id)` | Returns the requirement, lifecycle, approved claim, and transition timestamps. |

An agreed negative verdict returns `changed: false` and preserves the revision. Operational and validation failures surface as failed execution. See the [reviewer guide](REVIEWER_GUIDE.md) for exact inputs and the [verification evidence](VERIFICATION_EVIDENCE.md) for observed results.

## Run locally

The contract targets GenVM v0.4 with runner `py-genlayer:kzybg95x1gn21dw72m7hyg0maaap04n4nx55j9yt6fkdqxtz6bz0`. Use Python 3.12.16 with the pinned packages in [requirements.txt](requirements.txt).

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
GENVM_VERSION=v0.6.0-rc14 .venv/bin/genvm-lint check contracts/notice_clock.py --json
GENVM_VERSION=v0.6.0-rc14 .venv/bin/python -m pytest -q tests/direct
```

`genvm-linter` 0.11.1rc2 reports E014 for `@gl.storage.allow`. The pinned runner requires this decorator and SDK validation passes. A different lint warning or a validation error needs investigation. [Official GenLayer skills](https://skills.genlayer.com/)

## Deploy on Hosted Studionet

Use GenLayer Studio on chain `61999`. Import [notice_clock.py](contracts/notice_clock.py) and use the constructor inputs in the [reviewer guide](REVIEWER_GUIDE.md). Keep normal consensus mode. Run unsigned checks first with `scripts/studio.py preflight`. Signed deployment and demonstration require separate owner authorization. The helper script only uses read-only RPCs and unsigned simulation. [GenLayer Studio](https://docs.genlayer.com/developers/intelligent-contracts/tools/genlayer-studio)

Hosted Studionet uses simulated consensus and temporary state. The pinned runner exposes the execution timestamp through `gl.message.raw["datetime"]`. Trusted production timestamp provenance and Builder eligibility for a Studio deployment alone remain unconfirmed. Signatures attribute evidence to an account. Undisclosed facts remain unverified. See [SECURITY.md](SECURITY.md).
