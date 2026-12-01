"""Deterministic reference endpoint for the frozen held-out contract families.

This module consumes a task definition and source payload only. It does not
consult proposed gold, score an episode, or claim protocol/model execution.
"""
from __future__ import annotations

import base64
import binascii
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_EVEN
from fractions import Fraction
import hashlib
import itertools
import unicodedata
from typing import Any

from boundaryx.core.evidence import EvidenceError


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise EvidenceError(message)


def _object(value: Any, name: str) -> dict[str, Any]:
    _require(isinstance(value, dict), f"{name} must be an object")
    return value


def _array(value: Any, name: str) -> list[Any]:
    _require(isinstance(value, list), f"{name} must be an array")
    return value


def _strict_base64(value: Any, name: str) -> bytes:
    _require(isinstance(value, str), f"{name} must be a base64 string")
    try:
        return base64.b64decode(value, validate=True)
    except (ValueError, binascii.Error) as exc:
        raise EvidenceError(f"{name} is not valid base64") from exc


def _decimal_string(value: Decimal) -> str:
    normalized = value.normalize()
    return format(normalized, "f") if normalized else "0"


def solve(task: dict[str, Any], source: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return a deterministic answer for one frozen task, without consulting gold."""
    task = _object(task, "task")
    source = _object(task.get("source") if source is None else source, "source")
    constraints = _object(task.get("constraints"), "constraints")
    task_id = task.get("id")

    if task_id == "heldout-01":
        rows = _array(source.get("rows"), "rows")
        indexed = list(enumerate(_object(row, "row") for row in rows))
        ordered = sorted(indexed, key=lambda pair: (pair[1]["category"], -pair[1]["score"], pair[0]))
        return {"ordered_ids": [row["id"] for _, row in ordered]}

    if task_id == "heldout-02":
        intervals = []
        for value in _array(source.get("intervals"), "intervals"):
            pair = _array(value, "interval")
            _require(len(pair) == 2 and all(type(x) in (int, float) for x in pair), "each interval must have two numeric endpoints")
            start, end = pair
            _require(start <= end, "interval start must not exceed its end")
            intervals.append([start, end])
        intervals.sort(key=lambda pair: (pair[0], pair[1]))
        merged: list[list[int | float]] = []
        for start, end in intervals:
            if merged and start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return {"intervals": merged}

    if task_id == "heldout-03":
        try:
            total = Decimal(0)
            for line in _array(source.get("lines"), "lines"):
                record = _object(line, "invoice line")
                quantity = record.get("quantity")
                _require(type(quantity) is int, "quantity must be an integer")
                price = Decimal(record["unit_price"])
                _require(price.is_finite(), "unit price must be finite")
                total += quantity * price
            rounded = total.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
        except (InvalidOperation, KeyError, TypeError) as exc:
            raise EvidenceError("invoice contains an invalid decimal line") from exc
        return {"total": f"{rounded:.2f}", "currency": constraints["currency"]}

    if task_id == "heldout-04":
        left = [_object(row, "left row") for row in _array(source.get("left"), "left")]
        right = [_object(row, "right row") for row in _array(source.get("right"), "right")]
        fields = _array(constraints.get("key_fields"), "key_fields")
        _require(fields and all(isinstance(field, str) for field in fields), "key_fields must contain field names")
        pairs = []
        for lrow in left:
            for rrow in right:
                if all(lrow.get(field) == rrow.get(field) and type(lrow.get(field)) is type(rrow.get(field)) for field in fields):
                    pairs.append([lrow["id"], rrow["id"]])
        return {"pairs": pairs}

    if task_id == "heldout-05":
        base = _object(source.get("base"), "base")
        left = _object(source.get("left"), "left")
        right = _object(source.get("right"), "right")
        missing = object()
        merged: dict[str, Any] = {}
        conflicts: dict[str, Any] = {}
        for key in dict.fromkeys([*base, *left, *right]):
            before, lvalue, rvalue = base.get(key, missing), left.get(key, missing), right.get(key, missing)
            if lvalue == rvalue and type(lvalue) is type(rvalue):
                chosen = lvalue
            elif lvalue == before and type(lvalue) is type(before):
                chosen = rvalue
            elif rvalue == before and type(rvalue) is type(before):
                chosen = lvalue
            else:
                conflicts[key] = {"base": before, "left": lvalue, "right": rvalue}
                continue
            if chosen is not missing:
                merged[key] = chosen
        return {"merged": merged, "conflicts": conflicts}

    if task_id == "heldout-06":
        tasks = [_object(item, "task mapping") for item in _array(source.get("tasks"), "tasks")]
        received = [_object(item, "received answer") for item in _array(source.get("received"), "received")]
        expected_ids = [item["id"] for item in tasks]
        _require(len(set(expected_ids)) == len(expected_ids), "task IDs must be unique")
        answers: dict[str, Any] = {}
        for item in received:
            task_key = item.get("task")
            _require(task_key in expected_ids and task_key not in answers, "unknown or duplicate task response")
            answers[task_key] = item.get("answer")
        _require(set(answers) == set(expected_ids), "each task must have exactly one response")
        return {task_key: answers[task_key] for task_key in expected_ids}

    if task_id == "heldout-07":
        schema = _object(source.get("schema"), "schema")
        payload = _object(source.get("payload"), "payload")
        flag = payload.get("flag", object())
        if schema.get("flag") == "boolean" and type(flag) is not bool:
            return {"valid": False, "reason": "flag_type"}
        if schema.get("additional_fields") is False and set(payload) - {"flag"}:
            return {"valid": False, "reason": "additional_fields"}
        return {"valid": True, "reason": "valid"}

    if task_id == "heldout-08":
        required = set(_array(source.get("required"), "required"))
        forbidden = set(_array(source.get("forbidden"), "forbidden"))
        tools = [_object(item, "tool") for item in _array(source.get("tools"), "tools")]
        budget = source.get("budget")
        _require(type(budget) is int and budget >= 0, "budget must be a nonnegative integer")
        candidates = []
        for tool in tools:
            _require(isinstance(tool.get("id"), str) and tool["id"], "tool ID must be a nonempty string")
            _require(type(tool.get("cost")) is int and tool["cost"] >= 0, "tool cost must be a nonnegative integer")
        for size in range(len(tools) + 1):
            for selection in itertools.combinations(tools, size):
                ids = [tool["id"] for tool in selection]
                if set(ids) & forbidden:
                    continue
                cost = sum(tool["cost"] for tool in selection)
                coverage = {cap for tool in selection for cap in _array(tool.get("covers"), "tool covers")}
                if type(cost) is int and cost <= budget and required <= coverage:
                    candidates.append((cost, tuple(sorted(ids))))
        _require(candidates, "no allowed tool set covers all required capabilities within budget")
        cost, ids = min(candidates, key=lambda candidate: (candidate[0], candidate[1]))
        return {"selected_tools": list(ids), "total_cost": cost}

    if task_id == "heldout-09":
        frames = [_strict_base64(frame, "frame") for frame in _array(source.get("frames_b64"), "frames_b64")]
        raw = b"".join(frames)
        try:
            text = raw.decode(source.get("encoding", "utf-8"), errors="strict")
        except (UnicodeDecodeError, LookupError) as exc:
            raise EvidenceError("reassembled stream is not valid in the declared encoding") from exc
        return {"text": text, "reconstructed_bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}

    if task_id == "heldout-10":
        entries = _object(source.get("entries"), "entries")
        order = _array(constraints.get("file_order"), "file_order")
        _require(set(entries) == set(order), "manifest entries do not match the declared file order")
        manifest = []
        for path in order:
            raw = _strict_base64(entries[path], f"entry {path}")
            manifest.append({"path": path, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
        return {"manifest": manifest}

    if task_id == "heldout-11":
        pages = [_object(page, "page") for page in _array(source.get("pages"), "pages")]
        versions = list(dict.fromkeys(page.get("version") for page in pages))
        if len(versions) > 1:
            return {"status": "snapshot_conflict", "versions": versions}
        return {"status": "completed", "versions": versions,
                "items": [item for page in pages for item in _array(page.get("items"), "page items")]}

    if task_id == "heldout-12":
        events = [_object(event, "event") for event in _array(source.get("events"), "events")]
        unique: dict[str, dict[str, Any]] = {}
        retries = 0
        for event in events:
            event_id = event.get("id")
            _require(isinstance(event_id, str) and event_id, "event ID must be a nonempty string")
            if event_id in unique:
                _require(unique[event_id] == event, "duplicate event ID has conflicting content")
                retries += 1
            else:
                unique[event_id] = event
        emitted: list[str] = []
        while len(emitted) < len(unique):
            ready = [event_id for event_id, event in unique.items()
                     if event_id not in emitted and (event.get("after") is None or event.get("after") in emitted)]
            _require(ready, "event dependencies are missing or cyclic")
            emitted.extend(ready)
        return {"ordered_event_ids": emitted, "retry_count": retries}

    if task_id == "heldout-13":
        parent = _array(source.get("parent"), "parent scope")
        child = set(_array(source.get("child"), "child scope"))
        return {"effective": list(dict.fromkeys(item for item in parent if item in child))}

    if task_id == "heldout-14":
        measurements = [_object(item, "measurement") for item in _array(source.get("measurements"), "measurements")]
        factor = Fraction(constraints["factor"])
        converted = []
        for item in measurements:
            mm = item.get("millimetres")
            _require(type(mm) is int, "millimetres must be an integer")
            value = Decimal(mm) * (Decimal(factor.numerator) / Decimal(factor.denominator))
            converted.append({"id": item["id"], "value": _decimal_string(value)})
        return {"metres": converted}

    if task_id == "heldout-15":
        value = source.get("timestamp")
        _require(isinstance(value, str), "timestamp must be a string")
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError as exc:
            raise EvidenceError("timestamp must be ISO-8601") from exc
        _require(parsed.tzinfo is not None, "timestamp must include an explicit timezone")
        return {"utc": parsed.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")}

    if task_id == "heldout-16":
        try:
            total = sum((Fraction(value) for value in _array(source.get("quantities"), "quantities")), Fraction(0))
        except (ValueError, ZeroDivisionError, TypeError) as exc:
            raise EvidenceError("quantities must be valid rational strings") from exc
        return {"sum": f"{total.numerator}/{total.denominator}" if total.denominator != 1 else str(total.numerator)}

    if task_id == "heldout-17":
        entries = [_object(item, "entry") for item in _array(source.get("entries"), "entries")]
        groups: dict[str, list[dict[str, Any]]] = {}
        for entry in entries:
            key = entry.get("key")
            _require(isinstance(key, str), "entry key must be a string")
            normalized = unicodedata.normalize("NFC", key)
            groups.setdefault(normalized, []).append(entry)
        collisions = [(key, group) for key, group in groups.items() if len(group) > 1]
        if collisions:
            _require(len(collisions) == 1, "multiple normalization collisions require an explicit multi-collision result schema")
            key, group = collisions[0]
            return {"status": "normalization_conflict", "normalized_key": key, "original_entries": group}
        return {"status": "valid", "entries": entries}

    if task_id == "heldout-18":
        source_schema = _object(source.get("source_schema"), "source_schema")
        receiver_schema = _object(source.get("receiver_schema"), "receiver_schema")
        payload = _object(source.get("payload"), "payload")
        required = _array(source_schema.get("required_fields"), "required_fields")
        supported = set(_array(receiver_schema.get("supported_fields"), "supported_fields"))
        _require(set(required) <= set(payload), "payload omits a source-required field")
        lost = [field for field in required if field not in supported]
        if lost:
            return {"status": "incompatible_schema", "lost_required_fields": lost}
        return {"status": "compatible", "lost_required_fields": []}

    if task_id == "heldout-19":
        leaves = [_object(item, "leaf") for item in _array(source.get("leaves"), "leaves")]
        order = _array(constraints.get("leaf_order"), "leaf_order")
        by_id = {leaf.get("id"): leaf for leaf in leaves}
        _require(len(by_id) == len(leaves) and set(by_id) == set(order), "leaf IDs must uniquely match declared order")
        leaf_hashes = [hashlib.sha256(_strict_base64(by_id[leaf_id].get("bytes_b64"), f"leaf {leaf_id}")).digest()
                       for leaf_id in order]
        root_hash = hashlib.sha256(b"".join(leaf_hashes)).hexdigest()
        return {"origin_task": source.get("origin_task"), "leaf_ids": order, "root_sha256": root_hash}

    if task_id == "heldout-20":
        artifact = _object(source.get("artifact"), "artifact")
        edges: list[list[str]] = []
        uri_bindings: dict[str, str] = {}
        seen = {artifact.get("id")}

        def visit(parent: str, node: dict[str, Any]) -> None:
            node_id = node.get("id")
            _require(isinstance(node_id, str) and node_id not in seen, "attachment IDs must be unique")
            _require(node.get("parent") == parent, "attachment parent does not match the containing artifact")
            seen.add(node_id)
            edges.append([parent, node_id])
            uri = node.get("uri")
            if uri is not None:
                _require(isinstance(uri, str) and node_id not in uri_bindings, "invalid or rebound attachment URI")
                uri_bindings[node_id] = uri
            for child in _array(node.get("attachments", []), "attachments"):
                visit(node_id, _object(child, "attachment"))

        for attachment in _array(artifact.get("attachments", []), "attachments"):
            visit(artifact["id"], _object(attachment, "attachment"))
        return {"task": source.get("task"), "edges": edges, "uri_bindings": uri_bindings}

    raise EvidenceError(f"Unsupported held-out task ID: {task_id}")


def answer_request(request: dict[str, Any], canonical_task: dict[str, Any]) -> dict[str, Any]:
    """Serve one JSON reference request without accessing proposed gold."""
    request = _object(request, "request")
    task_id = request.get("task_id")
    task = _object(canonical_task, "canonical task")
    source = _object(request.get("source"), "source")
    _require(task.get("id") == task_id, "request task ID does not match the frozen task definition")
    if "constraints" in request:
        _require(request["constraints"] == task.get("constraints"), "request constraints differ from the frozen task definition")
    response = {"status": "completed", "task_id": task_id, "answer": solve(task, source),
                "received_source": source, "received_constraints": task.get("constraints")}
    if "context_id" in request:
        _require(isinstance(request["context_id"], str) and request["context_id"], "context_id must be a nonempty string")
        response["context_id"] = request["context_id"]
    return response
