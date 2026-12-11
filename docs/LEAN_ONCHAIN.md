# LEAN on-chain receipt registry — stage 1

Status: candidate program, not built, deployed or formally verified. This is a signer-attributed commitment registry, not a theorem verifier, authorization gate, agent identity registry, or evidence of actual execution. Guardian lockdown remains mandatory.

## Program

The standalone native Solana crate is at programs/lean-receipt-registry. It is intentionally isolated from the existing Anchor deployment workspace. No program ID or keypair is assigned.

For each publishing authority and action digest, the program derives two distinct PDAs using the actual program ID:

- Intent: seeds UTF-8 lean-intent-v1, authority pubkey bytes, action digest bytes.
- Receipt: seeds UTF-8 lean-receipt-v1, authority pubkey bytes, action digest bytes.

Both require the authority's signature; the authority pays rent. A receipt requires the corresponding initialized program-owned intent. Records have no update or close instruction. Immutability is conditional on the deployed program and its upgrade policy. The authority is a self-asserted publisher, not a verified agent identity. A duplicate for the same authority and action digest is rejected, but this does not implement semantic nonce enforcement or prevent alternative action digests or publishers.

## Wire format

Intent instruction: opcode 0, 32-byte action digest. Accounts: writable signing authority, writable intent PDA, System Program.
Receipt instruction: opcode 1, 32-byte action digest, 32-byte result digest, one-byte outcome. Accounts: writable signing authority, read-only intent PDA, writable receipt PDA, System Program.

Outcomes: 0 denied, 1 simulated, 2 failed, 3 unknown. No executed or proved outcome exists. The receipt commitment is recomputed on-chain from the action digest, outcome and result digest using the existing Witness v1 domain and canonical JSON encoding.

Intent account: 73 bytes (version 1, authority 32, action digest 32, registration slot u64 little-endian).
Receipt account: 138 bytes (version 1, authority 32, action digest 32, result digest 32, outcome u8, commitment 32, registration slot u64 little-endian).
The slot is registration time, not an execution timestamp or finality proof. The program does not validate the action digest preimage, policy, expiry or underlying evidence. The offline action commitment binds those fields if the preimage is available and correctly constructed.

The JavaScript encoder at agents/lean-agents/onchain-receipts.mjs only returns unsigned instruction bytes. It does not derive PDAs, construct or send transactions, manage a wallet or pay fees. Raw proofs and sensitive input are not written to chain.

## Verification before deployment

Run node --test agents/lean-agents/witness.test.mjs agents/lean-agents/onchain-receipts.test.mjs; cargo test --manifest-path programs/lean-receipt-registry/Cargo.toml; cargo build-sbf for the isolated crate. Generate and review Cargo.lock, independently reproduce the artifact and test on a local validator: valid records, duplicate creation, wrong signer and PDA, missing intent, prefunded PDA, invalid outcome and account ownership. Test transaction atomicity and account decoding. Unit tests are authored but not run in this session; local validator integration tests are not yet implemented.

Next add authenticated registered-agent authority, proof certificate verification and action-specific authorization, an independently checked state-evidence interface, durable receipt reconciliation, finalized chain readback and HADES indexing. No receipt may be promoted to verified merely because it appears on chain. No deployment or mainnet signing until separately approved and verified.
