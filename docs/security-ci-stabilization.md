# Security CI stabilization

GitHub default CodeQL setup remains enabled and owns the Security dashboard. Targeted analysis produces SARIF artifacts without attempting a second dashboard upload. A passing analyzer job is not an assertion that no findings remain. Review default setup alerts and targeted artifacts before closure.

SVM-A2A reads the exact pnpm version from root packageManager. PR and push runs perform validation only. Live devnet deployment requires an explicit manual dispatch on main with the deploy_devnet flag and production environment controls; no signing is performed by the validation jobs.

Wallet dependency audit fails on high/critical findings, retains the JSON report, and uses the committed lockfile rather than applying unreviewed forced upgrades. Advisory-specific remediation follows the report. Wallet regression remains separate.

The Lean workflow checks all seven abstract policy statements using a pinned independent official kernel, audits axioms, and records the source digest. It does not claim correspondence to executable TypeScript, hosted CLAWD prover attestation, or on-chain publication.

No upstream permissions changed. Do not bulk merge dependency PRs before their checks and overlapping lockfiles are reviewed.
