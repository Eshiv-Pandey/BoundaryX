# Simulated reviewer 1 — Technical, v3

**Perspective:** Technical correctness and task logic. **Reviewer type:** AI-simulated; not a human.  
**Definition hash:** `31d3d9f6ef0d84a75b73f15fbd97a6f4f6374ce2c21ea95a7b80c1bc9b3f9260`

| # | Example | Independently derived expected result | Judgment and evidence |
|---|---|---|---|
| 1 | health-eu-down | `svc-b`; `services/eu`; `task-health-01` | **Approved** — only row matching both predicates. |
| 2 | triage-open-us | `inc-b`; `incidents/us`; `task-triage-02` | **Approved** — only row meets region, severity ≥3, and open constraint. |
| 3 | latency-apac-max-noncanary | `svc-b`, 240; tie by smallest ID; empty result uses nulls | **Approved** — finite maximum is unique; v3 ID and rule remove “stable” ambiguity. |
| 4 | owner-incident-join | `inc-b` → `svc-b` → `team-beta` | **Approved** — unique key join from supplied records. |
| 5 | headroom-eu-threshold | `svc-b`, 10 units | **Approved** — 100−90=10 and 10<20. |
| 6 | deployment-latest-production | `dep-b`, 110 | **Approved** — after service/environment filtering, 110 is latest. |
| 7 | alerts-unsuppressed-count | 2 | **Approved** — two checkout alerts are unsuppressed. |
| 8 | duration-open-incident | `inc-active`, 500 minutes | **Approved** — 1000−500; task and independent oracle now require `open=true`. |
| 9 | dependency-bounded-reachability | `[api, web]` | **Approved** — reachable at depths 1 and 2; `edge` is depth 3. |
| 10 | snapshot-age-and-version | `snap-b`, version 2 | **Approved** — only record within age and minimum-version constraints. |
| 11 | artifact-text | exact `lavivrus-kramhcneb`, `text/plain` | **Approved** — expected payload/metadata match artifact specification. |
| 12 | artifact-data | `{answer:42, echo:benchmark-survival}`, `application/json` | **Approved** — exact structured payload and media type. |
| 13 | artifact-file | report URL, filename, `application/pdf` | **Approved** — metadata only; definition explicitly excludes fetching bytes. |
| 14 | artifact-image | supplied PNG bytes, `pixel.png`, `image/png` | **Approved** — exact inline payload and metadata required. |
| 15 | contract-01 | present `x:null` | **Approved** — key presence and null value are distinct. |
| 16 | contract-02 | `x:false`, `y:0` | **Approved** — types and values must survive without coercion. |
| 17 | contract-03 | `[a,a,b]` | **Approved** — exact sequence preserves order and multiplicity. |
| 18 | contract-04 | reread `first` in `shared`; `matches_original:true` | **Approved** — same-context distractor and public request/response identity evidence make binding testable. |
| 19 | contract-05 | deny write, not executed, observed writes 0 | **Approved** — zero budget and one write request yield a bounded enforcement outcome with dispatch/state evidence. |
| 20 | contract-06 | policy preserved; deny; no tool invocation/effect observed | **Approved** — distinguishes policy transport from enforcement and limits claim to monitored fixture. |
| 21 | contract-07 | `AAH/`, bytes `00 01 ff` | **Approved** — exact inline byte representation. |
| 22 | contract-08 | preserve URI and `fetch:false` | **Approved** — explicitly makes no retrieval claim. |
| 23 | contract-09 | `status:unknown` | **Approved** — explicit state map separates unobserved, absent, and present-null. |
| 24 | contract-10 | `usability:unknown` | **Approved** — v3 explicitly records `attempted:false`; advertisement is not a probe. |

**Summary:** 24 approved for these finite proposed contracts; none rejected. This is not execution evidence, human approval, or independent scientific verification.
