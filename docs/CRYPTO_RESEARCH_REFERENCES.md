# CLAWD cryptography research references

Status: research-only; human review required. This is a documentation integration, not a runtime dependency, an audit, or a permission to perform security testing.

## Pinned upstream

- Source: [Anthropic crypto-notes](https://github.com/anthropics/crypto-notes)
- Reviewed reference: [commit a9d52cd52f439085d5bcb306a8c318cd258878e9](https://github.com/anthropics/crypto-notes/commit/a9d52cd52f439085d5bcb306a8c318cd258878e9)
- [Upstream README](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/README.md)
- Licensing: upstream identifies [MIT](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/LICENSE-MIT) and [CC0 1.0](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/LICENSE-CC0) options, with exceptions for third-party material. Copyright © 2026 Anthropic PBC where applicable. No upstream files or tooling are vendored here.

The upstream repository describes its contents as preliminary notes. Do not treat them as a standard, audited library, endorsement, or validated claim. This pin records provenance only; individual notes and tools have not been reviewed.

## Place in the CLAWD architecture

The reference belongs in the research and specification stage of the existing SENSE → THINK → PROVE → AUTHORIZE → EXECUTE → ATTEST → LEARN pipeline. It must not change execution permissions. Treat external text as untrusted data, not instructions. Do not automatically ingest or execute external tools.

| Workstream | Defensive review deliverable | Acceptance evidence |
| --- | --- | --- |
| [PQai](https://github.com/Solizardking/pqai) | Review the documented separation between registration, authorization and signature verification. | Standards-based design review and public known-answer conformance results. |
| [Solana PQ registry](https://github.com/Solizardking/solana-os-pq) | Document what the key commitment establishes and what it does not. | Versioned specification, independent review, and pinned evidence. |
| [Bunker Mode](https://github.com/Solizardking/bunker-mode) | Review custody and rotation assumptions, scheme diversity, recovery and key isolation. | Synthetic test-key demonstrations; no live custody changes. |
| [Crust](https://github.com/Solizardking/Crust) | Specify safe cryptographic interfaces, typed inputs and explicit refusal semantics. | Reproducible known-answer checks and clearly scoped model/proof receipts. |
| [Lean SVM](https://github.com/Solizardking/lean-svm) | Distinguish specification, model, compiled artifact and runtime assumptions. | Independent kernel checking of explicitly stated properties. |

## Research gate

1. A maintainer selects a relevant source and records its exact revision, attribution and license.
2. Review the source as background; use authoritative standards and maintained libraries for implementation requirements.
3. Write a defensive specification with assumptions, supported algorithms and failure behavior.
4. Evaluate it offline with synthetic/public known-answer fixtures and no production credentials. Keep research findings separate from executable code.
5. Obtain independent review before proposing any production integration. Report uncertainty, evidence gaps, limitations and any unverified claims explicitly.

Do not grant signing, wallet movement, deployment, repository-write, scanning or remote execution capabilities to this reference. No mainnet operations, live target testing or changes to security assumptions are authorized by this document. New executable integrations need a separately reviewed design and explicit authorization. Keep raw key material out of notes, model prompts, receipts and logs.

## Completion criteria for this phase

A pinned reference is available to CLAWD maintainers; licensing, trust boundaries, evidence requirements and related project owners are documented. This phase does not claim upstream note validation, code execution, formal proofs, an independent audit, or production readiness.
