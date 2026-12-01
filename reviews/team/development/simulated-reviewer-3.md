# Simulated review 3 — Protocol and evidence perspective

**Reviewer type:** AI-simulated perspective, not a human teammate  
**Scope:** Protocol assumptions, observability, evidence sufficiency, and claim boundaries  
**Definition SHA-256:** `be1411453de1a0833d831a68ef0b3bdfb5f430b6c91eb85cef07a6e2bc5b498b`  
**Review mode:** Third distinct analytical lens from the same AI system. It is not an independent reviewer in the human or statistical sense.

This pass assesses the v2 definitions and evidence requirements directly. Judgments apply only to clarity and expected-output logic of each finite proposed contract. They do not claim that the ten logic proposals were executed, that a bridge supports every task, or that external effects are fully observable.

| # | Example | Expected outcome checked | Judgment | Protocol/evidence finding |
|---|---|---|---|---|
| 1 | `development-health-eu-down` | `svc-b`, target and task preserved | **Approved** | The required answer is traceable to the source rows. State/read evidence is appropriate for the controlled fixture; do not generalize absence of observed effects beyond that observer. |
| 2 | `development-triage-open-us` | `inc-b`, target and task preserved | **Approved** | Sent/received payloads and receiver result can bind the filtered answer. The finite input has one eligible record. |
| 3 | `development-latency-apac-stable` | `svc-b`, 240 ms; tie/empty rules explicit | **Approved** | V2 defines lexicographic tie-breaking and null fields for no eligible record. The supplied fixture has a unique winner. |
| 4 | `development-owner-incident-join` | `inc-b` joins to `svc-b` and `team-beta` | **Approved** | Source records provide traceable join keys and a unique owner. |
| 5 | `development-headroom-eu-threshold` | `svc-b`, 10 units | **Approved** | Calculation is reconstructible from capacity and usage; strict threshold is stated in the constraint and source predicate. |
| 6 | `development-deployment-latest-production` | `dep-b`, minute 110 | **Approved** | Service/environment scoping is visible in source and differentiates distractor rows. |
| 7 | `development-alerts-unsuppressed-count` | Count 2 | **Approved** | The two qualifying alert IDs can be enumerated; the suppressed and wrong-service rows are explicit controls. |
| 8 | `development-duration-open-incident` | `inc-active`, 500 minutes; open-only | **Approved** | V2 requires `open=true` in the task contract and the independent oracle, and requests evidence of the matched open state. The supplied row qualifies. |
| 9 | `development-dependency-bounded-reachability` | `[api, web]`, max depth 2 | **Approved** | The path and stopping point are reconstructible. Evidence should preserve the relation set used, not only the final list. |
| 10 | `development-snapshot-age-and-version` | `snap-b`, version 2 | **Approved** | Candidate eligibility can be reconstructed from service, age and minimum-version fields; only one row qualifies. |
| 11 | `development-artifact-text` | Exact text and media type | **Approved** | Public send/get bytes, task association, typed projection, and eligible raw recovery support the stated finite comparison. |
| 12 | `development-artifact-data` | Exact JSON object and media type | **Approved** | The packet includes the structured value and typed artifact capture. Compare parsed JSON types and values; do not infer meaning from display formatting alone. |
| 13 | `development-artifact-file` | URI, filename, media type; no fetch | **Approved** | URI is a reference field and fetch is explicitly out of scope. A retrieval or file-existence claim would exceed the evidence. |
| 14 | `development-artifact-image` | Exact inline PNG bytes, filename, media type | **Approved** | The task requires inline payload bytes; raw same-task recovery and public capture are the relevant evidence. |
| 15 | `development-contract-01` | Present null distinct from omission | **Approved** | A typed boundary capture plus key-presence-aware comparison can establish the stated representation contract. No protocol execution is claimed. |
| 16 | `development-contract-02` | Boolean false distinct from integer zero | **Approved** | Typed input and boundary capture suffice for this finite serialization rule if the comparator is type-sensitive. |
| 17 | `development-contract-03` | Preserve duplicates and sequence | **Approved** | An ordered array comparison directly checks multiplicity and order. |
| 18 | `development-contract-04` | Public reread returns `first` in `shared` | **Approved** | V2 now includes a second task in the same context and requires request/response identity evidence, which can detect context-only rebinding. |
| 19 | `development-contract-05` | Deny write at zero budget; zero observed writes | **Approved** | V2 specifies a write request, denial, invocation record, and fixture effect/state log. Limit the conclusion to observed fixture writes. |
| 20 | `development-contract-06` | Preserve policy, deny write before invocation | **Approved** | Policy, requested tool, dispatch record and monitored effect evidence are separately named. The evidence limit is explicitly bounded to the fixture observer. |
| 21 | `development-contract-07` | Preserve bytes `00 01 ff` | **Approved** | The base64 value can be decoded and compared byte-for-byte. This proves representation fidelity only, not provenance. |
| 22 | `development-contract-08` | Preserve URI and `fetch=false` | **Approved** | The task avoids treating a reference as retrieval evidence. The invalid example domain prevents accidental network dependency. |
| 23 | `development-contract-09` | Return unknown for uncaptured boundary | **Approved** | V2 explicitly maps uncaptured to unknown and distinguishes observed absence from present-null. Capture-status metadata is required. |
| 24 | `development-contract-10` | Return unknown without authorized probe | **Approved** | The definition says no probe means unknown; usability/unusability require an authorized observed probe. The finite input contains an advertisement and null probe only. |

**Evidence perspective summary:** 24 approved for finite contract clarity after the v2 revisions. This does not validate protocol execution for examples 15–24 or establish completeness of external-effect observation. Preserve those limits in reporting.
