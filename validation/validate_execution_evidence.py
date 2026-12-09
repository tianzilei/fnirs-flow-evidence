#!/usr/bin/env python3
"""Check the v1.3.1 execution evidence against the public archive index."""

import csv
from io import BytesIO
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile

from validate_evidence import PRIVATE_PATH_PATTERNS

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "execution_evidence" / "v1.3.1"
INITIAL = "ds007738_batch_source_data.zip"
ADJUSTED = "ds007738_qc_rerun_source_data.zip"
FIGURES = "fnirs-flow-v1.3.1-figure-source-data.zip"
TAPPING = "fnirs-flow-v1.3.1-finger-tapping.zip"
EVALUATIONS = "fnirs-flow-v1.3.1-model-evaluations.zip"
GROUP = "fnirs-flow_s62_group_fresh_holdout_20261209.zip"

FORBIDDEN_SUFFIXES = {".doc", ".docx", ".docm", ".snirf", ".nirs", ".xlsx", ".html"}
TEXT_SUFFIXES = {".csv", ".cjs", ".json", ".jsonl", ".md", ".py", ".txt", ".xml", ".yaml", ".yml"}
CREDENTIAL = re.compile(
    rb"(?:nvapi-[a-z0-9._-]{22,}|sk-sp-[a-z0-9._-]{22,}|github_pat_[a-z0-9_]{25,}|"
    rb"ark-(?:[0-9a-f]{8}-)(?:[0-9a-f]{4}-){3}[0-9a-f]{12}|"
    rb"gh[pousr]_[a-z0-9_]{25,}|-----BEGIN (?:OPENSSH|RSA|EC|DSA) PRIVATE KEY-----)",
    re.IGNORECASE,
)

def checked_entries(archive: ZipFile, label: str) -> None:
    corrupt = archive.testzip()
    if corrupt is not None:
        raise ValueError(f"{label}: unreadable archive entry {corrupt}")
    for entry in archive.infolist():
        member = PurePosixPath(entry.filename)
        if member.is_absolute() or ".." in member.parts or member.suffix.lower() in FORBIDDEN_SUFFIXES:
            raise ValueError(f"{label}: excluded archive entry {member}")
        location = f"{label}/{member}"
        if member.suffix.lower() == ".zip":
            with ZipFile(BytesIO(archive.read(entry))) as nested:
                checked_entries(nested, location)
        elif member.suffix.lower() in TEXT_SUFFIXES:
            data = archive.read(entry)
            text = data.decode("utf-8", errors="replace")
            if CREDENTIAL.search(data) or any(pattern.search(text) for pattern in PRIVATE_PATH_PATTERNS):
                raise ValueError(f"{location}: possible local path or credential")

def rows(archive: ZipFile, member: str) -> list[dict[str, str]]:
    return list(csv.DictReader(archive.read(member).decode("utf-8-sig").splitlines()))

def validate() -> None:
    expected_archives = {INITIAL, ADJUSTED, FIGURES, TAPPING, EVALUATIONS}
    readme = (EVIDENCE / "README.md").read_text()
    assert {file.name for file in EVIDENCE.glob("*.zip")} == expected_archives
    assert {m.name for m in EVIDENCE.parent.iterdir() if m.is_dir()} == {"v1.3.1"}
    for name in expected_archives:
        assert f"]({name})" in readme, name
        with ZipFile(EVIDENCE / name) as archive:
            checked_entries(archive, name)

    with ZipFile(EVIDENCE / INITIAL) as initial, ZipFile(EVIDENCE / ADJUSTED) as adjusted:
        first_pass = rows(initial, "run_outcomes.csv")
        rerun = rows(adjusted, "paired_run_records.csv")
        assert len(first_pass) == len(rerun) == 223
        assert {r["run_id"] for r in first_pass} == {r["run_id"] for r in rerun}
        assert sum(n.startswith("channel_contrasts/") and n.endswith(".csv") for n in initial.namelist()) == 55
        assert sum(n.startswith("adjusted_channel_contrasts/") and n.endswith(".csv") for n in adjusted.namelist()) == 183
    with ZipFile(EVIDENCE / TAPPING) as analysis, ZipFile(EVIDENCE / FIGURES) as figures:
        comparison = rows(analysis, "paired_contrasts.csv")
        assert len(comparison) == 280 and all(float(row["cli_minus_gui"]) == 0 for row in comparison)
        assert comparison == rows(figures, "source_data/figure_3_paired_contrasts.csv")
        assert analysis.read("figure/Figure_3_paired.png") == figures.read("Figure_3.png")
    with ZipFile(EVIDENCE / EVALUATIONS) as model_archive:
        with ZipFile(BytesIO(model_archive.read(GROUP))) as group:
            assert group.read("reference_comparison.csv") == (EVIDENCE / "group_reference_comparison.csv").read_bytes()

if __name__ == "__main__":
    validate()
    print("Execution evidence validation: PASS")
    print("- Five public archives checked, including nested evaluation archives")
    print("- Initial and adjusted run exports, Figure 3D, and the reference comparison agree")
