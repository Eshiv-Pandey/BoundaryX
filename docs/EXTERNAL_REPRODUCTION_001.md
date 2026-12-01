# External reproduction 001

**Received:** 1 December 2026  
**Reproducer:** outside researcher; identity is not recorded here.  
**Source:** commit `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1` plus the verified overlay.  
**Machine:** Windows 10.0.26300; Python 3.12.0; Node 22.21.0; npm 11.6.2; pnpm 12.10.1.

## Outcome

This is a **partial external reproduction** with two distinct results:

1. **Held-out v3 deterministic-reference run reproduced successfully.** The researcher independently checked all 11 overlay manifest entries and all 10 extracted overlay files. The frozen v3 task hash matched `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`. They rebuilt `mcp-a2a`, ran the fresh held-out allocation, and verified its manifest: 80/80 cells passed, zero failures, zero execution errors, zero model calls, and 122 files verified. This supports independent reproduction of the finite deterministic-reference result on their Windows machine.
2. **Historical/full project reproduction did not complete.** After restoring pinned builds, `check-history` and `reproduce --protocols` both stopped at the `software` stage. The software checks reported 272 passed, 6 failed, and 1 error. The reported failures arise where a Windows 8.3 short `%TEMP%` path (`C:\Users\NIZAMU~1\...`) is compared with its long form (`C:\Users\Nizamuddin2004\...`). Consequently, `reproduce` stopped at stage 4 of 11 and did not create fresh diagnostics, protocol, or artifact bundles. The later `verify-independent` command failed because the required `fresh-diagnostics/manifest.json` was absent; this is a downstream consequence, not an independent finding about the verifier.

## Other observations

- The researcher also built `mcp-a2a` and ran the `a2a-to-mcp` TypeScript build plus two integration test files: 42/42 tests passed.
- The initial Git checkout hit Windows `Filename too long`; enabling `core.longpaths` and checking out the exact base commit resolved it.
- A first npm install attempt had a transient `EPERM`; retry succeeded.
- The observed Python and Node versions differed from the versions listed in `REPRODUCIBILITY.md` (3.12.0 vs 3.13.1; 22.21.0 vs 22.13.0). Record this when comparing runs.
- No model calls or API credentials were used. This does not evaluate an LLM application.

## Claim boundary and next work

Record this as successful independent reproduction of the held-out deterministic-reference run, plus a failed/incomplete reproduction of the broader historical pipeline on this Windows environment. Do not report the whole project reproduction as passing. A path normalization fix has now been applied to the exporter, and two replay path assertions now compare canonical paths; this change has not yet been tested or externally reproduced. Preserve the original failed outputs unchanged. The outside researcher should rerun the failed history and reproduction commands against a new, hash-identified source snapshot and fresh allocation. A live-LLM evaluation remains separate and has not been run.

The follow-up patch is `results/development/external-reproduction-researcher-001/windows-path-normalization-fix-001.patch` (SHA-256 `ba042ee26559fb8e2dd236646bf7a6ec2c43135ae729300fd767a827e6fa6f94`). Its hash-identified source composition is base commit `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1`, overlay archive SHA-256 `3cf824ff63d2c4d859822b155964ec91dcbf405ec1e9adef2d4e54df9948ab17`, and the patch; combined source snapshot ID SHA-256: `43b3686c8876636edcb1d2dba7548f98a06702cae488e3621e8c69de5f1bfbe0`. `git apply --check` and `git apply` both succeeded in an isolated checkout of the three base files. The patched software validation passed locally (98 benchmark checks and 181 core checks, zero failures/errors/skips).

A subsequent local `check-history` attempt is preserved at `results/development/external-history-local-patch-001/`, but is **not a valid full patch rerun**: it stopped at recorded-task verification because this workspace currently contains newly built mgcrea bundles instead of the pinned historical `external/mcp-a2a/dist/index.js`. The software stage did not run in that command. The external researcher should use their fresh checkout, apply the patch, rebuild as needed, run `restore_pinned_builds.py`, and use fresh output folders. No original researcher-return files or allocation were overwritten.

## Preserved evidence

The received report, logs, outputs, and a SHA-256 preservation manifest are under `results/development/external-reproduction-researcher-001/`. The report's source receipt explicitly records a nonzero exit for the history and reproduction commands. The incomplete `verify-independent` attempt is retained as received.
