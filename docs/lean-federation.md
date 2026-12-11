# Solana Clawd / LEAN federation proposal

Integrate public source repositories through reviewed adapters, not wholesale imports. Pin versions to the following inspected revisions; these are source identifiers, not verified artifacts or proof certificates.

| Component | Public source | Revision | Proposed role |
|---|---|---|---|
| SolanaOS | https://github.com/Solizardking/SolanaOS | 8afe7122fbc6419a89ba568a11181e068960fd6d | Runtime integration |
| Solana Clawd | https://github.com/Solizardking/solana-clawd | c1d98f7dd4e5424c5ea0d3b28ec38fa3423e0881 | Agent host |
| OpenClawd agent kit | https://github.com/Solizardking/OpenClawd-agent-kit | 5dee45b0def71b47a53f7e8dc3f39c76d67b4322 | Rust agent interfaces |
| Lean prover | https://github.com/Solizardking/lean-prover | 63d558844e5f57e4d5025a7ac86c385dc4fddf12 | Proof generation |
| Aristotle agent | https://github.com/Solizardking/aristotle-agent | 1999f5af41ca3fdd2c68b3f4d26c2189a8f6ce68 | Optional proof research |
| Lean Solana client | https://github.com/Solizardking/lean-solana-client | dc82b60a710b526149e30c15700395b691126ae9 | Independent evidence checking |
| Clawd agents | https://github.com/themusebook/clawd-agents | a3c27ed0df8a50342a2eb4f33f559f21bbe3a04f | Agent catalog and manifests |

The skill source is separately access-controlled. Do not vendor its content into a public repository; use a reviewed public export or private deployment configuration.

Proposed admission contract: immutable source revision and artifact digest, explicit permissions, formal policy statement, independent Lean kernel check with axiom audit, runtime enforcement tests, and authenticated evidence binding. Treat proof generation as untrusted until independently verified. Keep on-chain anchoring optional and unsigned by default; do not include raw prompts, keys, or private artifacts. A transaction anchor is not a proof of correctness.

This document is an integration plan only. No live adapters, proof results, deployment, or registry writes are supplied by this document.
