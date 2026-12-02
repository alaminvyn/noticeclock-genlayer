# NoticeClock verification evidence

**Status** Local implementation and unsigned Studio preflight verified. The owner approved one deployment and seven writes on Hosted Studionet under fixed fee limits. Signed execution is blocked by the available signer’s fee verification path. Public GitHub publication requires separate approval.

**Source SHA-256** `9c560e2fb2bd46ac22cb6ee604ef3790a63107bd671f81193b151ac09c7db3e6`

**Environment** Python 3.12.16, `genlayer-py` 0.19.2, `genlayer-test` 0.30.2, `genvm-linter` 0.11.1rc2, GenVM v0.4, Hosted Studionet v0.123.3 chain 61999. The exact source loaded under the runner pinned in [notice_clock.py](contracts/notice_clock.py).

## Verification matrix

| Scenario | Controlled local tests | Unsigned Hosted Studio | Finalized NoticeClock |
|---|---|---|---|
| Constructor and frozen roles and rules | Pass | Exact-source schema and constructor passed | Pending |
| Eligible claim and complete response | Pass | Both rehearsals returned the expected `APPROVE` | Pending |
| False excuse, insufficient evidence, partial response | Pass | Rehearsals returned `REJECT`, `INSUFFICIENT`, and `REJECT` | Pending |
| Concurrent blockers and one connected pause | Pass | Partial-resolution rehearsal starts with two active blockers | Pending |
| Cap exhaustion, equal seconds, exact expiry, backward time, overflow | Pass | Covered locally | Pending |
| Role separation, duplicate and stale requests, immutable agreement | Pass | Covered locally | Pending |
| Wrong model format, provider failure, disagreement, unchanged protected state | Pass | Earlier text-format rehearsal failed closed on `REJEC`. Final rehearsals verified the single-field JSON transport. | Pending |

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

The write estimates include constructor harness overhead. Studio also returned a default deposit of `0.000078852000002588` GEN. The owner-approved limits are `0.00011` GEN per transaction and `0.00088` GEN total across eight transactions. Studio v0.123.3 obtains a fresh estimate inside the Deploy and Write actions and immediately hands that estimate to the signing and submission path. The form offers no fee review or cap for these browser-local accounts. The CLI accepts explicit fees, but a signer for these two accounts was available only in Studio. [Studio deployment flow](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/frontend/src/hooks/useContractQueries.ts#L416) · [Studio write flow](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/frontend/src/hooks/useContractQueries.ts#L566) · [Account storage](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/frontend/src/stores/accounts.ts#L46)

**Deployment gate, December 2, 2026.** Stopped before signing. Zero transactions were broadcast and zero Studio GEN was spent. Brave still shows the staged `notice_clock.py` in Normal (Full Consensus) mode, the original owner account ending in `45e6`, and an empty NoticeClock transaction list. A signing path for both approved accounts must expose the exact fee in each signed transaction before broadcast so both limits can be enforced. The earlier estimates remain unsigned evidence.

## Review before deployment

| Criterion | Status |
|---|---|
| Originality, practical utility, and independent semantic design | PASS |
| Deterministic accounting, bounded overlap and cap, exact expiry, and read behavior | PASS in controlled tests |
| Sender authentication, atomic state integrity, and failure handling | PASS in controlled tests |
| Timestamp trust boundaries and known limitations documented | PASS |
| Reproducible tests, runner pin, unsigned constructor, and representative scenarios | PASS |
| NoticeClock deployment, finalized positive and negative verdicts, insufficient verdict, and finalized readback | PARTIAL, unsigned proof available. Signed execution blocked at the fee gate. |
| Published source consistency, anonymous reviewer access, and final submission accuracy | PARTIAL, local guides and draft available |

## Finalized evidence to record when the signing path is available

Record chain ID, deployed address, each transaction's explorer link, lifecycle status, GenVM result, business verdict, recorded runtime timestamp, validator votes where available, observed fees, and finalized views. Independently calculate the live interval from the first opening and last resolution using the formula in the [reviewer guide](REVIEWER_GUIDE.md). Builder eligibility for a Studio deployment alone and trusted production timestamp provenance remain unconfirmed.
