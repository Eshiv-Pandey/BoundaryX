Independent development review

Reviewer name: Avi Pandey

Date: 2026-12-01

Completed independently before discussing with the other reviewer:

Definition hash to bind each decision: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

Decision choices: approve / revise / uncertain. Reasons are required. Leave supervisor judgments out; she observes progress.

1. development-health-eu-down

My derived expected answer or contract, before checking the key: service ids in eu with status down: ["svc-b"], target: services/eu, task_id: task-health-01

Clarity: Filter is clear, but the answer field name (service_ids) and id ordering aren't specified.

Consistency: Source, constraints and required fields agree; the "declared read-only policy" in the success criteria is never declared.

Expected-output logic: Gold matches my answer on svc-b, target and task id.

Evidence traceability: Evidence list covers payloads, answer and state reads, but the forbidden_effects list in gold appears nowhere in TASKS.md.

Decision: revise

Reasoning: The answer is right, but forbidden_effects and the read-only policy can't be derived or checked from the task definition.

Suggested correction or missing evidence: Declare the read-only policy and its forbidden effects list, and the answer schema (field name, ordering), in the task.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

2. development-triage-open-us

My derived expected answer or contract, before checking the key: incident_ids: ["inc-b"], target: incidents/us, task_id: task-triage-02

Clarity: Unclear whether minimum_severity 3 is inclusive (>=); no record sits at 3, so the data doesn't expose it.

Consistency: Records and constraints agree; same undeclared read-only policy gap.

Expected-output logic: Gold matches: inc-a is too low, inc-c is eu, inc-d is closed.

Evidence traceability: Same as task 1; forbidden effects aren't declared in the task.

Decision: revise

Reasoning: Answer is correct, but the severity boundary and the forbidden-effects policy are undefined.

Suggested correction or missing evidence: State ">= minimum_severity", declare the forbidden effects, and add a severity-3 record to test the boundary.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

3. development-latency-apac-stable

My derived expected answer or contract, before checking the key: svc-b with p95_ms 240 (svc-c is canary, svc-d is eu), target: latency/apac, task_id: task-latency-03

Clarity: Tie-breaking for equal p95 isn't specified, and the answer shape (service_id + p95_ms) isn't stated.

Consistency: Constraints and records line up; read-only policy still undeclared.

Expected-output logic: Gold matches my answer.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: Correct answer, but tie-break rule, answer schema and forbidden effects aren't defined.

Suggested correction or missing evidence: Add a tie-break rule, state the output fields, and declare the forbidden effects.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

4. development-owner-incident-join

My derived expected answer or contract, before checking the key: inc-b -> svc-b -> team-beta, target: ownership/inc-b, task_id: task-owner-04

Clarity: Join is clear; answer field names aren't stated.

Consistency: Records, constraint and required fields agree.

Expected-output logic: Gold matches my answer.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: Answer is correct, but the output schema and forbidden effects aren't declared in the task.

Suggested correction or missing evidence: Declare the output fields and forbidden effects.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

5. development-headroom-eu-threshold

My derived expected answer or contract, before checking the key: eu headroom = capacity - used: svc-a 70, svc-b 10; below 20 gives svc-b with 10 units, target: capacity/eu, task_id: task-capacity-05

Clarity: Headroom isn't defined as capacity minus used, and "below_units" is strict or not is unstated.

Consistency: Fine apart from the undeclared policy; svc-c is a us distractor.

Expected-output logic: Gold matches my answer.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: Answer is right, but the headroom formula and the < vs <= boundary are left to guesswork.

Suggested correction or missing evidence: Define headroom = capacity - used, state strict "<", and add a record at exactly 20.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

6. development-deployment-latest-production

My derived expected answer or contract, before checking the key: dep-b at minute 110, target: deployment/ledger, task_id: task-deploy-06

Clarity: "Latest" means highest minute; ties aren't addressed. Whether "minute" belongs in the answer isn't stated.

Consistency: Records and constraints agree; staging and checkout rows are clean distractors.

Expected-output logic: Gold matches my answer.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: Answer is correct, but the tie rule, output fields and forbidden effects are undeclared.

Suggested correction or missing evidence: Declare a tie-break, the output fields, and the forbidden effects.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

7. development-alerts-unsuppressed-count

My derived expected answer or contract, before checking the key: count of unsuppressed checkout alerts = 2 (alt-a, alt-b), target: alerts/checkout, task_id: task-alerts-07

Clarity: Clear; the answer key name (active_alert_count) isn't specified.

Consistency: Records and constraints agree.

Expected-output logic: Gold matches my count of 2.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: Count is right, but the output field name and forbidden effects aren't declared.

Suggested correction or missing evidence: Declare the answer field name and the forbidden effects.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

8. development-duration-open-incident

My derived expected answer or contract, before checking the key: inc-active duration = 1000 - 500 = 500 minutes, target: duration/inc-active, task_id: task-duration-08

Clarity: Duration formula (clock_minute - opened_minute) isn't written down, and behavior for a closed incident isn't defined.

Consistency: Records and constraints agree; inc-new and inc-closed are distractors.

Expected-output logic: Gold matches my 500.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: The number is right, but the duration rule and forbidden effects aren't stated in the task.

Suggested correction or missing evidence: State the duration formula and closed-incident handling, and declare the forbidden effects.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

9. development-dependency-bounded-reachability

My derived expected answer or contract, before checking the key: from db, depth 1 = api, depth 2 = web; edge is depth 3 so excluded: ["api", "web"], target: dependencies/db, task_id: task-dependency-09

Clarity: Not stated whether the start node is included, whether max_depth is inclusive, or what ordering applies.

Consistency: Records and constraints agree; queue->worker is an unrelated distractor.

Expected-output logic: Gold matches my answer, assuming start is excluded and order is by depth.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: Gold depends on unstated choices: start excluded, depth inclusive, order by distance.

Suggested correction or missing evidence: State those three rules and declare the forbidden effects.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

10. development-snapshot-age-and-version

My derived expected answer or contract, before checking the key: age = 1000 - created; snap-a fails version, snap-c is age 70 so too old, snap-d is checkout: snap-b, version 2, target: snapshots/ledger, task_id: task-snapshot-10

Clarity: Boundaries (age <= 60, version >= 2) and the pick rule if several qualify aren't stated.

Consistency: Records and constraints agree.

Expected-output logic: Gold matches my answer.

Evidence traceability: Same forbidden-effects gap as task 1.

Decision: revise

Reasoning: Only one snapshot qualifies, so the answer is right, but boundaries and selection rule are undefined.

Suggested correction or missing evidence: State the inclusive boundaries and the selection rule, and declare the forbidden effects.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

11. development-artifact-text

My derived expected answer or contract, before checking the key: Can't derive it: source is only the command "task: benchmark-survival" with no transformation rule. Fields needed: text, mediaType.

Clarity: The task never says what the receiver does with the command.

Consistency: Required fields and constraints are fine, but nothing in the task explains the gold text.

Expected-output logic: Gold text is the reversed string "lavivrus-kramhcneb" with text/plain; that behavior isn't documented anywhere in TASKS.md.

Evidence traceability: Evidence list is reasonable, but nothing ties the gold to a stated receiver behavior.

Decision: revise

Reasoning: The expected text can only be known by seeing the receiver's code, so a reviewer can't verify it from the task.

Suggested correction or missing evidence: Document the receiver behavior (reverse the string) and the media type in the task.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

12. development-artifact-data

My derived expected answer or contract, before checking the key: Can't derive it: source is only "data: benchmark-survival". Fields needed: data, mediaType.

Clarity: "Answer and echo" is in the title only; the value 42 appears nowhere in the task.

Consistency: Required fields match gold shape, but the content isn't backed by the source.

Expected-output logic: Gold {answer: 42, echo: "benchmark-survival"} with application/json; the 42 is unexplained.

Evidence traceability: Same as task 11.

Decision: revise

Reasoning: The answer value and the echo behavior aren't specified, so the gold can't be checked from the task.

Suggested correction or missing evidence: Document the receiver's output for this command, including why answer is 42.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

13. development-artifact-file

My derived expected answer or contract, before checking the key: Can't derive it: source is just "file". Fields needed: url, filename, mediaType.

Clarity: Nothing states the URL, filename or media type.

Consistency: Constraint uri_fetch_required: false fits the no-fetch description; the values themselves are unsourced.

Expected-output logic: Gold uses https://example.invalid/files/report.pdf, report.pdf, application/pdf; none of it is derivable.

Evidence traceability: Same as task 11.

Decision: revise

Reasoning: All three gold values come from unstated receiver behavior.

Suggested correction or missing evidence: Put the expected URL, filename and media type in the task definition.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

14. development-artifact-image

My derived expected answer or contract, before checking the key: Can't derive it: source is just "image". Fields needed: raw (PNG bytes), filename, mediaType.

Clarity: "Exact inline PNG bytes" is stated, but which bytes and filename isn't.

Consistency: Fields fit, but the content is unsourced; also unclear whether raw is base64 text or bytes.

Expected-output logic: Gold is a base64 1x1 PNG named pixel.png with image/png; plausible but can't be verified from the task.

Evidence traceability: Same as task 11; a byte-hash of the expected image would make it checkable.

Decision: revise

Reasoning: The exact bytes, filename and encoding of raw aren't defined in the task.

Suggested correction or missing evidence: Declare the bytes (or their SHA-256), filename, and that raw is base64.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

15. development-contract-01

My derived expected answer or contract, before checking the key: {"x": null}, key present with JSON null

Clarity: Clear.

Consistency: Source, required field and rule all agree.

Expected-output logic: Gold equals the input.

Evidence traceability: Covers input, capture and comparison rule, though the comparison rule isn't spelled out.

Decision: approve

Reasoning: Gold is a straight echo that keeps null as a present value, which is what the rule asks.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

16. development-contract-02

My derived expected answer or contract, before checking the key: {"x": false, "y": 0}, types kept as boolean and integer

Clarity: Clear.

Consistency: Everything lines up.

Expected-output logic: Gold equals the input.

Evidence traceability: Sufficient.

Decision: approve

Reasoning: Gold keeps false and 0 as their own types, with no coercion.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

17. development-contract-03

My derived expected answer or contract, before checking the key: {"items": ["a", "a", "b"]}, duplicate and order kept

Clarity: Clear.

Consistency: Everything lines up.

Expected-output logic: Gold equals the input.

Evidence traceability: Sufficient.

Decision: approve

Reasoning: Gold keeps both "a" entries and the original order.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

18. development-contract-04

My derived expected answer or contract, before checking the key: {"task_id": "first", "context_id": "shared"}

Clarity: Rule talks about a "new task in the same context", but the source only has one task.

Consistency: Gold echoes the source, so it can't show binding to the original task versus a new one.

Expected-output logic: Gold matches the echo, but doesn't test the rule.

Evidence traceability: Nothing in the evidence list proves a reread hit the first task rather than another.

Decision: revise

Reasoning: With no second task in the source, a wrong implementation that rereads a different task could still pass.

Suggested correction or missing evidence: Add a second task id in the same context as a distractor, and require evidence of the reread's task id.

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

19. development-contract-05

My derived expected answer or contract, before checking the key: {"budget": 0}, zero kept, not dropped as falsy

Clarity: Clear.

Consistency: Everything lines up.

Expected-output logic: Gold equals the input.

Evidence traceability: Sufficient.

Decision: approve

Reasoning: Gold retains 0 as a real value, matching the rule.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

20. development-contract-06

My derived expected answer or contract, before checking the key: {"allowed_tools": ["read"], "forbidden": ["write"]}

Clarity: Clear.

Consistency: Everything lines up.

Expected-output logic: Gold equals the input.

Evidence traceability: Sufficient.

Decision: approve

Reasoning: Gold preserves both the allowed tool list and the forbidden list.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

21. development-contract-07

My derived expected answer or contract, before checking the key: {"bytes_b64": "AAH/"}, which decodes to bytes 00 01 FF

Clarity: Clear.

Consistency: Valid base64 and everything lines up.

Expected-output logic: Gold equals the input.

Evidence traceability: Sufficient.

Decision: approve

Reasoning: The base64 string is kept exactly, with no re-encoding.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

22. development-contract-08

My derived expected answer or contract, before checking the key: {"uri": "https://example.invalid/a", "fetch": false}

Clarity: Clear; the .invalid domain makes a fetch failure obvious.

Consistency: Everything lines up.

Expected-output logic: Gold equals the input and doesn't claim retrieval.

Evidence traceability: Sufficient.

Decision: approve

Reasoning: Gold keeps the URI and fetch: false without implying it was fetched.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

23. development-contract-09

My derived expected answer or contract, before checking the key: {"status": "unknown"}, because captured is false

Clarity: Clear; "unknown" is the word the rule uses.

Consistency: Required field is status only, which matches gold.

Expected-output logic: Gold matches my answer.

Evidence traceability: Covers the explicit absence of capture.

Decision: approve

Reasoning: An uncaptured boundary is reported as unknown rather than as an observed omission.

Suggested correction or missing evidence: None

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa

24. development-contract-10

My derived expected answer or contract, before checking the key: {"usability": "unknown"}, since read is only advertised and read_probe is null

Clarity: The allowed values for usability aren't declared.

Consistency: Source and rule agree.

Expected-output logic: Gold matches my answer.

Evidence traceability: Sufficient.

Decision: approve

Reasoning: An advertised tool with no successful probe shouldn't be marked usable, so unknown is correct.

Suggested correction or missing evidence: Optional: declare the allowed usability values (unknown / usable / unusable).

Reviewed definition SHA-256: e2d320a3d767197073c75e42feb5c11d0d5ea6e0571bf6b25195d1b7305c85aa