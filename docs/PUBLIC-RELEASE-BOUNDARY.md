# Public release boundary

Keep the project hub, public SDKs, examples, reusable checks and proof receipts public. Treat the gateway build and its shared imports as deployment dependencies until a replacement has been verified.

Never add production credentials, operator logs, private customer data, or wallet key material to this repository. Keep proprietary runtime additions, production deployment configuration, and internal operations in access-controlled repositories. Do not break existing public pins or strip license notices.

Before moving an existing runtime, inventory its entry points, build inputs, dependent deployments and public references. Confirm the private destination's access, rehearse the build and health checks against the exact revision without production writes, and review rollback. Remove old public deployment wiring only after validating cutover. Historic public copies and license grants remain.
