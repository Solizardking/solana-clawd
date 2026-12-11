# Reviewed security lockfile candidate

Source: GitHub Actions run 48856605656, artifact 16560641263. Candidate was generated using npm non-forced audit fix and pnpm lockfile-only resolution. The wallet build and regression steps passed on the candidate. Before import the three input Git blob identities were checked against main, then all three resulting files were checked against the artifact SHA-256 and Git blob identities.

Candidate npm audit: 8 findings (0 critical, 2 high, 6 moderate), previously 16 (1 critical, 8 high, 7 moderate). Not a clean audit. Remaining high finding is ws and its dependent ethers; moderate findings remain in the Solana web3.js/Jayson dependency chain and Express/qs. Avoid forced major upgrades without compatibility tests. Shared workspace frozen installation and root/A2A build must be revalidated on this PR. No signing or deployment is authorized by this change.
