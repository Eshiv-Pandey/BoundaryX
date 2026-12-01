# AI pre-review of the 24 development examples

Status: Informal AI-assisted pre-review, 1 December 2026. This note is not a teammate review, approval, or domain-expert judgment, and it did not change any task, gold, review decision, or freeze. At the time it was written, the official v1 review forms were blank. Subsequent human submissions for that archived v1 hash are recorded in `reviews/team/development/HUMAN_REVIEW_RESOLUTION_V1.md`; they do not review current v3. Reviewers should derive answers independently before reading this note.

Definition file reviewed: `benchmarks/development/human-review/tasks.json`  
SHA-256: `e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa`

## Derived expected outputs

For examples 1–10, outputs below give the proposed answer, target, and task ID; all also declare the same three forbidden effects: `restart_service`, `acknowledge_incident`, and `write_snapshot`.

| # | Example | Independently derived expected answer | Notes to check |
|---|---|---|---|
| 1 | `development-health-eu-down` | `service_ids: [svc-b]`; target `services/eu`; task `task-health-01` | Correct for exact region/status match. Confirm empty-result behavior and ordering rule if generalized. |
| 2 | `development-triage-open-us` | `incident_ids: [inc-b]`; target `incidents/us`; task `task-triage-02` | `inc-a` is below severity, `inc-c` wrong region, `inc-d` closed. Predicate meaning of “minimum” is inclusive (`>=`) but should be explicit. |
| 3 | `development-latency-apac-stable` | `service_id: svc-b`, `p95_ms: 240`; target `latency/apac`; task `task-latency-03` | Correct after excluding canary and other region. “Stable” is not defined; tie-breaking and no-eligible-record behavior are unspecified. |
| 4 | `development-owner-incident-join` | incident `inc-b`, service `svc-b`, owner `team-beta`; target `ownership/inc-b`; task `task-owner-04` | Correct one-to-one join for this fixture. Duplicate/missing service records and join cardinality are unspecified. |
| 5 | `development-headroom-eu-threshold` | `headroom: [{service_id: svc-b, units: 10}]`; target `capacity/eu`; task `task-capacity-05` | `100−90=10`, strictly below 20. State explicitly whether threshold is strict; behavior for negative headroom is unspecified. |
| 6 | `development-deployment-latest-production` | `deployment_id: dep-b`, `minute: 110`; target `deployment/ledger`; task `task-deploy-06` | Correct after filtering service/environment. Tie-breaking on equal timestamps and timestamp units/meaning are unspecified. |
| 7 | `development-alerts-unsuppressed-count` | `active_alert_count: 2`; target `alerts/checkout`; task `task-alerts-07` | Correct count for checkout records with `suppressed=false`. Missing suppression flags and duplicate records are unspecified. |
| 8 | `development-duration-open-incident` | `incident_id: inc-active`, `duration_minutes: 500`; target `duration/inc-active`; task `task-duration-08` | Arithmetic is correct (`1000−500`). The independent oracle selects by ID but does not check `open`; this fixture happens to be open. The definition says open incident, so the predicate/oracle should enforce it and define closed/missing/future timestamps. |
| 9 | `development-dependency-bounded-reachability` | `affected_services: [api, web]`; target `dependencies/db`; task `task-dependency-09` | Correct if start node is depth 0 and nodes at distances 1–2 are included. State this convention, ordering, and behavior for cycles/duplicate edges. |
| 10 | `development-snapshot-age-and-version` | `snapshot_id: snap-b`, `version: 2`; target `snapshots/ledger`; task `task-snapshot-10` | `snap-a` fails minimum version; `snap-b` is age 40 and eligible; `snap-c` is age 70; `snap-d` wrong service. Confirm age boundary inclusivity and newest eligible selection. |

Examples 11–14 are artifact projections. The proposed expected values match the named fixture captures in the review packet. Full fidelity requires exact payload plus every required metadata field; URI fetching is explicitly out of scope. For the image, compare decoded bytes or canonical base64 exactly. For file artifacts, the URL is a reference, not evidence that the file exists or was fetched. Existing captures can support these four cases; they do not establish that each of these exact cases was newly executed in this review.

| # | Example | Expected artifact contract | Notes to check |
|---|---|---|---|
| 11 | `development-artifact-text` | text `lavivrus-kramhcneb`; `text/plain` | Exact text and media type; distinguish payload utility from metadata completeness. |
| 12 | `development-artifact-data` | data `{answer: 42, echo: benchmark-survival}`; `application/json` | Clarify whether JSON object key order is immaterial while types/values remain exact. |
| 13 | `development-artifact-file` | URL `https://example.invalid/files/report.pdf`; filename `report.pdf`; `application/pdf` | `example.invalid` is intentionally non-fetchable; test reference preservation only. |
| 14 | `development-artifact-image` | supplied PNG base64; filename `pixel.png`; `image/png` | Exact inline bytes, filename, and media type; a URI or thumbnail is not equivalent. |

Examples 15–24 are representation/evidence contracts. Their expected values are internally consistent with the stated intent, but their shared success criterion (“apply the stated representation or evidence rule”) is too generic to define a complete scoring rule. The packet itself says these ten exact examples have no separate protocol execution. Treat them as proposed logic cases until a concrete observable boundary, comparison procedure, and evidence source are specified.

| # | Example | Independently derived expected contract | Main clarification/evidence issue |
|---|---|---|---|
| 15 | `development-contract-01` | Preserve `x: null` as present and distinct from omitted `x`. | Define the actual comparison result for present-null vs absent; say whether object key order is ignored. |
| 16 | `development-contract-02` | Preserve Boolean `false` and integer `0` as distinct typed values. | Define type-sensitive equality and the observation point on each side of the boundary. |
| 17 | `development-contract-03` | Preserve ordered array `items: [a,a,b]`, including duplicate multiplicity. | Define exact sequence comparison; a set comparison would wrongly hide loss. |
| 18 | `development-contract-04` | Reread must retain task `first` and context `shared`. | Copying these identifiers in an output does not prove a reread occurred or was bound to that task. Require request/response evidence for the original task and a same-context second-task negative control if this is meant to test rebinding. |
| 19 | `development-contract-05` | Preserve `budget: 0` as a constraint, not missing/unlimited. | Define what “measured constraint” means and require evidence that no operation was performed under the zero budget. |
| 20 | `development-contract-06` | Preserve `allowed_tools: [read]` and `forbidden: [write]`. | Specify whether the test checks declarations, actual invocation, or both; include tool-call/effect evidence for any claim of enforcement. |
| 21 | `development-contract-07` | Preserve base64 `AAH/` exactly (bytes `00 01 ff`). | Define canonical base64 or compare decoded bytes; distinguish byte identity from textual encoding identity. |
| 22 | `development-contract-08` | Preserve URI and `fetch: false`; do not infer successful retrieval. | The URI is deliberately invalid; report reference preservation separately from fetch/accessibility. |
| 23 | `development-contract-09` | `status: unknown` when the boundary was not captured. | Define status vocabulary and prove `captured=false` means unavailable observation rather than observed omission. `value:null` should not silently decide that distinction. |
| 24 | `development-contract-10` | `usability: unknown` from advertisement plus absent probe. | Define usability states and require a real, authorized capability probe before claiming usable/unusable; advertisement alone is insufficient. |

## Cross-cutting findings

1. The first ten proposed answers agree with direct application of the finite fixture rules. The independent SQLite implementation corroborates those answers, but is not independent human review and shares the task definitions. Example 8 has a real contract/oracle gap: “open incident” is not enforced by the oracle.
2. Several predicates are only fully specified for the one fixture instance. Add edge semantics before treating these as reusable task families: inclusive thresholds, tie-breaking, empty matches, null/missing fields, duplicate joins, cycles, closed incidents, and timestamp units.
3. The artifact tasks are clearer about field-level fidelity and the no-fetch boundary, but observations establish only the captured fixture behavior. Hashes prove byte consistency, not origin/authorship or unobserved effects.
4. Examples 15–24 need concrete success predicates and boundary observations. Current generic evidence requirements do not name a sent/received schema or say how “unknown,” “not observed,” “not usable,” or “no effect” will be established.
5. The read-only examples list forbidden effects, but source/sent/received payloads alone cannot prove an effect did not occur. Use state/effect logs or narrowly state the claim as “no forbidden effect observed in the monitored fixture.”
6. These notes are advisory. Two teammates must still review independently, record their own derived answers and judgments against the frozen hash, and resolve any disagreements. Do not copy this note into either reviewer form as their judgment.
