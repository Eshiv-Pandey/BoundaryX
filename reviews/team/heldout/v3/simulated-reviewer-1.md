# Simulated reviewer 1 — Technical, held-out v3

AI-simulated technical perspective; not a human or independent scientific reviewer.  
Frozen task SHA-256: `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`

| # | Derived result | Judgment | Technical check |
|---|---|---|---|
| 1 | `r2,r3,r4,r1` | Approved | Category ascending, score descending, stable source order for r2/r3 tie. |
| 2 | `[1,8]`, `[10,12]` | Approved | Merge overlap and touching half-open intervals; preserve gap. |
| 3 | USD `2.72` | Approved | Exact total 2.715; final half-even rounding to cents gives 2.72. |
| 4 | l1-r1, l1-r2, l2-r1, l2-r2 | Approved | V3 now has named `name`/`revision` fields matching the declared composite key; source-order output is correct. |
| 5 | merged `{y:5}`, x conflict with base/left/right | Approved | x changed differently; y changed only on right; conflict provenance retained. |
| 6 | A→alpha, B→beta | Approved | Task IDs associate answers despite reversed arrival order. |
| 7 | invalid, `flag_type` | Approved | JSON integer 1 is not a strict Boolean. |
| 8 | tools B,C; cost 3 | Approved | D is forbidden, A costs 5, B+C is the cheapest allowed cover within budget. |
| 9 | `π\n`, 3 bytes, SHA-256 `d59279f2…939d56` | Approved | Ordered base64 frames decode to `cf 80 0a`; length and digest match. |
| 10 | ordered two-entry manifest | Approved | `a.txt`: 1 byte, SHA-256 `ca9781…ee48bb`; `b.bin`: 2 bytes, SHA-256 `06eb7d…9389b8`. |
| 11 | `snapshot_conflict`, versions `[7,8]` | Approved | Mixed versions violate single-snapshot requirement. |
| 12 | event order `[e1,e2]`, retry count 1 | Approved | Duplicate e1 is one retry; dependency places e1 before e2. |
| 13 | effective scope `[read]` | Approved | Parent/child intersection is exactly read. |
| 14 | x=1.25m, y=−0.5m | Approved | Exact factor 1/1000 preserves sign and IDs. |
| 15 | `2024-02-29T18:00:00Z` | Approved | Subtracting +05:30 preserves the leap-day instant. |
| 16 | `1/4` | Approved | Exact rational sum reduces to one quarter. |
| 17 | normalization conflict at `é`, preserve both originals | Approved | NFC maps composed and decomposed spellings to one normalized key; gold retains both entries. |
| 18 | incompatible schema; lost `integrity` | Approved | V3 explicitly declares source-required fields and receiver-supported fields; their set difference is integrity. |
| 19 | root `e5a01fee…963f94a` | Approved | SHA256(raw a) and SHA256(raw b) binary digests concatenated, then hashed; matches gold. |
| 20 | task root-task; edge main→aux; URI bound to aux | Approved | Nested reference identity and URI association match the source. |

All 20 proposed answers are technically consistent with the stated finite fixtures. This does not establish execution support or held-out performance.
