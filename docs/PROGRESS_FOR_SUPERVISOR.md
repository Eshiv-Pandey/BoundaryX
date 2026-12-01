# BoundaryX progress update

Purpose: progress visibility. The supervisor is not a gold reviewer or evaluation approver.

BoundaryX is now a private modular research framework for measuring information, constraint, capability and artifact preservation across A2A and MCP. The original repository and useful older algorithm research remain preserved separately. [Repository](https://github.com/Eshiv-Pandey/BoundaryX) and [detailed report](FINAL_REPORT.md).

Completed development execution, with zero model calls:

- 1,920 diagnostic episodes and 6,400 finite repair interventions.
- 480 genuine protocol episodes, zero execution errors and 960 separate read probes. Damaging conditions were explicitly controlled fault injections.
- 80 artifact tasks. The typed bridge view retained 5/50 required fields; same-task raw recovery restored 50/50 fields in 20/20 eligible reads.
- Modular package, separate SQL/wire verifier, dependency-free clean-clone verification, regression controls and Linux CI. Windows upstream failures remain documented.

![Artifact preservation and recovery](../reports/supervisor-20261113/images/artifact-survival.png)

Held-out execution update: the selected frozen v3 bank ran through a deterministic reference receiver across four A2A/MCP routes. The latest 80/80 task-route cells matched the reference answer, with zero execution errors; the evidence manifest verified 122 files, including all generated runtime JS bundles. See `results/development/heldout-protocol-v3-ai-exploratory-004` and [execution details](HELDOUT_EXECUTION.md). This was an AI-gold exploratory qualification with zero model calls. It does not establish live-LLM performance, human-approved gold, or general protocol conformance. `heldout-status` remains Pending Human Review because the proposed gold is provisional under the owner's review waiver.

External reproduction update: the researcher completed the patched `repro-002` run with all four history stages, all eleven fresh reproduction stages, and independent verification passing; preserved receipts are documented in [external reproduction 002](EXTERNAL_REPRODUCTION_002.md). Live-model update: local Ollama Qwen3 1.7B was run on five development tasks through the native A2A loopback. All five model-generated payloads were delivered and read back unchanged, with zero route errors, but 0/5 answers matched proposed gold. The receiver only echoes responses, so this is route transport evidence, not end-to-end LLM-agent performance. No API calls or held-out tasks were used; the proposed development gold remains pending human review. See [local LLM pilot evidence](LIVE_LLM_PILOT_001.md).

Next work: use the updated final report and project summary in the presentation/submission. For broader LLM application evaluation, connect the model to a task-solving receiver/tool flow and qualify MCP routes, state observations, and effect/artifact constraints on development tasks; freeze the harness before any held-out application run. Licensing remains an owner decision. Formal human approval of v3 remains unavailable, and the two submitted human reviews apply only to archived development v1. Do not tune the implementation against the held-out v3 run.

The separate verifier avoids the runner's critical scoring/gold functions but shares task definitions and captured observations. Passing checks supports reproducibility and contract consistency; human semantic review remains needed for human-validated gold. The supervisor receives updates on this work, with no approval gate.
