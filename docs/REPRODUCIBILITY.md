# Reproducibility

Status: source-checkout artifact. Python 3.13.1 and Node v22.13.0 were used on Windows. Every new experiment has an unused allocation, before/after code hashes, timestamps, captured commands/stdout/stderr, actual exit codes and manifests. Canonical unredacted machine command/configuration captures remain local; distributed derivatives and their original hashes are labeled in provenance. Scientific payloads/metrics remain unchanged.

## Offline checks

```powershell
git clone https://github.com/Eshiv-Pandey/BoundaryX.git
cd BoundaryX
python -B scripts/boundaryx.py check-history --output results/development/clean-history-001
python -B scripts/boundaryx.py reproduce --output results/development/clean-finite-001
python -B scripts/boundaryx.py heldout-status
```

Private repository access is required. Offline means no protocol/model request; Git clone and optional dependency installation require network access. The check regrades historical bytes, executes software controls and runs a separate verifier. `reproduce` adds 1,920 new finite development diagnostics and the separate algorithm/replay demonstration. It is not new held-out evaluation. Existing output paths are refused.

## Genuine protocol reproduction

Install dependencies only in the new checkout, preserving upstream locks:

```powershell
cd external/a2a-to-mcp
npm.cmd ci --ignore-scripts --no-audit --no-fund
node node_modules/typescript/bin/tsc -p tsconfig.build.json
node node_modules/vitest/vitest.mjs run test/integration/send-message.test.ts test/integration/tasks-extension.test.ts
cd ../mcp-a2a
npm.cmd exec --yes --package=pnpm@12.10.1 -- pnpm install --frozen-lockfile --ignore-scripts
npm.cmd run build -- --config-loader tsx
cd ../..
python -B scripts/restore_pinned_builds.py
python -B scripts/boundaryx.py reproduce --output results/development/clean-real-001 --protocols
```

On Linux/macOS use `npm` rather than `npm.cmd`. npm child scripts must be able to find Node in PATH. A fresh tsdown build can change hashed mgcrea chunk filenames, while unchanged historical runners pin the retained filename. The hash-checking restore copies the licensed original build; no mock or replacement protocol is used. The frozen runtime locks install official A2A/MCP SDKs separately. Dist files are deliberately retained in Git as evidence/build inputs.

The full command regrades saved evidence, executes controls, reproduces finite diagnostics, runs admission/replay, executes 480 actual loopback protocol episodes and 80 actual upstream artifact tasks, then runs legacy and separate checks. Model calls remain zero. Wall times are new observations, not expected to equal history. Inference/provider credentials are not required. An outside researcher reproduced held-out v3 at 80/80, then completed all 4 history stages, all 11 fresh reproduction stages, and independent verification after applying the path normalization patch. The artifact run recorded 20 `mgcrea_typed` initial-transfer losses followed by 20 same-task recoveries. See [EXTERNAL_REPRODUCTION_001](EXTERNAL_REPRODUCTION_001.md), [EXTERNAL_REPRODUCTION_002](EXTERNAL_REPRODUCTION_002.md), and the preserved receipts.

## Development validation

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e '.[dev]'
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\mypy.exe
python -B -m unittest discover -s tests -p 'test_boundaryx*.py' -v
python -B scripts/loss_json_io_v2.py --self-test
python -B scripts/check_loss_software_v2.py --output results/development/software-new-001
python -B scripts/boundaryx.py manifest benchmarks/heldout/v3
python -B scripts/boundaryx.py verify-independent --diagnostics results/development/clean-real-001/pipeline/fresh-diagnostics --protocol results/development/clean-real-001/pipeline/fresh-protocol --artifacts results/development/clean-real-001/pipeline/fresh-artifacts --output results/development/independent-new.json
```

The historical suite has 278 passes and one Windows symlink skip in the fresh reproduction; the five differential delivery I/O controls are separate. New adverse-evidence controls and type/lint results are in FINAL_REPORT. Lint/type checking applies to new BoundaryX code; unchanged archival implementations are covered by their relevant regression suites, not represented as newly lint-clean code.

The selected held-out proposals are in v3; v1/v2 remain preserved and unexecuted. Three AI review perspectives were recorded under an owner waiver, and gold remains provisional / not human-approved. Two human-authored reviews were later submitted for the archived development v1 bank; they do not bind to held-out v3 or development v3. The latest deterministic reference and loopback run is `results/development/heldout-protocol-v3-ai-exploratory-004`: all 80 task-route cells passed with zero execution errors, and its evidence manifest verifies 122 files including every built mgcrea runtime JavaScript bundle. This is AI-gold exploratory deterministic-reference qualification; it is not LLM application performance or general protocol qualification. Local Qwen3 1.7B model-only runs and a native A2A echo pilot are now preserved. The successful route pilot delivered and read back five of five model-generated payloads, with 0/5 task answers passing proposed gold, 0 transport errors, and zero API calls. The echo receiver is not an LLM solver, so end-to-end application performance remains unestablished. See `results/development/live-llm-qwen3-1.7b-a2a-pilot-003/`. Corrections to held-out proposals require a new freeze, and held-out outcomes must not be used to tune the implementation. Broad live-LLM application performance and independent external scientific replication remain Not Established.
