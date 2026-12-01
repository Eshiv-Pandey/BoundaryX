"""One-request stdio adapter for the deterministic held-out reference solver.

Input is one JSON object with task_id, source, and optional constraints. The
receiver binds the ID and constraints to the selected frozen bank. Output
contains only a status, task ID, and computed answer. The solver does not
consult proposed gold.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from boundaryx.core.evidence import EvidenceError, digest, read, verify_manifest
from boundaryx.tasks.heldout_reference import answer_request


def main() -> int:
    try:
        request = json.load(sys.stdin)
        current = read(ROOT / "benchmarks/heldout/CURRENT.json")
        bank_root = ROOT / "benchmarks/heldout" / current["version"]
        verify_manifest(bank_root)
        task_bytes = (bank_root / "tasks.json").read_bytes()
        frozen_hash = read(bank_root / "freeze.json")["tasks_sha256"]
        if digest(task_bytes) != frozen_hash or current.get("tasks_sha256") != frozen_hash:
            raise EvidenceError("Selected held-out bank hash mismatch")
        tasks = json.loads(task_bytes)["tasks"]
        task_id = request.get("task_id") if isinstance(request, dict) else None
        selected = next((task for task in tasks if task.get("id") == task_id), None)
        if selected is None:
            raise EvidenceError("Task ID is absent from the selected frozen bank")
# Give the solver only the frozen task ID and constraints. Proposed gold
# is deliberately not passed to or consulted by the reference implementation.
        descriptor = {"id": selected["id"], "constraints": selected["constraints"]}
        response = answer_request(request, descriptor)
        response["bank_version"] = current["version"]
        response["tasks_sha256"] = frozen_hash
        print(json.dumps(response, ensure_ascii=False, sort_keys=True, allow_nan=False))
        return 0
    except (EvidenceError, json.JSONDecodeError, TypeError, KeyError, ValueError) as exc:
        print(json.dumps({"status": "receiver_error", "error": type(exc).__name__}, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
