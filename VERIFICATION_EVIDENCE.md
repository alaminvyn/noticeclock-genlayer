# NoticeClock verification evidence

**Status** Local implementation and unsigned Studio preflight verified. One approved deployment attempt finalized with an execution error. Its actual deposit exceeded both monitored thresholds, so the seven demonstration writes were halted before submission. Public GitHub publication requires separate approval.

**Source SHA-256** `9c560e2fb2bd46ac22cb6ee604ef3790a63107bd671f81193b151ac09c7db3e6`

**Environment** Python 3.12.16, `genlayer-py` 0.19.2, `genlayer-test` 0.30.2, `genvm-linter` 0.11.1rc2, GenVM v0.4, Hosted Studionet v0.123.3 chain 61999. The exact source loaded under the runner pinned in [notice_clock.py](contracts/notice_clock.py).

## Verification matrix

| Scenario | Controlled local tests | Unsigned Hosted Studio | Finalized NoticeClock |
|---|---|---|---|
| Constructor and frozen roles and rules | Pass | Exact-source schema and typed constructor passed | Failed during browser submission |
| Eligible claim and complete response | Pass | Both rehearsals returned the expected `APPROVE` | Unverified |
| False excuse, insufficient evidence, partial response | Pass | Rehearsals returned `REJECT`, `INSUFFICIENT`, and `REJECT` | Unverified |
| Concurrent blockers and one connected pause | Pass | Partial-resolution rehearsal starts with two active blockers | Unverified |
| Cap exhaustion, equal seconds, exact expiry, backward time, overflow | Pass | Covered locally | Unverified |
| Role separation, duplicate and stale requests, immutable agreement | Pass | Covered locally | Unverified |
| Wrong model format, provider failure, disagreement, unchanged protected state | Pass | Earlier text-format rehearsal failed closed on `REJEC`. Final rehearsals verified the single-field JSON transport. | Unverified |

**Local overlap calculation.** Controlled fixture timestamps are seconds after the initial context. Blocker A spans `[10, 21)` and blocker B spans `[15, 31)`. Their union is `[10, 31)`, or **21 seconds**. The test checked that final `settled_extension` and `credited_extension` were both 21, `effective_deadline` advanced by 21 seconds, and active count went to zero. The finalized Studio overlap remains pending.

**Local validation.** 22 direct cases passed. SDK validation found six constructor arguments, three views, and two writes. The only lint finding was documented E014 on the `@gl.storage.allow` dataclass.

**Hosted validation.** The deployed code readback and `FINALIZED` receipt path were checked against an existing public pinned contract. The exact NoticeClock schema and constructor loaded unsigned. Representative writes used in-memory constructor harnesses with synthetic starting state, the same write methods, and normal runtime clock settings. These rehearsals provide leader execution and fee estimates. The local tests separately replayed the validator. [Finalized public sample](https://explorer-studio.genlayer.com/tx/0x5ce7203caa90f45e256d738ac5981fbfec9e5c97a723f64fcea9e30e0978baa8)

## Unsigned fee estimates

| Simulation | Recommended deposit in Studio GEN |
|---|---:|
| Exact NoticeClock constructor | 0.000094746300002588 |
| Eligible opening | 0.000094818300002588 |
| False excuse | 0.000094817700002588 |
| Insufficient evidence | 0.000094846500002588 |
| Partial resolution | 0.000094821000002588 |
| Complete resolution | 0.000094825800002588 |

The write estimates include constructor harness overhead. The deployment estimate was refreshed immediately before the attempt with the same source, roles, policy, dependencies, and `1796223001` base deadline. It encoded the roles as addresses. The revised authorization accepted Studio’s automatic fee re-estimation and specified monitored thresholds of `0.01` Studio GEN per transaction and `0.08` Studio GEN total.

## Finalized deployment attempt

| Field | Observed value |
|---|---|
| Network and mode | Hosted Studionet `61999`, Normal (Full Consensus) |
| Transaction | [`0xf1335b2a06054ac1493c065bed7b6340b3f16746453e5348c9fa452badd1a772`](https://explorer-studio.genlayer.com/tx/0xf1335b2a06054ac1493c065bed7b6340b3f16746453e5348c9fa452badd1a772) |
| Attempted address | `0x08968832aec168D38728d152BA32a4cF510686AE` |
| Sender | `0x7803ED85da1f3F798fF817f9B97bc91157ce45e6` |
| Recorded runtime timestamp | `1796219512`, December 2, 2026 at 19:51:52 Dhaka time. Receipt has no simulator datetime override. |
| Lifecycle and execution | `FINALIZED`, `FINISHED_WITH_ERROR`. Recorded votes show three agree and two idle. |
| Actual deposit | `0.100000000000010352` Studio GEN, above both thresholds |
| Refund and net fee | `0.099921372000009529` Studio GEN refunded. `0.000078628000000823` Studio GEN charged. |
| Verified source | The submitted source SHA-256 matched the tested source exactly. |
| Finalized readback | Both deployed code and `get_clock` returned “Contract not found.” |

The decoded submission contained integer values in the two role arguments. GenVM reported `AttributeError: 'int' object has no attribute 'as_bytes'` when the constructor tried to store an `Address`. The unsigned check used SDK-encoded addresses and missed the browser’s encoding. Studio’s published deployment flow catches a failed constructor fee simulation and falls back to a generic SDK fee estimate, consistent with the higher deposit. [Studio calldata parser](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/frontend/src/calldata/parser.ts#L52) · [Studio deploy fee fallback](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/frontend/src/hooks/useContractQueries.ts#L342)

Account history confirmed exactly one new transaction across the two approved accounts. The original owner account ending in `45e6` remains selected in Brave. The seven writes, their actual verdicts, clock resumption, and runtime overlap accounting remain unverified. Any fresh deployment requires separate approval and an unsigned check of the browser-equivalent typed calldata and current fee behavior.

## Quality review

| Criterion | Status |
|---|---|
| Originality, practical utility, and independent semantic design | PASS |
| Deterministic accounting, bounded overlap and cap, exact expiry, and read behavior | PASS in controlled tests |
| Sender authentication, atomic state integrity, and failure handling | PASS in controlled tests |
| Timestamp trust boundaries and known limitations documented | PASS |
| Reproducible tests, runner pin, unsigned constructor, and representative scenarios | PASS |
| NoticeClock deployment and finalized state readback | FAIL, the attempt finalized with an execution error |
| Finalized positive and negative verdicts, insufficient verdict, and live overlap | PARTIAL, unsigned and controlled local evidence available |
| Published source consistency, anonymous reviewer access, and final submission accuracy | PARTIAL, local guides and draft available |

## Evidence required for a successful demonstration

Record chain ID, deployed address, each transaction's explorer link, lifecycle status, GenVM result, business verdict, recorded runtime timestamp, validator votes where available, observed fees, and finalized views. Independently calculate the live interval from the first opening and last resolution using the formula in the [reviewer guide](REVIEWER_GUIDE.md). Builder eligibility for a Studio deployment alone and trusted production timestamp provenance remain unconfirmed.
