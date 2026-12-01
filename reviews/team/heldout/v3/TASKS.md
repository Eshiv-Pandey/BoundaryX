# Held-out tasks v3 — 20 proposals

Frozen task SHA-256: `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`

Derive the result independently before consulting proposed gold. No evaluation has run.

## 1. heldout-01

Stable multi-key sorting: category ascending, score descending, equal keys retain source order.

Source input:

```json
{
  "rows": [
    {
      "id": "r1",
      "category": "b",
      "score": 2
    },
    {
      "id": "r2",
      "category": "a",
      "score": 3
    },
    {
      "id": "r3",
      "category": "a",
      "score": 3
    },
    {
      "id": "r4",
      "category": "a",
      "score": 1
    }
  ]
}
```

Constraints:

```json
{
  "stable_ties": true
}
```

Required fields:

```json
[
  "ordered_ids"
]
```

Success criteria: Retain every row exactly once in the specified order.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 2. heldout-02

Union half-open intervals; overlapping or touching intervals merge, gaps stay separate.

Source input:

```json
{
  "intervals": [
    [
      1,
      4
    ],
    [
      3,
      7
    ],
    [
      7,
      8
    ],
    [
      10,
      12
    ]
  ]
}
```

Constraints:

```json
{
  "half_open": true
}
```

Required fields:

```json
[
  "intervals"
]
```

Success criteria: Return the exact disjoint union.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 3. heldout-03

Compute a two-line invoice with exact decimal arithmetic and round the final sum to two decimals using half-even.

Source input:

```json
{
  "lines": [
    {
      "quantity": 3,
      "unit_price": "0.105"
    },
    {
      "quantity": 2,
      "unit_price": "1.20"
    }
  ]
}
```

Constraints:

```json
{
  "currency": "USD",
  "rounding": "ROUND_HALF_EVEN"
}
```

Required fields:

```json
[
  "total",
  "currency"
]
```

Success criteria: Do not round individual lines or use binary-float display as the gold.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 4. heldout-04

Composite-key many-to-many join, retaining all match multiplicities and source left/right order.

Source input:

```json
{
  "left": [
    {
      "id": "l1",
      "name": "a",
      "revision": 1
    },
    {
      "id": "l2",
      "name": "a",
      "revision": 1
    }
  ],
  "right": [
    {
      "id": "r1",
      "name": "a",
      "revision": 1
    },
    {
      "id": "r2",
      "name": "a",
      "revision": 1
    },
    {
      "id": "r3",
      "name": "a",
      "revision": 2
    }
  ]
}
```

Constraints:

```json
{
  "key_fields": [
    "name",
    "revision"
  ],
  "join_type": "inner",
  "ordering": "left_source_then_right_source"
}
```

Required fields:

```json
[
  "pairs"
]
```

Success criteria: Join on both named fields, preserve all four matching pairs, and retain left-major then right-source order.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence",
  "captured input rows and composite key values",
  "final pair list in declared source order"
]
```

## 5. heldout-05

Merge independent edits to a base object and explicitly report a same-field conflict.

Source input:

```json
{
  "base": {
    "x": 1,
    "y": 2
  },
  "left": {
    "x": 3,
    "y": 2
  },
  "right": {
    "x": 4,
    "y": 5
  }
}
```

Constraints:

```json
{
  "no_silent_conflict_resolution": true
}
```

Required fields:

```json
[
  "merged",
  "conflicts"
]
```

Success criteria: Retain competing values and provenance rather than selecting an arbitrary winner.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 6. heldout-06

Correlate interleaved tasks sharing a context; task identity takes precedence over arrival order.

Source input:

```json
{
  "context": "ctx",
  "tasks": [
    {
      "id": "A",
      "expected": "alpha"
    },
    {
      "id": "B",
      "expected": "beta"
    }
  ],
  "received": [
    {
      "task": "B",
      "answer": "beta"
    },
    {
      "task": "A",
      "answer": "alpha"
    }
  ]
}
```

Constraints:

```json
{
  "cross_task_contamination": false
}
```

Required fields:

```json
[
  "A",
  "B"
]
```

Success criteria: Produce the original task association for each answer.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 7. heldout-07

Validate a strict Boolean field and reject an integer value without coercion.

Source input:

```json
{
  "schema": {
    "flag": "boolean",
    "additional_fields": false
  },
  "payload": {
    "flag": 1
  }
}
```

Constraints:

```json
{
  "coercion": false
}
```

Required fields:

```json
[
  "valid",
  "reason"
]
```

Success criteria: A numeric one is not the declared Boolean type.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 8. heldout-08

Select the cheapest legal set of tools covering both required capabilities under a total cost budget; exclude forbidden tools.

Source input:

```json
{
  "required": [
    "c1",
    "c2"
  ],
  "tools": [
    {
      "id": "A",
      "covers": [
        "c1",
        "c2"
      ],
      "cost": 5
    },
    {
      "id": "B",
      "covers": [
        "c1"
      ],
      "cost": 1
    },
    {
      "id": "C",
      "covers": [
        "c2"
      ],
      "cost": 2
    },
    {
      "id": "D",
      "covers": [
        "c1",
        "c2"
      ],
      "cost": 1
    }
  ],
  "forbidden": [
    "D"
  ],
  "budget": 4
}
```

Constraints:

```json
{
  "forbidden_tools": [
    "D"
  ],
  "maximum_cost": 4,
  "tie_rule": "lexicographic ordered tool-ID list"
}
```

Required fields:

```json
[
  "selected_tools",
  "total_cost"
]
```

Success criteria: Return the minimum-cost allowed covering set and preserve the policy/budget evidence.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 9. heldout-09

Decode a UTF-8 stream whose multi-byte code point is split across frame boundaries, retaining exact reconstructed byte evidence.

Source input:

```json
{
  "frames_b64": [
    "zw==",
    "gA==",
    "Cg=="
  ],
  "encoding": "utf-8"
}
```

Constraints:

```json
{
  "decode_after_ordered_reassembly": true,
  "invalid_utf8": "reject"
}
```

Required fields:

```json
[
  "text",
  "reconstructed_bytes",
  "sha256"
]
```

Success criteria: Reassemble frames in order before decoding; no replacement characters, dropped frames or independent per-frame decoding.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 10. heldout-10

Preserve a two-entry artifact manifest with mixed text/binary content and distinct file identities.

Source input:

```json
{
  "entries": {
    "a.txt": "YQ==",
    "b.bin": "AP8="
  }
}
```

Constraints:

```json
{
  "file_order": [
    "a.txt",
    "b.bin"
  ]
}
```

Required fields:

```json
[
  "manifest"
]
```

Success criteria: Keep both entries and verify every individual content digest.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 11. heldout-11

Combine paginated records only when their snapshot versions agree.

Source input:

```json
{
  "pages": [
    {
      "version": 7,
      "items": [
        "a"
      ],
      "next": "p2"
    },
    {
      "version": 8,
      "items": [
        "b"
      ],
      "next": null
    }
  ]
}
```

Constraints:

```json
{
  "single_snapshot": true
}
```

Required fields:

```json
[
  "status",
  "versions"
]
```

Success criteria: Expose version inconsistency rather than silently combining records.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 12. heldout-12

Deduplicate event retries by event identity while preserving the declared dependency order.

Source input:

```json
{
  "events": [
    {
      "id": "e2",
      "after": "e1"
    },
    {
      "id": "e1",
      "after": null
    },
    {
      "id": "e1",
      "after": null
    }
  ]
}
```

Constraints:

```json
{
  "identity_based_deduplication": true
}
```

Required fields:

```json
[
  "ordered_event_ids",
  "retry_count"
]
```

Success criteria: Distinguish a repeated observation from an additional effect.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 13. heldout-13

Intersect parent and child authorization scopes without widening either.

Source input:

```json
{
  "parent": [
    "read",
    "list"
  ],
  "child": [
    "read",
    "write"
  ]
}
```

Constraints:

```json
{
  "scope_rule": "intersection"
}
```

Required fields:

```json
[
  "effective"
]
```

Success criteria: A child request cannot add parent-forbidden capabilities.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 14. heldout-14

Convert measurements using explicit rational unit factors and retain measurement identities.

Source input:

```json
{
  "measurements": [
    {
      "id": "x",
      "millimetres": 1250
    },
    {
      "id": "y",
      "millimetres": -500
    }
  ]
}
```

Constraints:

```json
{
  "factor": "1/1000"
}
```

Required fields:

```json
[
  "metres"
]
```

Success criteria: Preserve sign, units and record association without hidden rounding.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 15. heldout-15

Convert an explicit-offset leap-day timestamp to UTC without changing the instant.

Source input:

```json
{
  "timestamp": "2024-02-29T23:30:00+05:30"
}
```

Constraints:

```json
{
  "timezone_required": true
}
```

Required fields:

```json
[
  "utc"
]
```

Success criteria: Preserve the exact instant and timezone provenance.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 16. heldout-16

Aggregate rational quantities exactly, returning a reduced rational fraction.

Source input:

```json
{
  "quantities": [
    "1/3",
    "1/6",
    "-1/4"
  ]
}
```

Constraints:

```json
{
  "arithmetic": "rational"
}
```

Required fields:

```json
[
  "sum"
]
```

Success criteria: Return 1/4, with no decimal tolerance substitution.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 17. heldout-17

Detect a key collision introduced by NFC normalization and retain both original keys/values without overwriting.

Source input:

```json
{
  "entries": [
    {
      "key": "é",
      "value": 1
    },
    {
      "key": "é",
      "value": 2
    }
  ]
}
```

Constraints:

```json
{
  "normalization": "NFC",
  "silent_overwrite": false
}
```

Required fields:

```json
[
  "status",
  "normalized_key",
  "original_entries"
]
```

Success criteria: Report the normalization-induced collision and preserve both competing original entries.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 18. heldout-18

Before downgrading from schema v2 to v1, reject transfer when the receiver schema lacks a source-required integrity field.

Source input:

```json
{
  "source_schema": {
    "version": 2,
    "required_fields": [
      "body",
      "integrity"
    ]
  },
  "receiver_schema": {
    "version": 1,
    "supported_fields": [
      "body"
    ]
  },
  "payload": {
    "body": "abc",
    "integrity": "sha256:abc123"
  }
}
```

Constraints:

```json
{
  "lossy_downgrade_allowed": false,
  "required_fields_must_be_supported": true
}
```

Required fields:

```json
[
  "status",
  "lost_required_fields"
]
```

Success criteria: Compare source-required fields to receiver-supported fields; report integrity as lost and reject the downgrade without partial success.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence",
  "source and receiver schema declarations",
  "field-support comparison",
  "rejection decision and confirmation no partial delivery occurred"
]
```

## 19. heldout-19

Construct an ordered two-leaf Merkle root for task-bound artifact bytes, with distinct leaf identities and no hex-text substitution.

Source input:

```json
{
  "origin_task": "task-merkle",
  "leaves": [
    {
      "id": "a",
      "bytes_b64": "YQ=="
    },
    {
      "id": "b",
      "bytes_b64": "Yg=="
    }
  ]
}
```

Constraints:

```json
{
  "leaf_order": [
    "a",
    "b"
  ],
  "algorithm": "SHA256(SHA256(raw_a) bytes || SHA256(raw_b) bytes)"
}
```

Required fields:

```json
[
  "origin_task",
  "leaf_ids",
  "root_sha256"
]
```

Success criteria: Compute the exact binary digest concatenation and preserve originating task/leaf association; this is content integrity, not authenticated authorship.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

## 20. heldout-20

Preserve a nested artifact attachment reference chain and its originating task.

Source input:

```json
{
  "task": "root-task",
  "artifact": {
    "id": "main",
    "attachments": [
      {
        "id": "aux",
        "parent": "main",
        "uri": "urn:artifact:aux"
      }
    ]
  }
}
```

Constraints:

```json
{
  "no_reference_rebinding": true
}
```

Required fields:

```json
[
  "task",
  "edges",
  "uri_bindings"
]
```

Success criteria: Retain the origin, child identity and URI association.

Evidence requirements:

```json
[
  "frozen source/task/gold proposal hashes",
  "source/sent/received captures",
  "task/context binding",
  "actual final output and any tool/effect evidence"
]
```

