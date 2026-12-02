# NoticeClock security boundaries

## Clock provenance and terminal states

The pinned SDK exposes the raw execution timestamp as `gl.message.raw["datetime"]`. NoticeClock parses an explicit timezone, converts it to floor Unix seconds using integer arithmetic, enforces a representable time range, and rejects reads or writes older than the last committed transition. Writes check expiry against the pre-action clock. Equal-second writes are ordered by revision. A context time at or beyond the effective deadline is expired. Chain processing or finalization delays may differ from the transaction's recorded admission time.

Hosted Studionet v0.123.3 can carry a simulator timestamp override in its published signed-execution path. Public ingress enforcement remains unverified. Hosted evidence therefore demonstrates behavior under the supplied execution context. Production use requires independently trusted, monotonic timestamp provenance on the intended network. Studio can also reset or lose state, and the host exposes a code upgrade path. [Studio signed RPC](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/backend/protocol_rpc/rpc_methods.py#L615) · [Studio clock](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/backend/node/base.py#L678) · [Studio upgrade](https://github.com/genlayerlabs/genlayer-studio/blob/v0.123.3/backend/protocol_rpc/endpoints.py#L989)

## Authorization and replay

The immediate runtime sender must match the frozen role. The constructor records the two addresses. Parties should independently verify that the deployed policy and roles represent their agreement. Every successful transition advances the revision, and dependency IDs can be used for a single lifecycle. A well-formed negative decision leaves the revision unchanged so a party can supply corrected evidence. This still permits fresh retries and consumes network resources. Only synthetically safe data belongs in the Studio demo.

## Evidence and verdicts

Authenticated calldata identifies the submitting address and binds the submitted text. The contract adjudicates what the record supports. The accuracy of undisclosed events, omissions, and identity off chain remains unverified. An authorized party can lie or withhold a claim, response, or needed artifact. Withholding can leave a blocker open. The immutable cap limits its clock effect.

The prompt treats narratives as untrusted JSON-encoded data. The parser accepts a single `verdict` field with one of the three canonical tokens after whitespace trimming. Validators reclassify the evidence independently. Correlated model errors, dishonest disclosures, prompt injection, and ambiguous language can still affect verdicts or liveness. Format errors, provider failures, and failed consensus cannot authorize changes. Evidence may be visible in calldata or storage and may be processed by validator model providers. Keep credentials and private material out of submissions.

## Storage and arithmetic

One instance stores up to eight dependencies with bounded policy, requirement, and evidence text. Within the contract API, agreement configuration has no mutation entry point. The deadline and cap are validated before storage. At most sixteen approved transitions can occur. Ordinary clock reads and writes do constant-size interval arithmetic, and the agreement view traverses at most eight records.
