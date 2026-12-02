# Builder submission draft

**Status** CONDITIONAL GO. Hosted Studio verification is complete. Public GitHub publication requires separate approval, and Studio-only Builder eligibility remains unconfirmed.

**Category** Builder → Intelligent Contracts

**Contribution date** December 2, 2026

**Title** NoticeClock for Consensus Driven Obligation Clocks

**Description** (885 characters)

> NoticeClock is a standalone GenLayer Intelligent Contract for bilateral service obligations. The obligated party submits evidence of a blocked dependency and the counterparty submits evidence of resolution. Validators independently classify the same frozen policy and evidence. An agreed approval can change blocker state. The contract credits overlapping pauses once, caps total extensions, and derives expiry from transaction time. Reproducible tests cover overlap, expiry, authorization, and failure handling. Hosted Studionet uses simulated consensus and temporary state. Trusted production timestamp provenance and Builder eligibility for a Studio deployment alone remain unconfirmed. The deployment and seven writes finalized. Receipts verify all three verdicts and a 471 second extension that counted overlapping pauses once. Exact cap and expiry boundaries were tested locally.

## Evidence URLs to supply

- Public `alaminvyn/noticeclock-genlayer` repository after explicit publication approval.
- [Reviewer guide](REVIEWER_GUIDE.md) and [verification evidence](VERIFICATION_EVIDENCE.md) linked at the exact public commit.
- [Hosted Studio contract](https://explorer-studio.genlayer.com/address/0x03DE73621F0eA60C88Ec25f7Eadf02926aB38747) and [finalized deployment](https://explorer-studio.genlayer.com/tx/0xbf60961ed98fd1ad219d76cce0e955f2c3a1541d4fe3588a3a3cebbf2e257f90). [First opening](https://explorer-studio.genlayer.com/tx/0x62ec991967d1cdb4353830a146abb868aa38eff7f3e1fbafe3498a9d5e2235aa), [insufficient-evidence verdict](https://explorer-studio.genlayer.com/tx/0x8987524469cd58fa08b07c343245619dcdfd554c7d6b7a792050346812c4b0ad), [partial response rejected](https://explorer-studio.genlayer.com/tx/0x3fc7a2c9df4ce5970f12ea9c3eafba78e3ff587c178dda40e026fb01f0adfefa), and [final resolution](https://explorer-studio.genlayer.com/tx/0x26a54f911f0de7a835e665439ad8b3ce8fcd7f48698fd4b7e064f806b19bd87e).

The owner submits to the Builder Portal after checking the category and Studio evidence requirements.
