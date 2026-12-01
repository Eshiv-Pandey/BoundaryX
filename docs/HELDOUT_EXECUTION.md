# Held-out execution support

Status: deterministic reference endpoint and fresh A2A/MCP loopback execution completed for the selected held-out v3 bank. The latest allocation, `results/development/heldout-protocol-v3-ai-exploratory-004`, attempted all 80 task/route cells; all 80 matched the deterministic reference answer, with zero execution errors. Its 122-file evidence manifest verifies and captures all generated mgcrea runtime JavaScript bundles to support reproduction across build chunk hashes. This is exploratory AI-gold reference-receiver qualification only: zero model calls, no human-approved gold, and no LLM or general protocol qualification. Earlier allocations remain preserved.

## Reference answer for one contract

The reference command loads the current bank from `benchmarks/heldout/CURRENT.json`, verifies the bank manifest and frozen task hash, then computes one answer from the task definition and source input. It does not compare the result with proposed gold or write an evaluation allocation.

```powershell
python -B scripts/boundaryx.py heldout-reference heldout-01
```

The response is labeled `deterministic_reference_only_not_evaluation`. It includes the selected bank version and task hash. The reference solver is implemented in `src/boundaryx/tasks/heldout_reference.py` and is accessible as a one-request stdio endpoint through `scripts/heldout_reference_receiver.py`.

For the stdio endpoint, send one JSON request containing the frozen task ID, source payload, and optionally the expected constraints and context ID. The endpoint binds the task ID and supplied constraints to the selected frozen bank before solving, then returns a task-associated result. It does not pass proposed gold to the solver.

## What this supports

The endpoint provides deterministic reference behavior for the 20 contract families, including stable sorting, interval union, exact arithmetic, joins, task correlation, strict typing, capability set cover, streaming-byte reconstruction, artifact hashes, pagination consistency, event ordering, authorization intersection, time conversion, normalization collisions, schema compatibility, Merkle integrity, and attachment references.

The loopback runner can execute the endpoint through the selected native A2A SDK and the three existing MCP bridge surfaces. It records frozen task hashes, request/response wire, public task receipts and route outcomes. This tests deterministic reference behavior through the bridges; it does not test an LLM agent or establish general protocol conformance.

After installing the pinned upstream Node dependencies described in [REPRODUCIBILITY](REPRODUCIBILITY.md), a fresh exploratory rerun can use:

```powershell
node scripts/run_heldout_protocol_v1.mjs --ai-gold-exploratory --output results/development/heldout-protocol-v3-001
```

The `--ai-gold-exploratory` flag is required because gold was AI-reviewed and remains provisional. Use a new output path for every run. The completed run above is the first successful execution; its captured evidence and checksums are the record to cite.

## Evaluation boundary

Do not use reference answers as route results. A qualified run must separately record the frozen task/source hashes, source and received payloads, A2A task/context receipt, actual bridge wire, receiver output, final public read, and route-specific errors. It must use a fresh `results/development` allocation, preserve failures, and identify the run as AI-gold exploratory. Keep the selected v3 bank unchanged; any definition correction requires a new bank version before execution.

No live-LLM held-out evaluation has run. The v3 bank remains AI-reviewed and human-unapproved. `heldout-status` therefore continues to report `Pending Human Review`; the owner-waived exception permits the exploratory deterministic reference run but does not make proposed gold human-approved. Report outcomes as AI-gold exploratory deterministic reference results, never as live-LLM performance.
