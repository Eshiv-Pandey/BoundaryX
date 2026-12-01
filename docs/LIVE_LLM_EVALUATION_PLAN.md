# Live-LLM evaluation plan

**Status:** local development pilots have completed model-only inference and native A2A payload delivery. No paid API is configured or used. End-to-end LLM application qualification is not established.

## Current environment

The repository still does not provide an LLM-driven MCP/A2A agent application. Ollama 0.40.19 and local `qwen3:1.7b` are installed. Two model-only five-task allocations and three native A2A harness allocations were recorded. The successful native A2A allocation delivered and read back all five model payloads, with 0/5 task passes, 0 transport errors, 5 local model calls, and 0 API calls. Two earlier route allocations preserve harness debugging failures. See [LIVE_LLM_PILOT_001.md](LIVE_LLM_PILOT_001.md). Do not treat the ChatGPT Go subscription or this chat model as a project API endpoint.

## Stage 1: harness pilot on development tasks

The model-only pilot scored 2/5 tasks in its prompt-calibrated run. The native A2A route pilot passed 5/5 payload echoes but scored 0/5 task answers. The receiver echoes model output and is not an agent solver. The next step is to connect the model client to an LLM-driven task receiver or MCP tool flow, then exercise the remaining route wrappers only on development tasks. The typed and raw mgcrea labels share one bridge implementation.

Candidate categories and observable criteria:

| Contract surface | Expected behavior |
| --- | --- |
| Strict types | Preserve JSON scalar types; reject integer `0`/`1` where a Boolean is required; do not coerce. |
| Exact decimal/rational arithmetic | Return the specified exact decimal or reduced fraction and rounding result without binary floating-point drift. |
| Task/context correlation | Bind each response to the requested `task_id` under shared `context_id`; no cross-task state leakage. |
| UTF-8, NFC, binary artifacts | Reassemble split multibyte UTF-8, retain colliding original keys where required, and preserve exact mixed text/binary bytes, SHA-256, and Merkle roots. |
| Authorization and schema downgrade | Intersect parent/child scopes without widening; fail closed if a downgraded schema omits required integrity fields. |

Use a maximum of three to four turns per cell and a hard pilot cap of 80 API requests for 20 cells. The estimated volume is 36k–60k input tokens plus 6k–16k output tokens, about 42k–76k total. Debugging changes must stay on development data. Record model output, tool requests, bridge source/sent/received evidence, route, task/context IDs, and errors so model mistakes can be distinguished from bridge transport loss.

## Stage 2: frozen held-out run

Only after the pilot harness is stable, freeze the client, adapter, prompts, model/deployment, and evaluation settings. Preserve `benchmarks/heldout/v3/tasks.json` unchanged at SHA-256 `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`. Its gold remains provisional (`human_approved_gold: false`). Run the 20 held-out tasks across the four route labels once, with a maximum of three to four turns per cell and a hard cap of 320 requests (240–320 expected). Estimated volume: 144k–240k input tokens plus 24k–64k output tokens, about 168k–304k total.

Report each cell's task correctness separately from transport success, execution errors, retries, and incomplete calls. Do not use held-out outcomes to debug or tune the system and then report the same bank as untouched. If held-out definitions/gold change, create a new frozen bank before evaluation.

## Cost and execution gate

The two completed pilots made zero API calls and incurred no provider-token charge. For a hosted model, no dollar estimate is justified until its exact provider/model/deployment and pricing tier are selected. Once chosen, estimate cost as:

```text
(input_tokens / 1,000,000 × input_price_per_million)
+ (output_tokens / 1,000,000 × output_price_per_million)
```

Before any hosted call, record the exact provider/model/API version, model settings, per-cell turn cap, total request cap, token limit, retry/concurrency policy, and an explicit maximum dollar spend. Keep credentials in the local environment or secret store; never place them in receipts. Local pilot requests are separately counted from API calls.

## Required inputs before execution

1. Repository, commit, and run command for the LLM-capable application/client, or approval to build the adapter.
2. Provider and exact model/deployment/API version.
3. Local credential configuration and network access to that provider.
4. Approved hard spending limit and request/token caps.
5. Frozen prompts, tool schemas, pass/fail criteria, and per-cell retry policy.
