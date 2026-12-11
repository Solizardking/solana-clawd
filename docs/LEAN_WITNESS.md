# LEAN Witness — offline commitments v1

This is a dependency-free Node reference implementation for paper-trade and sandbox-code evidence. It is not a trusted proof checker, receipt signer, durable journal, or on-chain attestation service. The Guardian lockdown stays in effect.

## Format

Action inputs contain exactly these fields in this order: agent_id, action_id, nonce, expires_at, kind, scope_digest, parameters_digest, policy_digest, input_digest, spec_digest. IDs are ASCII letters, digits, underscores or hyphens (1–128 characters), expiry is positive integer Unix seconds in the JavaScript safe-integer range, kind is paper_trade or sandbox_code, and digests are lowercase 64-character hex. Inputs represent commitments to externally prepared artifacts, not raw secrets or prompts.

The action digest is SHA-256 over ASCII domain clawd.lean.action.v1, a single LF byte, and the UTF-8 compact JSON array of those ten field values in order. All strings are restricted to ASCII characters by validation; numbers are safe positive integers, encoded in decimal. The offline receipt commitment uses domain clawd.lean.offline-receipt.v1, LF, and compact JSON array [action_digest, outcome, result_digest]. Supported outcomes: denied, simulated, failed, unknown. Reordered input object keys do not affect the digest. Additional fields are rejected.

The resulting receipt explicitly sets proof_status=not_checked, attestation_status=not_submitted, authorizes_execution=false. This is not evidence that an observation really occurred; its origin must be authenticated separately. Expiry and nonce are bound but not enforced; durable replay prevention and time checks remain pending. Digest inputs do not establish their underlying artifact's authenticity. Use appropriately salted private commitments where needed; no on-chain publishing is implemented.

## Test

    node --test agents/lean-agents/witness.test.mjs

Tests cover action field binding, key ordering, denied/simulated receipt distinction and rejection of invalid inputs or purported live outcomes.

## Next

Add pinned proof certificate and state-evidence formats, independent verification and authenticated observation provenance; implement durable local evidence/outbox, cross-language conformance vectors, then an isolated Solana receipt registry with separate authorization and execution commitments. No mainnet signing, paid prover submission, live trading or Neon tracing.
