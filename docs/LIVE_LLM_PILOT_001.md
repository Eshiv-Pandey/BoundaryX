# Local LLM development pilot 001

**Run date:** 2 December 2026  
**Model:** local Ollama `qwen3:1.7b`, model ID `8f68893c685c`, 1.4 GB  
**Ollama:** 0.40.19  
**API calls:** 0  
**Held-out tasks used:** 0

## Results

Two five-task development allocations were run and preserved. Pilot 001 used an initial prompt and scored 1/5 tasks and 8/15 fields. Inspection showed that the prompt did not distinguish the outer development-example ID from `source.task.task_id`, and it did not define the expected-answer object shape. Keep this allocation as harness-debug evidence.

Pilot 002 clarified the nested task-ID source and included an answer-shape description without answer values. It scored **2/5 tasks fully correct** and **12/15 scored fields correct**. All five target fields and all five task-ID fields were correct after the prompt clarification; the answer field was correct for two tasks (latency argmax and owner join) and incorrect for health filtering, incident triage, and headroom filtering. There was one call per task and no retries.

The task bank hash was `31d3d9f6ef0d84a75b73f15fbd97a6f4f6374ce2c21ea95a7b80c1bc9b3f9260` in both runs. The bank is development v3 and its gold is still pending human review. The second prompt gave the model the expected target and the task-ID field path, so those ten metadata matches are not evidence of substantial reasoning ability; the primary answer accuracy in pilot 002 was 2/5.

## Native A2A route pilot

On 2 December 2026, a separate five-task allocation sent each local model response through a real native A2A loopback task and retrieved it as an artifact. `live-llm-qwen3-1.7b-a2a-pilot-001` is the first harness attempt: the local timeout was mistakenly specified in milliseconds, so it preserved five route echoes but produced no completed model outputs. `-pilot-002` fixed that timeout but exposed stale keep-alive sockets after long synchronous inference; three of five payloads were retrieved intact and two cells had transport errors. Both attempts are retained as debugging evidence.

`live-llm-qwen3-1.7b-a2a-pilot-003` fixed the socket reuse issue and completed all five model calls and all five native A2A send/read cycles. The exact model-generated payload was preserved in all five cells; there were zero transport errors and zero API calls. The model passed **0/5 tasks** against proposed gold. The A2A receiver in this pilot is an echo recorder, not an agent that solves the task; this measures local model output delivery and retrieval over native A2A, not end-to-end LLM-agent performance. The bank remains pending human review. The pilot manifest contains nine entries and was verified with zero hash or byte-count mismatches. Development v3 remained at SHA-256 `31d3d9f6ef0d84a75b73f15fbd97a6f4f6374ce2c21ea95a7b80c1bc9b3f9260`; held-out v3 remained unchanged at `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`.

## Scope and limits

This is an actual local-model inference pilot, not a benchmark of Claude or ChatGPT Go. It made ten local model calls across the two development allocations and zero API calls. It evaluated model-generated text against proposed development gold only. It did not connect the model to an MCP/A2A agent client, exercise any route, audit external effects, or test artifact transport. It is not evidence of LLM application qualification, held-out performance, or human-approved gold.

The first prompt version was revised after observing development-task outputs, as permitted for harness debugging. Pilot 002 is therefore a prompt-calibrated development pilot, not an untouched evaluation. Temperature, seed, and sampling settings were not pinned by the CLI runner; preserve that limitation and do not treat it as a deterministic or statistically powered result.

## Evidence

- First prompt/debug allocation: `results/development/live-llm-qwen3-1.7b-pilot-001/`
- Prompt-calibrated pilot allocation: `results/development/live-llm-qwen3-1.7b-pilot-002/`
- The model-only allocations preserve the source bank, exact prompts, raw model output, scored field results, model list/version receipt, and a verified SHA-256 file manifest. The A2A route allocations preserve cell payloads, model output, send/read wire exchanges, and a manifest.
- Runner: `scripts/run_live_llm_local_pilot_v1.py`
- Native A2A runner: `scripts/run_live_llm_a2a_dev_pilot_v1.mjs`
- Successful native A2A evidence: `results/development/live-llm-qwen3-1.7b-a2a-pilot-003/`

## Next work

Extend the adapter to the MCP bridge routes and qualify state/effect/artifact observations on development tasks. Before any held-out run, freeze the model, prompt, generation settings, adapter, and scoring rules; keep held-out v3 unchanged and provisional. The native A2A echo pilot does not qualify an end-to-end LLM application.
