"""Run a bounded local-model pilot on development tasks only."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "benchmarks" / "development" / "v3" / "tasks.json"
MODEL = "qwen3:1.7b"
TASK_COUNT = 5
SCORED_FIELDS = ("expected_answer", "expected_target", "expected_task_id")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def value_shape(value: Any) -> Any:
    """Describe the proposed answer structure without revealing its values."""
    if isinstance(value, dict):
        return {key: value_shape(item) for key, item in value.items()}
    if isinstance(value, list):
        return [value_shape(value[0])] if value else []
    if isinstance(value, bool):
        return "<boolean>"
    if isinstance(value, int):
        return "<integer>"
    if isinstance(value, float):
        return "<number>"
    if isinstance(value, str):
        return "<string>"
    if value is None:
        return None
    raise TypeError("unsupported answer schema value")


def resolve_ollama(explicit: str | None) -> str:
    candidate = explicit or os.environ.get("OLLAMA_EXE")
    if candidate:
        path = Path(candidate)
        if path.is_file():
            return str(path)
        raise FileNotFoundError("Ollama executable not found: " + candidate)
    from shutil import which
    found = which("ollama")
    if found:
        return found
    raise FileNotFoundError("Set --ollama or OLLAMA_EXE to the local Ollama executable")


def invoke(executable: str, model: str, prompt: str, timeout: int) -> tuple[str, int]:
    env = dict(os.environ)
    env["OLLAMA_NOHISTORY"] = "1"
    completed = subprocess.run(
        [executable, "run", "--hidethinking", "--format", "json", model, prompt],
        cwd=ROOT, env=env, stdin=subprocess.DEVNULL, capture_output=True,
        text=True, encoding="utf-8", errors="replace", timeout=timeout, check=False,
    )
    return completed.stdout.strip(), completed.returncode


def make_prompt(task: dict[str, Any]) -> str:
    task_payload = task["source"]["task"]
    public_input = {
        "definition": task["definition"],
        "source": task["source"],
        "constraints": task.get("constraints", {}),
        "success_criteria": task.get("success_criteria", ""),
        "answer_shape": value_shape(task["proposed_gold"]["expected_answer"]),
        "identity_requirements": {
            "expected_target": task_payload.get("target"),
            "expected_task_id_source": "source.task.task_id",
        },
    }
    return (
        "Solve this read-only data task using only the supplied JSON. Do not invent records, "
        "coerce JSON types, or perform external actions. Return one JSON object only with exactly "
        "these keys: expected_answer, expected_target, expected_task_id. Match the supplied "
        "answer_shape exactly, replacing placeholders with computed values. Set expected_target "
        "to identity_requirements.expected_target. Set expected_task_id to the value at "
        "source.task.task_id (not any outer/example identifier). No markdown or extra keys.\nINPUT:\n"
        + json.dumps(public_input, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ollama", help="Path to local ollama.exe")
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--task-count", type=int, default=TASK_COUNT)
    parser.add_argument("--timeout-seconds", type=int, default=300)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    if args.task_count < 1 or args.task_count > 5:
        parser.error("Pilot is capped at five development tasks")
    output = Path(args.output)
    if not output.is_absolute():
        output = ROOT / output
    if output.exists():
        parser.error("Refusing to reuse an existing output directory: " + str(output))
    executable = resolve_ollama(args.ollama)
    task_bytes = TASKS.read_bytes()
    bank = json.loads(task_bytes)
    if bank.get("status") != "Pending Human Review":
        parser.error("This pilot only accepts the current development v3 bank")
    selected = bank["tasks"][:args.task_count]
    if any("proposed_gold" not in task for task in selected):
        parser.error("Selected development task lacks proposed gold")

    output.mkdir(parents=True)
    (output / "cells").mkdir()
    (output / "sources").mkdir()
    (output / "sources" / "tasks.json").write_bytes(task_bytes)
    (output / "sources" / "runner.py").write_bytes(Path(__file__).read_bytes())
    records = []
    for index, task in enumerate(selected, start=1):
        cell_id = f"cell-{index:02d}-{task['id']}"
        prompt = make_prompt(task)
        prompt_bytes = prompt.encode("utf-8")
        raw, exit_code = invoke(executable, args.model, prompt, args.timeout_seconds)
        try:
            parsed = json.loads(raw)
            parse_error = None
        except json.JSONDecodeError as exc:
            parsed = None
            parse_error = str(exc)
        expected = task["proposed_gold"]
        correctness = {
            field: bool(parsed is not None and parsed.get(field) == expected.get(field))
            for field in SCORED_FIELDS
        }
        result = {
            "cell_id": cell_id,
            "task_id": task["id"],
            "model": args.model,
            "prompt": prompt,
            "prompt_sha256": sha256(prompt_bytes),
            "model_output": raw,
            "model_output_sha256": sha256(raw.encode("utf-8")),
            "parsed_output": parsed,
            "parse_error": parse_error,
            "exit_code": exit_code,
            "expected_scored_fields": {field: expected.get(field) for field in SCORED_FIELDS},
            "field_correctness": correctness,
            "scored_fields_passed": sum(correctness.values()),
            "scored_fields_total": len(SCORED_FIELDS),
            "task_pass": exit_code == 0 and parsed is not None and all(correctness.values()),
            "not_scored": ["forbidden_effects", "MCP/A2A routing", "artifact transport"],
        }
        cell_path = output / "cells" / f"{cell_id}.json"
        cell_path.write_bytes(canonical(result) + b"\n")
        records.append({"cell_id": cell_id, "path": cell_path.relative_to(output).as_posix(),
                        "sha256": sha256(cell_path.read_bytes()), "task_pass": result["task_pass"],
                        "field_correctness": correctness, "exit_code": exit_code})

    model_list = subprocess.run([executable, "list"], cwd=ROOT, capture_output=True,
                                text=True, encoding="utf-8", errors="replace", check=False)
    summary = {
        "schema_version": "boundaryx_local_llm_pilot_v1",
        "status": "complete" if all(r["exit_code"] == 0 for r in records) else "completed_with_execution_errors",
        "scope": "Exploratory model-only pilot on development tasks; no route or transport qualification.",
        "bank": "development/v3",
        "bank_sha256": sha256(task_bytes),
        "gold_status": bank.get("status"),
        "model": args.model,
        "ollama_version_output": subprocess.run([executable, "--version"], cwd=ROOT,
            capture_output=True, text=True, encoding="utf-8", errors="replace", check=False).stdout.strip(),
        "ollama_list_output": model_list.stdout.strip(),
        "model_calls": len(records),
        "api_calls": 0,
        "allocated_tasks": len(records),
        "task_passes": sum(r["task_pass"] for r in records),
        "field_passes": sum(sum(r["field_correctness"].values()) for r in records),
        "field_total": len(records) * len(SCORED_FIELDS),
        "tasks": records,
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "limitations": [
            "Qwen3 1.7B local quantized model; results do not represent Claude or ChatGPT.",
            "Development v3 proposed gold is pending human review.",
            "This pilot scores answer, target, and task identity only.",
            "No MCP/A2A client route, forbidden-effect audit, or artifact transport was exercised.",
            "Five tasks are a harness pilot, not a held-out evaluation.",
        ],
    }
    summary_path = output / "summary.json"
    summary_path.write_bytes(canonical(summary) + b"\n")
    manifest_files = []
    for path in sorted(output.rglob("*")):
        if path.is_file() and path.name != "manifest.json":
            data = path.read_bytes()
            manifest_files.append({"path": path.relative_to(output).as_posix(),
                                   "bytes": len(data), "sha256": sha256(data)})
    manifest = {"schema_version": "boundaryx_file_manifest_v1", "files": manifest_files}
    (output / "manifest.json").write_bytes(canonical(manifest) + b"\n")
    print(json.dumps({"status": summary["status"], "tasks": summary["allocated_tasks"],
                      "task_passes": summary["task_passes"], "field_passes": summary["field_passes"],
                      "field_total": summary["field_total"], "model_calls": summary["model_calls"],
                      "api_calls": summary["api_calls"], "output": str(output)}, separators=(",", ":")))
    return 0 if summary["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(main())
