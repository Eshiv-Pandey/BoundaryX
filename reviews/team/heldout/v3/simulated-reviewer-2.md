# Simulated reviewer 2 — Quality and validation, held-out v3

AI-simulated quality perspective; not a human or independent scientific reviewer.  
Frozen task SHA-256: `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`

| # | Example | Judgment | Clarity, consistency, and evidence check |
|---|---|---|---|
| 1 | Stable multi-key sort | Approved | Both sort keys and stable tie behavior are stated; all IDs appear once. |
| 2 | Half-open interval union | Approved | Touching endpoints merge by explicit rule; gap remains separate. |
| 3 | Decimal invoice | Approved | Currency and final half-even rounding are specified; no line-level rounding. |
| 4 | Composite join | Approved | V3 field names now exist in source; inner join and left-major/right-source ordering are explicit. |
| 5 | Three-way merge | Approved | Conflict object preserves all three values; nonconflicting y takes the only edit. |
| 6 | Interleaved task correlation | Approved | Same context, distinct task IDs, reversed receive order make identity check concrete. |
| 7 | Strict Boolean schema | Approved | Numeric one and Boolean type distinction are explicit; expected reason is named. |
| 8 | Capability set cover | Approved | Forbidden tool and budget constrain a unique cheapest valid solution. |
| 9 | Split UTF-8 stream | Approved | Frame sequence, encoding, reconstructed byte length, digest, and invalid-input behavior are specified. |
| 10 | Mixed artifact manifest | Approved | Paths, byte lengths, per-entry digests, and order are explicit. |
| 11 | Snapshot consistency | Approved | Versions 7 and 8 demonstrate the exact conflict condition. |
| 12 | Retry deduplication | Approved | Identity and dependency order distinguish retry from a new event. |
| 13 | Scope intersection | Approved | Rule is explicit and result does not widen either input. |
| 14 | Rational unit conversion | Approved | Factor, signs, IDs and exact decimal strings are supplied. |
| 15 | UTC conversion | Approved | Explicit offset and leap day avoid local-time ambiguity; output is equivalent UTC instant. |
| 16 | Rational aggregate | Approved | Rational arithmetic and reduced answer are explicit. |
| 17 | NFC collision | Approved | Both original spellings/values are retained; no silent overwrite. |
| 18 | Schema downgrade | Approved | V3 defines both schemas and the required field; downgrade rejection is auditable. |
| 19 | Merkle root | Approved | Leaf order, binary digest concatenation, task identity, and non-authorship limitation are stated. |
| 20 | Attachment chain | Approved | Parent-child edge and URI binding identify the expected association. |

The common evidence list is suitable as a minimum capture checklist, but is not proof of authenticated provenance or unobserved effects. The bank explicitly remains unexecuted; the review validates proposed contracts only.
