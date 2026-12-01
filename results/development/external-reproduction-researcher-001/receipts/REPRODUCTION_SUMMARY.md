# External Reproduction Summary & Receipts

**Date (local):** 2026-12-01 (UTC: 2026-12-01T17:30Z–17:58Z)  
**Working folder:** `repro-001/` (`repro-001/BoundaryX/` checkout, `repro-001/overlay/` extracted overlay, `repro-001/receipts/` command logs & hashes)  
**Model calls / API credentials:** 0 model calls; no API credentials used.

## 1. Machine & Environment Versions

| Component | Observed Value | `REPRODUCIBILITY.md` Reference |
| --- | --- | --- |
| OS | `Microsoft Windows NT 10.0.26300.0` | Windows |
| Python | `3.12.0` (`[MSC v.1935 64 bit (AMD64)]`) | `3.13.1` |
| Node.js | `v22.21.0` | `v22.13.0` |
| npm | `11.6.2` | — |
| pnpm (via `npm exec`) | `v12.10.1` | `12.10.1` |
| Git | `2.47.0.windows.2` | — |

Note: `Get-CimInstance Win32_OperatingSystem` failed inside the sandbox with `Access to a CIM resource was not available to the client` (saved in `logs/01_env_versions.txt`).

## 2. Source Snapshot & Overlay Verification

- `external-repro-source-overlay-001.zip` SHA-256: `3cf824ff63d2c4d859822b155964ec91dcbf405ec1e9adef2d4e54df9948ab17`
- `EXTERNAL_REPRODUCTION_HANDOFF.md` (workspace root) SHA-256: `cb73c6b12c17b014ecf5c34b68d2d018486b3f3c6514e3fd202ed3acf60b92f2`
- Base Git commit specified by overlay `manifest.json`: `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1`
- All 11 files in `repro-001/overlay/manifest.json` verified (`bytes` and `sha256` matched `True` for 11/11).
- After `git apply --binary ..\overlay\tracked-overlay.patch` and copying `repro-001/overlay/files/` into `repro-001/BoundaryX/`, all 10 extracted `files/` entries matched `manifest.json` (`10/10` `True`), including:
  - `benchmarks/heldout/v3/tasks.json`: `27260` bytes, SHA-256 `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`.
- Workspace `EXTERNAL_REPRODUCTION_HANDOFF.md` differs slightly from `docs/EXTERNAL_REPRODUCTION_HANDOFF.md` in the overlay (lines 5–7 updated to reference `external-repro-source-overlay-001.zip` and commit `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1`; diff saved in `logs/09_diff_handoff_doc.txt`).

## 3. Commands Executed & Outcomes

| Step | Command (with `cwd` context) | Exit Code | Outcome | Log File |
| --- | --- | --- | --- | --- |
| 1 | `git ls-remote https://github.com/Eshiv-Pandey/BoundaryX.git` (sandboxed) | `1` | Blocked by sandbox network policy (`403`) | `logs/03_git_ls_remote_sandboxed_403.txt` |
| 2 | `git ls-remote https://github.com/Eshiv-Pandey/BoundaryX.git` (unsandboxed) | `0` | `HEAD` & `refs/heads/main` = `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1` | `logs/04_git_ls_remote_unsandboxed.txt` |
| 3 | `git clone https://github.com/Eshiv-Pandey/BoundaryX.git repro-001\BoundaryX` (unsandboxed) | `1` | Clone downloaded objects, checkout failed on Windows `Filename too long` | `logs/05_git_clone_default_longpath_fail.txt` |
| 4 | `git -C repro-001\BoundaryX config core.longpaths true` + `restore` + `log -n 5` | `0` | `origin/main` had moved to `9a02a9f5` between steps 2 and 3; `8ce2cd11` present | `logs/06_git_log_refs.txt` |
| 5 | `git -C repro-001\BoundaryX checkout -f 8ce2cd11f81e9fdd633b47112c9379fbf914f5a1 && git clean -fdx` | `0` | Clean detached HEAD at `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1` | `logs/07_git_checkout_8ce2cd11.txt` |
| 6 | `git -C repro-001\BoundaryX apply --binary ..\overlay\tracked-overlay.patch` + overlay copy + hash check | `0` | 10/10 overlay files verified against `manifest.json` | `logs/08_apply_overlay_and_verify.txt` |
| 7 | `cd external/a2a-to-mcp && npm.cmd ci --ignore-scripts --no-audit --no-fund` (attempt 1) | `1` | Transient Windows sandbox `EPERM: operation not permitted, mkdir ...\@jridgewell` | `logs/10_a2a_to_mcp_npm_ci_eperm.txt` |
| 8 | `cd external/a2a-to-mcp && npm.cmd ci --ignore-scripts --no-audit --no-fund` (attempt 2) | `0` | `added 59 packages in 24s` | `logs/11_a2a_to_mcp_npm_ci_ok.txt` |
| 9 | `tsc -p tsconfig.build.json` & `vitest run test/integration/send-message.test.ts test/integration/tasks-extension.test.ts` | `0` | `tsc` exited `0`; Vitest: `2` test files passed, `42/42` tests passed | `logs/12_a2a_to_mcp_tsc_and_vitest.txt` |
| 10 | `cd external/mcp-a2a && npm.cmd exec --yes --package=pnpm@12.10.1 -- pnpm install --frozen-lockfile --ignore-scripts` (unsandboxed) | `0` | `87` packages added via `pnpm v12.10.1` | `logs/13_mcp_a2a_pnpm_install.txt` |
| 11 | `cd external/mcp-a2a && npm.cmd run build -- --config-loader tsx` | `0` | `15 files, total: 327.49 kB` built in `3442ms` | `logs/14_mcp_a2a_build.txt` |
| 12 | `node scripts/run_heldout_protocol_v1.mjs --ai-gold-exploratory --output results/development/external-heldout-v3-ai-exploratory-001` | `0` | `80/80` cells pass, `0` fail, `0` execution errors, `0` model calls | `logs/15_heldout_v3_run_and_manifest.txt` |
| 13 | `python -B scripts/boundaryx.py manifest results/development/external-heldout-v3-ai-exploratory-001` | `0` | `{"status": "Completed", "verified_files": 122}` | `logs/15_heldout_v3_run_and_manifest.txt` |
| 14 | `python -B scripts/restore_pinned_builds.py` | `0` | `{"status": "Completed", "restored_pinned_build_files": 15}` | `logs/16_restore_pinned_and_check_history.txt` |
| 15 | `python -B scripts/boundaryx.py check-history --output results/development/external-history-001` | `1` | Passed: `streaming-io-controls`, `recorded-tasks`, `recorded-artifacts`. Failed: `software` (`exit_code: 1`) | `logs/16_restore_pinned_and_check_history.txt` |
| 16 | `python -B scripts/boundaryx.py reproduce --output results/development/external-reproduction-001 --protocols` | `1` | Passed: `streaming-io-controls`, `recorded-tasks`, `recorded-artifacts`. Failed: `software` (`exit_code: 1`); aborted at stage 4 of 11 | `logs/17_reproduce_protocols.txt` |
| 17 | `python -B scripts/boundaryx.py verify-independent ... --output results/development/external-independent-verification-001.json` | `1` | `FileNotFoundError`: `fresh-diagnostics\manifest.json` was not generated because `reproduce` aborted at `software` | `logs/18_verify_independent.txt` |

## 4. Recorded Errors and Deviations

1. **Environment version difference:** Local machine ran Python `3.12.0` and Node `v22.21.0`, whereas `docs/REPRODUCIBILITY.md` documents Python `3.13.1` and Node `v22.13.0`.
2. **Moving `main` branch during clone:** `origin/main` advanced from `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1` to `9a02a9f50ea73cfcd13832e21e41dee2d3ae710c` between `git ls-remote` and `git clone`. Checked out exact base commit `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1` as required.
3. **Windows default `MAX_PATH` checkout failure:** Plain `git clone` failed (`exit code 1`, `Filename too long` under `benchmark/loss-v1/retained-inputs/...`). Setting `core.longpaths true` locally in the cloned `.git/config` allowed clean checkout of `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1`.
4. **Transient sandbox `EPERM` on `npm ci`:** First `npm.cmd ci` run failed with `EPERM: operation not permitted, mkdir ...\@jridgewell`; retry succeeded.
5. **Deterministic `software` stage failure on Windows 8.3 `%TEMP%` paths (both `check-history` and `reproduce --protocols`):**
   - `streaming-io-controls`, `recorded-tasks` (1,920 diagnostic episodes / 5,770 manifest files; 480 protocol episodes / 859 manifest files), and `recorded-artifacts` (80 part attempts / 121 manifest files) all passed (`exit_code: 0`).
   - `software` (`scripts/check_loss_software_v2.py`) exited `1` in both runs (`272` passed, `6` failures, `1` error, `0` skipped):
     - **`benchmark` suite (`98` run, `4` failures, `1` error):** `test_capture_loss_benchmark_inputs_v1.PortableInputControls` failed/errored with `ValueError: output path must resolve to its explicit absolute target`. On this Windows host, `Nizamuddin2004` (>8 chars) causes `%TEMP%` / `tempfile` paths to use the 8.3 short name `C:\Users\NIZAMU~1\AppData\Local\Temp\...`, which differs from `.resolve()` (`C:\Users\Nizamuddin2004\AppData\Local\Temp\...`).
     - **`core` suite (`181` run, `2` failures):** `test_direct_comparison_v2.DirectComparisonHarnessTests.test_replay_imports_captured_entrypoint_and_registers_checker_again` and `test_shared_lifting_comparison_v3.SharedComparisonTests.test_actual_captured_replay_preserves_decisions_and_certificates` both failed comparing `result["source_package"]` (`C:\Users\Nizamuddin2004\...`) against `str(self.bundle / ...)` (`C:\Users\NIZAMU~1\...`).
   - Because `scripts/run_loss_handoff_v2.py` stops on stage failure, `check-history` did not produce `independent-historical.json`, and `reproduce --protocols` stopped at 4/11 planned stages without running `fresh-diagnostics`, `fresh-protocol`, or `fresh-artifacts`.
6. **`verify-independent` failure:** Exited `1` with `FileNotFoundError` for `results\development\external-reproduction-001\pipeline\fresh-diagnostics\manifest.json`.

## 5. Key Returned Result Files & SHA-256 Checksums (Unchanged)

- `results/development/external-heldout-v3-ai-exploratory-001/results.json`: `4ff20edceee0a6776d05ef2c5b58132d321804fee8a3d82268b76be617b10a2a`
- `results/development/external-heldout-v3-ai-exploratory-001/allocation.json`: `feb238d6712784cf3d804f027f736fd0ab1b130c4cff4938e64e291cfcbf948e`
- `results/development/external-heldout-v3-ai-exploratory-001/manifest.json`: `8837c5dfdfc3d7a09799c63b6d92876ed586de53549308fc9b5444e788323229`
- `results/development/external-history-001/execution/receipt.json`: `7b13e77410922d60564e21eb8f317b80ec522ee71b55d87fb4338bb6f545c682`
- `results/development/external-history-001/pipeline/result.json`: `26ad42ee6c1bff16404f3369089210c3524c9614a49395070bf63375e5a2e028`
- `results/development/external-history-001/pipeline/software/result.json`: `b2fdbbb526f3cf18cdb27ea6064e891c093d68058cd65d8c7c454438e539701d`
- `results/development/external-reproduction-001/execution/receipt.json`: `3c5c01d7c00d7d00667cc716d3aa087dea7239a08cd572f9aea491281c078d81`
- `results/development/external-reproduction-001/pipeline/result.json`: `3dda1311fbeec46db53610f60af123fd267bbb5bfc6184dd9259d04bf768a6b3`
- `results/development/external-reproduction-001/pipeline/software/result.json`: `1ff71c2dba9357c763b0592ba81e4b84f8a3d41ad06811161a62f5e37cf334be`
