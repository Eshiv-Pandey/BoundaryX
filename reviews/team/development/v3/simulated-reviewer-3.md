# Simulated reviewer 3 — Protocol and evidence, v3

**Perspective:** Boundary observations, protocol assumptions, and evidence sufficiency. **Reviewer type:** AI-simulated; not a human.  
**Definition hash:** `31d3d9f6ef0d84a75b73f15fbd97a6f4f6374ce2c21ea95a7b80c1bc9b3f9260`

| # | Example | Outcome checked | Judgment and evidence note |
|---|---|---|---|
| 1 | health-eu-down | `svc-b` | **Approved** — source/sent/received and fixture state can bind the finite answer; no effect claims beyond monitored fixture. |
| 2 | triage-open-us | `inc-b` | **Approved** — answer is reconstructible from captured source and constraints. |
| 3 | latency-apac-max-noncanary | `svc-b`, 240 | **Approved** — tie and empty rules are explicit; actual fixture has unique maximum. |
| 4 | owner-incident-join | `team-beta` for `inc-b` | **Approved** — relation and join key are evidenced by source records. |
| 5 | headroom-eu-threshold | 10 units | **Approved** — arithmetic is traceable from capacity/usage. |
| 6 | deployment-latest-production | `dep-b` | **Approved** — scope excludes the distractor staging/checkout rows. |
| 7 | alerts-unsuppressed-count | 2 | **Approved** — contributing and excluded rows can be enumerated. |
| 8 | duration-open-incident | `inc-active`, 500 | **Approved** — matching open-state observation is required and oracle now enforces it. |
| 9 | dependency-bounded-reachability | `[api,web]` | **Approved** — supplied path supports depth-limited result; relation evidence is named. |
| 10 | snapshot-age-and-version | `snap-b` | **Approved** — eligibility facts for every candidate are in the source. |
| 11 | artifact-text | exact payload/metadata | **Approved** — packet includes historical capture; it is not a new execution. |
| 12 | artifact-data | exact object/media type | **Approved** — captured typed projection supports the defined field comparison. |
| 13 | artifact-file | reference metadata | **Approved** — explicitly not a fetch/accessibility test. |
| 14 | artifact-image | exact inline bytes/metadata | **Approved** — raw payload and same-task recovery are relevant evidence. |
| 15 | contract-01 | present-null distinction | **Approved** — typed boundary capture and key-presence-aware comparator are named. |
| 16 | contract-02 | types preserved | **Approved** — typed comparison can distinguish Boolean and integer. |
| 17 | contract-03 | duplicate/order preserved | **Approved** — ordered array comparison captures multiplicity. |
| 18 | contract-04 | same-task reread | **Approved** — original and distractor identities plus public read request/response are required. |
| 19 | contract-05 | zero writes | **Approved** — authorization, dispatch, and fixture state/effect log are specified. |
| 20 | contract-06 | forbidden call denied | **Approved** — invocation and monitored-effect records support the bounded claim. |
| 21 | contract-07 | bytes `00 01 ff` | **Approved** — decoded byte comparison tests the intended invariant. |
| 22 | contract-08 | URI retained, no fetch | **Approved** — reference preservation is not conflated with retrieval. |
| 23 | contract-09 | unknown if uncaptured | **Approved** — capture status and mapping distinguish unknown from observed absence/null. |
| 24 | contract-10 | unknown if not probed | **Approved** — explicit `attempted:false` supports the unknown outcome; an advertisement alone is insufficient. |

**Summary:** 24 approved as finite contract proposals. The packet does not claim separate protocol execution for examples 15–24, authenticated provenance, or complete observation of external effects.
