# What to share with teammates

The supervisor observes progress; she does not review tasks, approve gold or sign off on evaluation. This replaces the earlier supervisor-review requirement. The ordinary review policy calls for two distinct teammates, but the owner has waived that step for the current development and held-out v3 proposal banks as described below. Their human decision forms remain blank. Two human reviews of superseded development v1 were later submitted and resolved separately; they do not bind to v3.

Owner exception: for current development v3 and held-out v3, the owner waived teammate review due to time constraints and authorized three AI review perspectives. These are from one AI system, not independent human reviewers. The waiver does not establish human-approved gold or route support; see `reviews/team/development/AI_REVIEW_POLICY.md`.

## Teammates: start with the 24 development examples

For any optional future human review, share the [current v3 packet](../reviews/team/development/v3/README.md). Each reviewer should receive:

1. `reviews/team/development/v3/TASKS.md`: task definitions, source inputs, required fields, constraints, success criteria and evidence requirements.
2. Their own `reviews/team/development/v3/reviewer-1.md` or `reviewer-2.md`: blank form, including a place to derive the expected answer.
3. `reviews/team/development/v3/PROPOSED_GOLD.md`: current proposed answers, to check only after making their own attempt.

Ask each person to review independently before discussing answers. They assess clarity, consistency, expected-output logic and evidence traceability. They are not certifying domain expertise or overall scientific novelty. Budget about one to two hours for the first 24 examples, adjusting for difficulty.

For every task, record a name, the supplied definition hash, approve/revise/uncertain, a reason, and specific corrections if needed. Derive the expected answer from the source and rules first; then compare with the proposed gold. Flag confusing required-field names, omitted conditions, unsupported assumptions and missing evidence. An uncertain or revise decision stays pending. Do not fill approval automatically because a test passes.

If human reviews are later requested, return the two completed forms separately. Record judgments in the corresponding bank’s `review-decisions.json`, document disagreements, and bind each decision to that bank’s hash. Keep uncertainty visible. Do not invent a resolution or supervisor judgment. The Markdown forms are the readable entry point; JSON is the machine-readable record.

Suggested message to send yourself:

> Please independently review these 24 BoundaryX tasks. Derive the expected answers from the inputs, then check the proposed answers. Flag unclear instructions, wrong outputs, missing constraints or weak evidence, and return your completed review form with reasons.

## Then: review the 20 held-out proposals separately

The heldout/ folder contains the selected v2 definitions and separate forms. These are twenty proposals, not forty tasks across v1/v2. Their gold is provisional and no evaluation has run. Review the definitions and gold before qualified execution; do not use held-out outcomes to tune implementation. Any correction to task/gold needs a new freeze. The present task-file hash remains dcc3a6e6b48c9281c27a03421ede77448bbd047874779fe1be6133dbb6a14efa.

Two distinct named teammate approvals must bind that hash; one review, a repeated reviewer, stale approvals or unresolved disagreements do not qualify a task. The supervisor is not an eligibility gate. Completing human review does not itself establish route/solver support for the new families.

## Optional technical review

For teammates reviewing the implementation, share [ARCHITECTURE](ARCHITECTURE.md), [METRICS](METRICS.md), [EXPERIMENT_PROTOCOL](EXPERIMENT_PROTOCOL.md), [LIMITATIONS](LIMITATIONS.md), the independent verifier and its tests. Look for runner/verifier overlap, incorrect denominators, task/context rebinding, missing evidence, conflated historical/fresh results and held-out leakage. Record concrete findings separately from gold review.

## Supervisor: progress only

Share [the short progress page](PROGRESS_FOR_SUPERVISOR.md), the artifact/protocol figures and the latest CI status. Explain what runs, what was reproduced and what remains. No reviewer form, approval request or signature is required from her.

BoundaryX is private. Teammates need repository access to use the GitHub links; otherwise share the exported ZIP. The packet contains no credentials or original local preservation archives.
