from __future__ import annotations

import hashlib
import argparse
import os
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output"
PDF = OUTPUT / "pdf" / "BoundaryX_BTech_Project_Report.pdf"
ZIP_PATH = OUTPUT / "BoundaryX_BTech_Project_Submission.zip"
EXCLUDED_DIRS = {
    ".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache",
    ".mypy_cache", ".ruff_cache", ".tox", "tmp", "output", "results", "runs",
}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}
SELECTED_EVIDENCE = [
    Path("results/development/heldout-protocol-v3-ai-exploratory-004"),
    Path("results/development/external-reproduction-researcher-002"),
    Path("results/development/live-llm-qwen3-1.7b-a2a-pilot-003"),
    Path("results/development/historical-regrade-002"),
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the BoundaryX project submission ZIP.")
    parser.add_argument(
        "--template",
        required=True,
        type=Path,
        help="Path to the supplied B.Tech report format PDF",
    )
    template = parser.parse_args().template.expanduser().resolve()
    if not PDF.is_file():
        raise FileNotFoundError(PDF)
    if not template.is_file():
        raise FileNotFoundError(template)

    OUTPUT.mkdir(exist_ok=True)
    readme = f"""BoundaryX B.Tech project submission package

Contents
--------
deliverables/BoundaryX_BTech_Project_Report.pdf   Completed report draft
deliverables/Original_BTech_Report_Format.pdf    Supplied department format
source/                                           Project source, documentation,
                                                  reports, and saved evidence

The PDF follows the supplied Faculty of Technology format and includes the
University of Delhi emblem. It describes the local project state as of
2 December 2026. The report and source package do not claim that current v3
proposed gold has human approval or that the local Qwen pilot is a complete
LLM application evaluation.

Before formal submission, the candidates should review and sign the declaration,
obtain the project guide's signature, and confirm the project period, supervisor
designation, department, and academic session with the department. These fields
were not supplied as confirmed details, so the report labels/notes them for review.

To reproduce the project, consult source/README.md and source/docs for the
documented environment, dependency, and command instructions. Selected final
held-out, external reproduction, local pilot, and historical regrade evidence
is included under source/results/development. Earlier allocations and scratch
runs remain in the working project folder but are omitted from this curated
submission archive. The archive also omits .git internals, temporary render
files, Python caches, virtual environments, and installed node_modules;
dependency lockfiles and selected reproducibility receipts remain included.

Report SHA-256: {sha256(PDF)}
"""

    files: list[tuple[Path, str]] = []
    for current, dirs, names in os.walk(ROOT):
        current_path = Path(current)
        dirs[:] = sorted(
            name for name in dirs
            if name not in EXCLUDED_DIRS and not name.startswith(".codex")
        )
        for name in sorted(names):
            path = current_path / name
            rel = path.relative_to(ROOT)
            if path.suffix.lower() in EXCLUDED_SUFFIXES or path == ZIP_PATH:
                continue
            files.append((path, (Path("source") / rel).as_posix()))

    for rel_dir in SELECTED_EVIDENCE:
        evidence_dir = ROOT / rel_dir
        if not evidence_dir.is_dir():
            print(f"Warning: selected evidence folder missing: {rel_dir}")
            continue
        for current, dirs, names in os.walk(evidence_dir):
            dirs.sort()
            for name in sorted(names):
                path = Path(current) / name
                if path.suffix.lower() in EXCLUDED_SUFFIXES:
                    continue
                rel = path.relative_to(ROOT)
                files.append((path, (Path("source") / rel).as_posix()))

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=1) as archive:
        archive.writestr("deliverables/SUBMISSION_README.txt", readme)
        archive.write(PDF, "deliverables/BoundaryX_BTech_Project_Report.pdf")
        archive.write(template, "deliverables/Original_BTech_Report_Format.pdf")
        for path, archive_name in files:
            archive.write(path, archive_name)

    print(f"Created: {ZIP_PATH}")
    print(f"Source files: {len(files)}")
    print(f"ZIP bytes: {ZIP_PATH.stat().st_size}")
    print(f"ZIP SHA-256: {sha256(ZIP_PATH)}")


if __name__ == "__main__":
    main()
