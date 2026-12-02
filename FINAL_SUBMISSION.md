# Builder submission draft

**Status** HOLD. Signed Studio execution is blocked at the fee verification gate. Public GitHub publication requires separate approval.

**Category** Builder → Intelligent Contracts

**Contribution date** Enter the actual contribution date after verification.

**Title** NoticeClock for Consensus Driven Obligation Clocks

**Description** (733 characters)

> NoticeClock is a standalone GenLayer Intelligent Contract for bilateral service obligations. The obligated party submits evidence of a blocked dependency and the counterparty submits evidence of resolution. Validators independently classify the same frozen policy and evidence. An agreed approval can change blocker state. The contract credits overlapping pauses once, caps total extensions, and derives expiry from transaction time. Reproducible tests cover overlap, expiry, authorization, and failure handling. Hosted Studionet uses simulated consensus and temporary state. Trusted production timestamp provenance and Builder eligibility for a Studio deployment alone remain unconfirmed. Finalized NoticeClock execution is pending.

After the demonstration, replace the last sentence with observed finalized outcomes and state any unverified scenarios. Recount the description, which must stay within 1,000 characters.

## Evidence URLs to supply

- Public `alaminvyn/noticeclock-genlayer` repository after explicit publication approval.
- [Reviewer guide](REVIEWER_GUIDE.md) and [verification evidence](VERIFICATION_EVIDENCE.md) linked at the exact public commit.
- Hosted Studio contract explorer and finalized receipts for the first opening, strongest negative result, and final resolution.

The owner submits to the Builder Portal after checking the category and Studio evidence requirements.
