# External Reproduction Run 2 Summary & Receipts (`repro-002`)

**Date (local):** 2026-12-02 (UTC: 2026-12-01T18:33Z–19:01Z)  
**Working folder:** `repro-002/` (`repro-002/BoundaryX/` fresh checkout, `repro-002/overlay/` extracted overlay, `repro-002/receipts/` logs & summary)  
**First run (`repro-001`) preservation:** Unchanged (`external-heldout-v3-ai-exploratory-001/results.json`, `external-history-001/execution/receipt.json`, `external-reproduction-001/execution/receipt.json` SHA-256 hashes verified identical).  
**Model calls / API credentials:** 0 model calls; no API credentials used.

## 1. Source Snapshot & Patch Verification

- **Base commit:** `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1`
- **Overlay archive:** `external-repro-source-overlay-001.zip` SHA-256 `3cf824ff63d2c4d859822b155964ec91dcbf405ec1e9adef2d4e54df9948ab17` (all 10 extracted `files/` entries matched `manifest.json`; `benchmarks/heldout/v3/tasks.json` SHA-256 `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`)
- **Follow-up patch:** `windows-path-normalization-fix-001.patch` copied into `repro-002/BoundaryX/`, SHA-256 verified as `ba042ee26559fb8e2dd236646bf7a6ec2c43135ae729300fd767a827e6fa6f94`
- **Combined source snapshot ID (per handoff):** `43b3686c8876636edcb1d2dba7548f98a06702cae488e3621e8c69de5f1bfbe0`
- **Patch application:** `git apply --check windows-path-normalization-fix-001.patch` and `git apply windows-path-normalization-fix-001.patch` both exited `0` cleanly on top of base + overlay.

## 2. Environment Versions

- OS: `Microsoft Windows NT 10.0.26300.0`
- Python: `3.12.0` (`[MSC v.1935 64 bit (AMD64)]`)
- Node: `v22.21.0`, npm: `11.6.2`, pnpm: `v12.10.1`, Git: `2.47.0.windows.2`

## 3. Commands Executed & Outcomes

| Step | Command | Exit Code | Outcome | Log File |
| --- | --- | --- | --- | --- |
| 1 | `Get-FileHash windows-path-normalization-fix-001.patch -Algorithm SHA256` | `0` | Verified `ba042ee26559fb8e2dd236646bf7a6ec2c43135ae729300fd767a827e6fa6f94` | `logs/01_patch_hash_verify.txt` |
| 2 | `git clone --no-checkout https://github.com/Eshiv-Pandey/BoundaryX.git repro-002\BoundaryX` (unsandboxed) | `0` | Cloned without checkout | `logs/02_git_clone_no_checkout.txt` |
| 3 | `git config core.longpaths true && git checkout -f 8ce2cd11f81e9fdd633b47112c9379fbf914f5a1` | `0` | Clean detached HEAD at `8ce2cd11...` | `logs/03_git_checkout_8ce2cd11.txt` |
| 4 | Overlay extract/apply + `git apply --check` + `git apply windows-path-normalization-fix-001.patch` | `0` | 10/10 overlay files verified; patch applied cleanly | `logs/04_apply_overlay_and_patch.txt` |
| 5 | `cd external/a2a-to-mcp && npm.cmd ci --ignore-scripts --no-audit --no-fund` | `0` | `added 59 packages in 34s` | `logs/05_a2a_to_mcp_npm_ci.txt` |
| 6 | `tsc -p tsconfig.build.json` & `vitest run test/integration/send-message.test.ts test/integration/tasks-extension.test.ts` | `0` | `tsc` exited `0`; Vitest `2` files / `42/42` tests passed | `logs/06_a2a_to_mcp_tsc_and_vitest.txt` |
| 7 | `cd external/mcp-a2a && npm.cmd exec --yes --package=pnpm@12.10.1 -- pnpm install --frozen-lockfile --ignore-scripts` (unsandboxed) | `0` | `87` packages added via `pnpm v12.10.1` | `logs/07_mcp_a2a_pnpm_install.txt` |
| 8 | `npm.cmd run build -- --config-loader tsx` + `python -B scripts/restore_pinned_builds.py` | `0` | `15` files built in `3123ms`; `15` pinned build files restored | `logs/08_mcp_a2a_build_and_restore_pinned.txt` |
| 9 | `python -B scripts/boundaryx.py check-history --output results/development/external-history-002` | `0` | All 4 stages passed (`software`: `279/279` passed, `0` failed, `0` skipped); `independent-historical.json` completed | `logs/09_check_history_002.txt` |
| 10 | `python -B scripts/boundaryx.py reproduce --output results/development/external-reproduction-002 --protocols` | `0` | All 11/11 planned stages passed (`model_calls: 0`, `596.33s`); `software` `279/279` passed | `logs/10_reproduce_protocols_002.txt` |
| 11 | `python -B scripts/boundaryx.py verify-independent --diagnostics ... --protocol ... --artifacts ... --output results/development/external-independent-verification-002.json` | `0` | Completed: `5770` diagnostic files (`1920` episodes, `6400` interventions), `859` protocol files (`480` episodes, `960` probes), `121` artifact files (`80` tasks) | `logs/11_verify_independent_002.txt` |
| 12 | `boundaryx.py manifest` on `fresh-diagnostics`, `fresh-protocol`, `fresh-artifacts` + SHA-256 verification | `0` | Verified `5770`, `859`, and `121` files respectively | `logs/12_manifests_and_hashes.txt` |

## 4. Key Result File & Manifest SHA-256 Checksums

- `windows-path-normalization-fix-001.patch`: `ba042ee26559fb8e2dd236646bf7a6ec2c43135ae729300fd767a827e6fa6f94`
- `results/development/external-history-002/execution/receipt.json`: `572cb8558a381042950d41da06e663e0c63359a6d48be05726038b8f2796cddd`
- `results/development/external-history-002/pipeline/result.json`: `1e2458b612a14f4f7cb3fc1359ac07e532fc5e61bc30e111dc00936b30fc7c38`
- `results/development/external-history-002/pipeline/software/result.json`: `b35ca964bf0b736aad68a1311ba5bd1390b2324d0491104393e14435209f91a5`
- `results/development/external-history-002/independent-historical.json`: `afcc361686ab66702b99f26acba0ab568b499c920478e0f8e046aca3707943e9`
- `results/development/external-reproduction-002/execution/receipt.json`: `bca622c128dcd99b2634df90ba32dea9d71a9c21ecafba763463692ce1fb99a1`
- `results/development/external-reproduction-002/pipeline/result.json`: `90c486a0c6b001c7841b28bb25ebd80cc4c0722a2ec5c18b5a82e6510ee85baa`
- `results/development/external-reproduction-002/pipeline/software/result.json`: `a6767ed4cd94ee35d7aecc8af7c524804c7d201ca076d7770adf48936ca8e94f`
- `results/development/external-reproduction-002/independent-historical.json`: `f95691246d80e34415296f9dad2edaeb60785294d0ff1f6724c0bb129ae6a33a`
- `results/development/external-reproduction-002/independent-fresh.json`: `0237ddc52fe283956d0704f65cfa0b98b50b5903f0fd85f6abe7c107876a131f`
- `results/development/external-independent-verification-002.json`: `eaaad31f4b93c15b454d14930f4ee10f44b90b637f236c17ad3e50bd05957429`

## 5. Deviations / Platform Notes

- Same environment differences as Run 1: Python `3.12.0` and Node `v22.21.0` (vs documented `3.13.1` / `v22.13.0`), and `git clone --no-checkout` followed by `git config core.longpaths true` before checking out `8ce2cd11...` on Windows.
- Zero test failures, zero errors, and zero skipped tests occurred after applying `windows-path-normalization-fix-001.patch` (all 7 Windows 8.3 short-path failures/errors from `repro-001` were resolved).
