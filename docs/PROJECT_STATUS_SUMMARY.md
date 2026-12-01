# BoundaryX project status summary

**As of 2 December 2026**

## Project

BoundaryX is a research framework for measuring information, constraints, capabilities, and artifact preservation across heterogeneous A2A and MCP agent boundaries. Its completed engineering and research work includes historical and fresh deterministic protocol experiments, artifact recovery, evidence capture, independent verification, and a frozen 20-task held-out proposal bank.

## Latest held-out execution

The frozen v3 bank was run against a deterministic reference receiver through four recorded routes: native A2A, Amir typed, mgcrea typed, and mgcrea raw. **All 80 of 80 task-route cells passed** and there were no execution errors. The latest evidence bundle is `results/development/heldout-protocol-v3-ai-exploratory-004`; its manifest verifies 122 files, including all built runtime JS bundles. The run used zero model calls.

## What the result supports

The run supports reproducible execution of these finite contracts through the recorded transports and bridges, checked against the deterministic reference receiver. It is exploratory evidence for these task/route combinations.

## What it does not establish

- A local model-only pilot and a native A2A payload-echo pilot have run on development tasks. The native route preserved all five model payloads, but its receiver only echoes; this is not an end-to-end LLM-powered application evaluation.
- Proposed held-out v3 gold remains provisional under the owner review waiver. Two human-authored reviews exist for the archived development v1 bank, but they do not bind to current v3 or held-out v3.
- Four routes are not four independent implementations: mgcrea typed and raw use the same bridge implementation.
- It does not establish general protocol conformance, naturally occurring failure rates, production behavior, or scientific novelty.
- Ollama `qwen3:1.7b` is installed locally. Two model-only and three native A2A harness allocations were saved. The successful route allocation made five local model calls, zero API calls, echoed all five payloads, and scored 0/5 task answers against proposed gold. This is not end-to-end agent qualification; no MCP route or effect/artifact behavior was tested. See [LIVE_LLM_PILOT_001.md](LIVE_LLM_PILOT_001.md) and [LIVE_LLM_EVALUATION_PLAN.md](LIVE_LLM_EVALUATION_PLAN.md).
- An outside researcher independently reproduced the frozen v3 deterministic-reference run (80/80 cells) and, after applying the Windows path normalization patch, passed all 4 history stages, all 11 fresh reproduction stages, and independent verification. The 80 artifact tasks included 20 same-task recoveries on `mgcrea_typed`, whose initial transfer was incomplete for all 20 tasks; this is recorded as recovery evidence, not first-pass completeness. See [external reproduction 002](EXTERNAL_REPRODUCTION_002.md) and its preserved outputs under `results/development/external-reproduction-researcher-002/`.

## Review and status

Three simulated AI review perspectives separately covered all 24 current development examples and all 20 held-out proposals. Their current v3 resolutions report 24/24 and 20/20 approved for finite contract clarity and internal gold consistency, with no unresolved disagreements. One AI system does not constitute independent human review. Two human-authored reviews were submitted independently for the archived development v1 bank by Nizamuddin and teammate Avi Pandey; their comparison and resolution are recorded in `reviews/team/development/HUMAN_REVIEW_RESOLUTION_V1.md`. Those reviews do not transfer to v3. Current v3 human decision forms remain blank. The CLI continues to report `Pending Human Review`, and v3 gold remains provisional.

## Recommended next step

Use this summary and the dated addenda in [FINAL_REPORT.md](FINAL_REPORT.md) in presentation or submission materials. Keep claims within the limits above. External reproduction 002 completed the documented finite pipeline with the path patch. Next, build an LLM-driven task receiver/MCP flow and qualify its semantics on development tasks. The small-model scores are exploratory and should not be generalized to hosted Claude/ChatGPT models.

## Evidence

- Run result: `results/development/heldout-protocol-v3-ai-exploratory-004/results.json`
- Integrity manifest: `results/development/heldout-protocol-v3-ai-exploratory-004/manifest.json`
- Execution protocol and limits: [HELDOUT_EXECUTION.md](HELDOUT_EXECUTION.md)
- Updated supervisor progress: [PROGRESS_FOR_SUPERVISOR.md](PROGRESS_FOR_SUPERVISOR.md)
