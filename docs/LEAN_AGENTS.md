# LEAN Agents — proof-carrying execution (design v0.1)

Status: proposed, not deployed. No live execution or external prover submission is authorized by this document.

## Upstream components

- [OpenClawd Agent Kit](https://github.com/Solizardking/OpenClawd-agent-kit): typed Rust tools, deterministic safety policies, Jev advisory judgments, Lean models and state-verification seam.
- [Son of Anton](https://github.com/Solizardking/aristotle-agent): specialist operator of Harmonic Aristotle; local/Clawd prover first, per-project disclosure and explicit credit approval before external fallback.
- [CLAWD AXIOM](https://github.com/Solizardking/lean-primitives): intended specification and verification integration. HADES is the intended evidence viewer; integrations require separate validation.

## Action lifecycle

All externally visible actions receive an identity, action class and audit record. Read-only actions have provenance and an explicit read-only policy; consequential actions require machine-checked obligations. Natural-language reasoning is not itself a proof. Unknown tools and unsupported actions deny.

1. Construct typed intent: agent identity, action ID, nonce, expiry, chain genesis or repository identity, exact operation, parameters, state/input digest, policy version and required obligations. Canonically encode with an agreed versioned encoding and domain-separated SHA-256; do not hash ambiguous JSON.
2. Check deterministic policy independently of Jev and human judgment. Neither may waive mandatory obligations. Reserve budget atomically for concurrent actions; unknown state, stale input or unknown scope denies.
3. Generate proof against pinned theorem statements, dependencies, compiler and toolchain. Prefer local Lean; Son of Anton handles separately approved unresolved obligations. No private source or credit spending without specific approval.
4. Independent checker validates exact statement, action/state binding, trusted assumptions and dependency closure. Reject incomplete proofs, unauthorized axioms, mock results, wrong version, timeout and stale or replayed authorization. Never accept an untrusted service's boolean as proof.
5. Obtain operator authorization where required. Isolate signing/execution credentials from the reasoner. Bind authorization to exact transaction message or repository commit/tree and operation; revalidate at execution time. No direct tool, wallet or deployment bypass.
6. Persist intent and authorization evidence before side effects. For Solana actions, target an enforced on-chain gate or atomic transaction containing the authorization record and exact action; an off-chain receipt alone cannot enforce a guard. Keep mainnet disabled until gate and integration are verified.
7. Observe execution separately from approval. Record actual result, error, transaction signature or commit/build digest, and confirmation/finality. A failed or uncertain action is not successful. Reconcile idempotently; do not retry ambiguous non-idempotent effects. Anchor redacted evidence commitments on Solana; off-chain coding actions cannot be atomic with a Solana transaction, so require durable outbox and reconciliation before reporting an attested outcome.

## Trading obligations (paper first)

Specify spend and exposure caps per asset in integer units, approved venues/programs and instruction sets, mint/account identities, fees, slippage and minimum output, oracle freshness and collateral bounds. Prove against the specified model and trusted state inputs. Check full transaction including CPI assumptions, balances and limits at execution. Simulation is evidence, not proof of execution; proofs do not guarantee profits or market conditions. No live signing, trading or payments in v0.1.

## Coding obligations (sandbox first)

Pin repository, base revision, candidate tree/patch and dependency lockfiles. Require an approved specification and machine-checked proof for explicitly supported changes, independent kernel checking, test/build evidence and reproducible artifact digest where applicable. Tests do not replace formal proofs. No unsupported change can be labelled verified; no direct push to main, production deployment, secret disclosure, or external proof submission without authorization. Prove the modeled properties only; refinement from source to artifact is a separate obligation.

## Evidence contract (proposed)

Each receipt binds schema version, agent/action ID, nonce, expiry, action digest, policy digest, input/state digest, theorem/spec digest, proof/artifact digest, checker/toolchain identity, assumptions digest, authorization digest, execution outcome and result digest. Record network, receipt transaction signature and finality separately. No raw secrets, source, private prompts or sensitive strategy data on chain. Use salted commitments where low-entropy data could otherwise be guessed. An on-chain hash is an attestation of a commitment, not on-chain verification of Lean. Distinguish independent verification, signed attestation and actual on-chain proof verification. Require verifier trust roots, signer rotation/revocation and replay protection before live operation.

## Fleet and delivery

See [role manifest](../agents/lean-agents/fleet.json). The roles are proposed, not registered or executable agents.

Phase 1: fix reachable-trace model and missing Lean proofs; independently kernel-check and audit assumptions.
Phase 2: implement typed action envelope, mandatory proof gate across every effect boundary, and denial tests including human approval without proof, proof/action mismatch, replay, expiry and concurrency.
Phase 3: integrate local prover and Son of Anton with existing approval rails; verify exact theorem identities; use paper trading and sandbox coding only.
Phase 4: implement Solana receipt registry and enforced authorization gate on local validator/devnet; test finality, failures and reconciliation.
Phase 5: review code-to-model refinement, independent audits, key custody and operational controls before any explicitly approved live rollout.

Neon tracing remains off by default; local evidence storage must work without telemetry. Do not claim verification until the actual evidence is available.

## Lean Solana client evidence integration

Source: [lean-solana-client @ dc82b60a710b526149e30c15700395b691126ae9](https://github.com/Solizardking/lean-solana-client/tree/dc82b60a710b526149e30c15700395b691126ae9). The Agent Kit companion [PR #3](https://github.com/Solizardking/OpenClawd-agent-kit/pull/3) introduces a fail-closed `LightVerify` research backend. It does not invoke the client or authenticate state yet. Use shred signatures, program ELF attestations and transcript comparisons as separately labeled diagnostic inputs; never substitute them for finalized account inclusion. LEAN Trader must remain paper-only and LEAN Witness must distinguish evidence class from verified execution. Require independently authenticated roots, account witnesses, chain identity and fresh state before state-dependent consequential authorization. No RPC fallback for a requested authenticated-state check. No live signing or submission.

## LEAN Witness stage 0

[Offline commitment reference and tests](LEAN_WITNESS.md) define a versioned action digest and non-authorizing local receipt for paper trading and sandbox coding. Independent proof checking, durable storage and on-chain anchoring remain pending. [Guardian lockdown](https://github.com/Solizardking/OpenClawd-agent-kit/pull/4) remains mandatory.

## LEAN on-chain registry stage 1

[On-chain registry candidate](LEAN_ONCHAIN.md) adds an isolated Solana program for signer-attributed intent and offline outcome commitments. It does not verify proofs, authorize actions or establish execution. Deployment and Guardian release remain blocked pending independent validation.
