# Wallet security evidence — candidate
Base: f3d0113712650864b81bee6fa0c015de1fd9e7bf

## Migration
Stop all vault writers first; use an offline trusted machine, an encrypted original backup, a new independent random passphrase, and a separate private 0700 destination directory. The offline script accepts source and destination paths; credentials are supplied only as a private stdin JSON stream from a trusted local secret mechanism with oldPassphrase and newPassphrase fields. Do not place secrets in shell history, repository files or CI. Never use the live vault file as destination. After migration, test the new envelope with the actual V2 reader against a separate copy before any production cutover. Keep the old backup offline, and rotate any previously exposed keys through an authorized process. The script uses the original SHA-256 KDF only to read legacy files; review any resulting scan finding instead of blanket suppression. JS string memory cannot be reliably erased. The script assumes a trusted local filesystem and no concurrent writers; power-loss durability and live cutover are not certified.

Local synthetic tests: 4 passed on Node 22.16.0. Local file SHA-256:
- migrate-v1.mjs: 379513b3236cc35356a138f267e0e49b9f5dfad73e0888ed65feca4227f55dbc
- migrate-v1.test.mjs: 3e7031486d3fbc054f353ee3e8e909b30c3fb8573ac45d709bf3465a241d04f8

These are local self-test observations, not independent verification. CI must rerun on the exact committed revision; full package compatibility remains untested.

## Formal policy
WalletPolicy.lean contains seven candidate theorems about a small abstract policy. Submit to the authenticated CLAWD Lean Prover, independently kernel-check and audit axioms. Prove or test the refinement from implementation to policy before broader claims. No prover result, runtime refinement, or axiom check has been obtained.

## Secret and CodeQL gates
Review restricted alerts with a repository administrator, rotate credentials with their issuers, remove references, rerun scanners and verify exact finding status. Do not expose secret values or dismiss alerts merely to improve counts. The added CodeQL workflow targets four affected areas, not the entire repository. It may conflict with default setup; confirm repository configuration and workflow permissions. Upstream access remains blocked. Do not equate local fork scans with upstream closure.

## Evidence publication gate
An independent verifier must bind exact source commit, file digests, CI logs and scanner scope, theorem statements, toolchain identity, axiom report and runtime refinement status. Publish only a canonical evidence digest plus public non-sensitive metadata, through a separately authorized signer, with an independently read-back finalized transaction. No real data, secrets, signing or transaction publication performed. Status: pending.
