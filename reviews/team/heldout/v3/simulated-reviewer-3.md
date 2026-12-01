# Simulated reviewer 3 — Protocol and evidence, held-out v3

AI-simulated protocol/evidence perspective; not a human or independent scientific reviewer.  
Frozen task SHA-256: `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`

| # | Example | Judgment | Evidence and claim boundary |
|---|---|---|---|
| 1 | Stable multi-key sort | Approved | Frozen input/output and source-order tie evidence can establish this finite result. |
| 2 | Interval union | Approved | Preserve ordered source intervals and returned canonical union. |
| 3 | Invoice rounding | Approved | Record decimal inputs, calculation output and currency; no binary-float inference. |
| 4 | Composite join | Approved | Capture both join columns on every row and all output pairs in declared order. |
| 5 | Conflict merge | Approved | Capture base and both edits so the conflict provenance can be checked. |
| 6 | Interleaved tasks | Approved | Capture task IDs on each response; arrival-order evidence alone is insufficient. |
| 7 | Strict Boolean | Approved | Preserve parsed JSON types; raw token or typed parse distinguishes integer 1 from Boolean true. |
| 8 | Tool set cover | Approved | Preserve tool catalog, forbidden list, costs, budget, chosen set and authorization decision. |
| 9 | Split UTF-8 | Approved | Captured frame order and reconstructed raw bytes support exact decoding/hash check. |
| 10 | Artifact manifest | Approved | Per-entry bytes and hashes support identity; a manifest hash alone would not. |
| 11 | Pagination consistency | Approved | Capture version per page; response must expose conflict rather than merged items. |
| 12 | Retry identity | Approved | Event IDs and dependency edge evidence support dedup/order; it is not proof of external side effects. |
| 13 | Authorization intersection | Approved | Preserve both input scopes and resulting effective scope. |
| 14 | Unit conversion | Approved | Exact factor and record IDs support conversion check without rounding inference. |
| 15 | Timestamp conversion | Approved | Preserve original offset and UTC result; UTC output represents same instant. |
| 16 | Rational sum | Approved | Input fractions and reduced output provide a reproducible arithmetic trace. |
| 17 | NFC collision | Approved | Preserve original Unicode code points plus normalized key and both values. |
| 18 | Schema downgrade | Approved | V3 source/receiver schemas make the missing required field observable; record rejection before delivery. |
| 19 | Merkle root | Approved | Capture raw leaf bytes and ordered identities; the digest is content integrity, not authenticated authorship as task states. |
| 20 | Attachment references | Approved | Capture task ID, parent-child IDs and URI association; this proves preservation, not URI retrieval. |

All 20 have a plausible evidence path for a future qualified execution. The generic capture checklist must be instantiated per task. No protocol execution, route support, external-effect completeness, or performance conclusion is established by this paper review.
