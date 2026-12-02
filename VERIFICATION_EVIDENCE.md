# NoticeClock verification evidence

**Status** The corrected deployment and all seven demonstration writes finalized successfully on Hosted Studionet `61999`. [Public NoticeClock repository](https://github.com/alaminvyn/noticeclock-genlayer)

**Source SHA-256** `9c560e2fb2bd46ac22cb6ee604ef3790a63107bd671f81193b151ac09c7db3e6`

**Environment** Python 3.12.16, `genlayer-py` 0.19.2, `genlayer-test` 0.30.2, `genvm-linter` 0.11.1rc2, GenVM v0.4, Hosted Studionet v0.123.3 chain 61999. The exact source loaded under the runner pinned in [notice_clock.py](contracts/notice_clock.py).

## Verification matrix

| Scenario | Controlled local tests | Unsigned Hosted Studio | Finalized NoticeClock |
|---|---|---|---|
| Constructor and frozen roles and rules | Pass | Exact Studio parser and SDK produced two typed addresses. Constructor simulation passed. | Corrected deployment and finalized readback passed |
| Eligible claim and complete response | Pass | Both rehearsals returned the expected `APPROVE` | Pass, two openings and two resolutions |
| False excuse, insufficient evidence, partial response | Pass | Rehearsals returned `REJECT`, `INSUFFICIENT`, and `REJECT` | Pass, all three preserve protected state |
| Concurrent blockers and one connected pause | Pass | Partial-resolution rehearsal starts with two active blockers | Pass, 471 seconds credited for the union |
| Cap exhaustion, equal seconds, exact expiry, backward time, overflow | Pass | Covered locally | Exact boundaries covered locally |
| Role separation, duplicate and stale requests, immutable agreement | Pass | Covered locally | Both approved roles used. Unauthorized and stale submissions covered locally. |
| Wrong model format, provider failure, disagreement, unchanged protected state | Pass | Earlier text-format rehearsal failed closed on `REJEC`. Final rehearsals verified the single-field JSON transport. | Negative verdicts preserved state. The second opening finalized despite one disagreement. Failure cases remain covered locally. |

**Local overlap calculation.** Controlled fixture timestamps are seconds after the initial context. Blocker A spans `[10, 21)` and blocker B spans `[15, 31)`. Their union is `[10, 31)`, or **21 seconds**. The test checked that final `settled_extension` and `credited_extension` were both 21, `effective_deadline` advanced by 21 seconds, and active count went to zero.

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

## Previous failed deployment attempt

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

Account history confirmed exactly one new transaction across the two approved accounts during this attempt. Its deposit and refund are tracked separately below.

## Corrected deployment and finalized state

Studio v0.123.3 accepts a typed address as `addr#` followed by the 40 hexadecimal characters after `0x`. The unsigned check ran Studio's published constructor field decoder and calldata parser with its exact `genlayer-js` 2.1.0 revision `12e4fa4784b11cb05d8cff2ca73f224e0b916b7a`. Both role values decoded as `CalldataAddress` with the correct addresses. An independent GenLayer Python decode returned the same address types and values. Hosted Studio accepted the resulting unsigned constructor simulation. The fresh transaction's submitted constructor calldata matched the verified bytes exactly, and the submitted and deployed source SHA-256 matched the tested digest. [Studio constructor form decoder](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/frontend/src/components/Simulator/ContractParams.ts) · [Studio calldata parser](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/frontend/src/calldata/parser.ts#L58)

| Field | Observed value |
|---|---|
| Network and mode | Hosted Studionet `61999`, Normal (Full Consensus) |
| Transaction | [`0xbf60961ed98fd1ad219d76cce0e955f2c3a1541d4fe3588a3a3cebbf2e257f90`](https://explorer-studio.genlayer.com/tx/0xbf60961ed98fd1ad219d76cce0e955f2c3a1541d4fe3588a3a3cebbf2e257f90) |
| Contract | [`0x03DE73621F0eA60C88Ec25f7Eadf02926aB38747`](https://explorer-studio.genlayer.com/address/0x03DE73621F0eA60C88Ec25f7Eadf02926aB38747) |
| Recorded runtime timestamp | `1796220032`, December 2, 2026 at 20:00:32 Dhaka time. No simulator datetime override. |
| Lifecycle and execution | `FINALIZED`, `FINISHED_WITH_RETURN`. Three agree votes and two idle. |
| Finalized readback | Both approved roles, frozen policy and dependencies, revision `0`, status `RUNNING`, two unused blockers, zero active blockers and credited extension. |
| Deadline and cap | Base and effective deadline `1796223560`, December 2, 2026 at 20:59:20 Dhaka time. Extension cap `1800` seconds. |

### Gross deposits, refunds, and net fees

The corrected run's monitored thresholds were `0.11` Studio GEN per transaction and `0.88` Studio GEN total. All eight observed deposits matched their unsigned quotes. The largest was `0.000094746300002588` Studio GEN.

| Scope | Gross deposits | Refunds | Net fees |
|---|---:|---:|---:|
| Previous failed deployment | 0.100000000000010352 | 0.099921372000009529 | 0.000078628000000823 |
| Corrected run, one deployment and seven writes | 0.000757604700020704 | 0.000128171450014120 | 0.000629433250006584 |
| Cumulative | 0.100757604700031056 | 0.100049543450023649 | 0.000708061250007407 |

### Brave transport recovery

The initial write and its first retry failed before reaching Studio with `net::ERR_QUIC_PROTOCOL_ERROR.QUIC_TOO_MANY_RTOS` and `TypeError: Failed to fetch`. Both left the owner's latest and pending nonce at `14`. After the owner disabled QUIC and restarted Brave, a browser `get_clock` read, RPC chain check, nonce checks, and transaction history confirmed the deployment still had revision `0` and there was no duplicate. The next authorized attempt succeeded. Final latest and pending nonces were `18` for the owner and `3` for the counterparty, consistent with exactly one deployment and seven writes. The original owner account ending in `45e6` was restored.

## Finalized demonstration writes

All seven receipts reached `FINALIZED` and `FINISHED_WITH_RETURN` in Normal (Full Consensus) mode. Each verdict's `evaluated_at` matched its recorded transaction timestamp, and none used a simulator timestamp override. All received three agree votes. The second opening also received one disagree and one idle, while the other six each recorded two idle.

| Scenario and receipt | Runtime timestamp (Unix seconds) | Verdict | Finalized revision / active blockers / clock | Actual deposit (Studio GEN) |
|---|---:|---|---|---:|
| [1. Open `staging`](https://explorer-studio.genlayer.com/tx/0x62ec991967d1cdb4353830a146abb868aa38eff7f3e1fbafe3498a9d5e2235aa) | 1796221378 | `APPROVE` | 1 / 1 / `PAUSED` | 0.000094693800002588 |
| [2. Staffing excuse](https://explorer-studio.genlayer.com/tx/0xf9927590fc594d4cf8065278128ae0471c7991db97f295e8a2dbc90d4a804832) | 1796221456 | `REJECT` | 1 / 1 / `PAUSED` | 0.000094684800002588 |
| [3. Ambiguous notice](https://explorer-studio.genlayer.com/tx/0x8987524469cd58fa08b07c343245619dcdfd554c7d6b7a792050346812c4b0ad) | 1796221557 | `INSUFFICIENT` | 1 / 1 / `PAUSED` | 0.000094713600002588 |
| [4. Open `spec`](https://explorer-studio.genlayer.com/tx/0xabfeb5c49e20f014803df42200298fa9260ae8bb1e53e57618258dd3fd72c115) | 1796221630 | `APPROVE` | 2 / 2 / `PAUSED` | 0.000094693800002588 |
| [5. Partial `staging` response](https://explorer-studio.genlayer.com/tx/0x3fc7a2c9df4ce5970f12ea9c3eafba78e3ff587c178dda40e026fb01f0adfefa) | 1796221706 | `REJECT` | 2 / 2 / `PAUSED` | 0.000094684800002588 |
| [6. Resolve `staging`](https://explorer-studio.genlayer.com/tx/0xdee1e50a970148769a425bb7e67618e5a416772ce410f294b812fd26cb7c9c32) | 1796221779 | `APPROVE` | 3 / 1 / `PAUSED` | 0.000094693800002588 |
| [7. Resolve `spec`](https://explorer-studio.genlayer.com/tx/0x26a54f911f0de7a835e665439ad8b3ce8fcd7f48698fd4b7e064f806b19bd87e) | 1796221849 | `APPROVE` | 4 / 0 / `RUNNING` | 0.000094693800002588 |

Steps 2, 3, and 5 preserved both blocker records, the active count, revision, pause start, last transition, and settled extension. Views continued to account for elapsed time against the unchanged pause start.

### Live overlap calculation

The `staging` interval `[1796221378, 1796221779)` lasted 401 seconds. The `spec` interval `[1796221630, 1796221849)` lasted 219 seconds. Their intersection lasted `1796221779 − 1796221630 = 149` seconds. The union was **401 + 219 − 149 = 471 seconds**. The final read at `1796221898` returned both blockers `RESOLVED`, `credited_extension = settled_extension = 471`, and `effective_deadline = 1796223560 + 471 = 1796224031`. The clock was `RUNNING` with zero active blockers and 1,329 seconds of remaining extension capacity at that read.

## Quality review

| Criterion | Status |
|---|---|
| Originality, practical utility, and independent semantic design | PASS |
| Deterministic accounting, bounded overlap and cap, exact expiry, and read behavior | PASS in controlled tests |
| Sender authentication, atomic state integrity, and failure handling | PASS in controlled tests |
| Timestamp trust boundaries and known limitations documented | PASS |
| Reproducible tests, runner pin, unsigned constructor, and representative scenarios | PASS |
| NoticeClock deployment and finalized state readback | PASS for the corrected instance |
| Finalized positive and negative verdicts, insufficient verdict, and live overlap | PASS on Hosted Studionet |
| Published source consistency and anonymous reviewer access | PASS. Anonymous GitHub access and byte-for-byte agreement with the deployed source were verified. |
| Submission accuracy | PASS for the published submission draft. Studio-only eligibility remains unconfirmed. |

Hosted Studionet uses simulated consensus and temporary state. Builder eligibility for a Studio deployment alone and trusted production timestamp provenance remain unconfirmed. See the [reviewer guide](REVIEWER_GUIDE.md) to reproduce the readback.
