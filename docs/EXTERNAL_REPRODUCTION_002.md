# External reproduction 002

**Received:** 2 December 2026  
**Reproducer:** outside researcher; identity is not recorded here.  
**Source snapshot ID:** `43b3686c8876636edcb1d2dba7548f98a06702cae488e3621e8c69de5f1bfbe0`  
**Base commit:** `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1`  
**Overlay SHA-256:** `3cf824ff63d2c4d859822b155964ec91dcbf405ec1e9adef2d4e54df9948ab17`  
**Follow-up patch SHA-256:** `ba042ee26559fb8e2dd236646bf7a6ec2c43135ae729300fd767a827e6fa6f94`

## Outcome

The outside researcher applied the exact base, overlay, and path normalization patch in a fresh checkout. The patch hash matched; `git apply --check` and `git apply` both exited zero. The frozen held-out v3 tasks file remained at SHA-256 `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`.

- **History check:** passed all 4/4 stages: streaming I/O controls, recorded tasks, recorded artifacts, and software. The software stage passed 279 tests with zero failures, errors, or skips. The history receipt has exit code zero and `independent-historical.json` was produced.
- **Fresh reproduction:** passed all 11/11 planned stages with zero model calls. This includes 1,920 fresh diagnostics episodes, fresh admission/replay, 480 loopback protocol episodes with 960 separate read probes, and 80 upstream artifact tasks with 20 same-task recoveries. The history and fresh independent reports were produced.
- **Independent verification:** completed successfully for 5,770 diagnostic files, 859 protocol files, and 121 artifact files. The verifier reported 1,920 diagnostics episodes, 480 protocol episodes/960 probes, and 80 artifact tasks.
- **First run preservation:** the researcher reports the three checked `repro-001` result/receipt hashes remained unchanged. They are retained separately from this run.

## Artifact recovery finding

The independent report records `mgcrea_typed` as 0/20 complete on initial transfer, with 20 recoveries restoring 50/50 required fields. The other three route labels were 20/20 complete without recovery. Therefore the 80-task artifact experiment passed its documented recovery workflow, but this is not 80/80 first-pass artifact preservation. Report the typed route's initial loss and same-task recovery explicitly. Also, `mgcrea_typed` and `mgcrea_raw` share one bridge implementation and are not independent implementations.

## Limits

The run establishes independent reproduction of the documented finite deterministic pipeline on a second checkout. It made zero model calls and does not evaluate LLM behavior, human-approved held-out gold, production behavior, or general protocol conformance. The researcher used Python 3.12.0 and Node 22.21.0 rather than the versions documented in the project. The held-out v3 gold remains provisional (`human_approved_gold: false`).

## Preserved evidence

The summary, supplied command logs, history/reproduction output bundles, and independent verification report are preserved under `results/development/external-reproduction-researcher-002/`. The supplied receipt folder contains 8 of the 12 numbered logs: steps 03–05 and 08–12. Raw logs for steps 01–02 and 06–07 were not included, though their outcomes are described in the summary. Request those four logs if a complete command-by-command receipt set is required. The returned summary records key SHA-256 values. `key-hash-verification-002.json` confirms 13 expected hashes, including source snapshot inputs, principal result files, and the stated `repro-001` preservation hashes. The three internal manifests were rechecked after copying: 5,770 diagnostics files, 859 protocol files, and 121 artifact files verified.
