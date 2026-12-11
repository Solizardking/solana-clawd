# Vault and inference privacy migration

Candidate remediation for upstream issues #158 and #157. No production deployment or on-chain verification is implied.

- Generate a unique random token (e.g. `openssl rand -hex 32`) and configure VAULT_API_TOKEN through a secret manager. The API refuses missing or short tokens. Default bind is loopback. Remote binding requires explicit opt-in and a trusted TLS proxy; do not expose plaintext HTTP. CORS is off by default. Programmatic CORS requires exact permitted origins.
- Raw private-key and bulk vault-export HTTP routes are removed. Use authorized local backup tooling instead. E2B and Cloudflare deployment entry points are suspended pending secure, version-pinned deployment and authenticated transport tests.
- If a vault was previously exposed, isolate it, review access logs, and rotate potentially exposed credentials using a trusted local process. This patch cannot undo prior exposure.
- In the attestation/inference provider registry, prompts and system prompts pass through local pattern-based minimization. Metadata is omitted from the provider request. This is not complete PII detection; names, addresses, arbitrary secrets and international identifiers may remain. Do not submit sensitive payloads unless a reviewed privacy policy permits it. Public chain identifiers may also be redacted, so do not use this text layer for transaction execution or cryptographic inputs.
- TrustBoost is not enabled: its data handling, response format, payment authorization and independent verification must be reviewed first. Never send unsanitized data or initiate x402 payments by default. No proof of sanitization is claimed.
- Test: build the agentwallet package and run its test script; build attestation/inference and run node --test dist/privacy.test.js. Review every other inference path separately.
