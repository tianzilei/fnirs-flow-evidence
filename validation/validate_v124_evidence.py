#!/usr/bin/env python3
"""Validate the fnirs-flow v1.2.4 runtime snapshot and bounded evidence."""

from __future__ import annotations

import csv
import json
import math
import re
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / "runtime_snapshot/v1.2.4"
SOURCE = ROOT / "execution_evidence/v1.2.4/source_data"
SOFTWARE_COMMIT = "aae97c79bcdea3d6668c71e674f1b216898b8459"
ARCHIVE = ROOT / "release_assets/fnirs-flow-v1.2.4-evidence-source-data-20260823.zip"
PRIVATE_PATH = re.compile(r"(?:[A-Za-z]:[\\/](?:Users|Documents)|/(?:Users|home)/)")

RUNTIME_TABLES = {
    "sources.csv": (1640, "source_id"),
    "method_atoms.csv": (114, "atom_id"),
    "parameter_candidates.csv": (417, "candidate_id"),
    "adapter_definitions.csv": (1, "adapter_id"),
    "flow_slot_contracts.csv": (55, "slot_id"),
    "risk_rule_candidates.csv": (7, "rule_id"),
    "reporting_requirements.csv": (8, "requirement_id"),
    "templates.csv": (5, "template_id"),
    "atom_evidence_links.csv": (3244, "link_id"),
}


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    errors: list[str] = []
    if not ARCHIVE.is_file():
        errors.append(f"missing v1.2.4 evidence archive: {ARCHIVE.name}")
    else:
        with zipfile.ZipFile(ARCHIVE) as bundle:
            bad_member = bundle.testzip()
            if bad_member:
                errors.append(f"v1.2.4 evidence archive has unreadable member {bad_member}")
            for info in bundle.infolist():
                if not info.is_dir() and PRIVATE_PATH.search(bundle.read(info).decode("utf-8-sig", errors="ignore")):
                    errors.append(f"private path detected in archive member {info.filename}")
            archive_names = set(bundle.namelist())
            archive_root = "fnirs-flow-v1.2.4-evidence-source-data-20260823/source_data/"
            for name in ("baseline_summary.json", "run_level_summary.csv"):
                if archive_root + name not in archive_names:
                    errors.append(f"v1.2.4 evidence archive is missing source_data/{name}")
    for name, (expected, key) in RUNTIME_TABLES.items():
        table = rows(RUNTIME / name)
        identifiers = [row.get(key, "") for row in table]
        if len(table) != expected:
            errors.append(f"{name}: expected {expected} rows, found {len(table)}")
        if any(not value for value in identifiers) or len(identifiers) != len(set(identifiers)):
            errors.append(f"{name}: invalid or duplicate {key}")

    links = rows(RUNTIME / "atom_evidence_links.csv")
    source_ids = {row["source_id"] for row in rows(RUNTIME / "sources.csv")}
    missing_sources = {row["source_id"] for row in links if row["source_id"] not in source_ids}
    if missing_sources:
        errors.append(f"runtime links reference {len(missing_sources)} unknown sources")

    manifest = json.loads((RUNTIME / "library_manifest.json").read_text(encoding="utf-8"))
    if manifest.get("schema_name") != "methodatom_literature_library":
        errors.append("runtime library manifest schema name is inconsistent")

    equivalence = json.loads((SOURCE / "equivalence_summary.json").read_text(encoding="utf-8"))
    if equivalence.get("n_runs") != 55 or equivalence.get("tasks") != {
        "covert": 22,
        "overt": 22,
        "visualorient": 11,
    }:
        errors.append("equivalence run/task accounting is inconsistent")
    if equivalence.get("rtol") != 1e-10 or equivalence.get("atol") != 1e-12:
        errors.append("equivalence tolerances are inconsistent")
    for step, result in equivalence.get("by_step", {}).items():
        if result.get("n_runs") != 55 or result.get("allclose_runs") != 55:
            errors.append(f"equivalence step {step} did not pass 55/55 runs")

    eq_rows = rows(SOURCE / "equivalence_results.csv")
    if len(eq_rows) != 495 or not all(row.get("allclose") == "True" for row in eq_rows):
        errors.append("equivalence_results.csv must contain 495 passing comparisons")

    baseline = json.loads((SOURCE / "baseline_summary.json").read_text(encoding="utf-8"))
    expected_statuses = {
        "completed": 55,
        "preprocessed_no_glm": 11,
        "qc_failed": 156,
        "data_invalid": 1,
    }
    if baseline.get("total_runs") != 223 or baseline.get("status_counts") != expected_statuses:
        errors.append("baseline summary terminal-state accounting is inconsistent")
    run_summary = rows(SOURCE / "run_level_summary.csv")
    status_counts: dict[str, int] = {}
    for row in run_summary:
        status = row.get("status", "")
        status_counts[status] = status_counts.get(status, 0) + 1
    if len(run_summary) != 223 or status_counts != expected_statuses:
        errors.append("run-level terminal-state table must contain the expected 223 outcomes")
    if len({row.get("run_id", "") for row in run_summary}) != 223:
        errors.append("run-level terminal-state table contains missing or duplicate run IDs")

    scaling = rows(SOURCE / "scaling_benchmark_raw.csv")
    if len(scaling) != 80 or not all(row.get("status") == "completed" for row in scaling):
        errors.append("scaling benchmark must contain 80 completed cells")
    scaling_summary = rows(SOURCE / "scaling_benchmark_summary.csv")
    if len(scaling_summary) != 16:
        errors.append("scaling summary must contain 16 workload-worker cells")
    target = next(
        (row for row in scaling_summary if row["workload_size"] == "55" and row["workers"] == "8"),
        None,
    )
    if target is None or not math.isclose(float(target["median_seconds"]), 44.953853, abs_tol=1e-6):
        errors.append("55-run/8-worker scaling summary is inconsistent")

    defect = json.loads((SOURCE / "defect_truth_summary.json").read_text(encoding="utf-8"))
    expected_defect = {"n_cases": 26, "defect_cases": 18, "valid_controls": 8, "tp": 18, "fn": 0, "tn": 8, "fp": 0}
    if any(defect.get(key) != value for key, value in expected_defect.items()):
        errors.append("defect/control summary is inconsistent")
    if len(rows(SOURCE / "defect_case_results.csv")) != 26:
        errors.append("defect case table must contain 26 cases")

    for root in (RUNTIME, SOURCE):
        for path in root.rglob("*"):
            if path.is_file() and path.suffix.lower() in {".csv", ".json", ".md"}:
                if PRIVATE_PATH.search(path.read_text(encoding="utf-8-sig")):
                    errors.append(f"private path detected in {path.relative_to(ROOT)}")

    if errors:
        print("v1.2.4 evidence validation: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("v1.2.4 evidence validation: PASS")
    print(f"- Software commit: {SOFTWARE_COMMIT}")
    print("- Runtime library: 114 MethodAtoms, 3,244 evidence links")
    print("- Terminal-state accounting: 223/223 runs")
    print("- Numerical equivalence: 55 runs, 495/495 comparisons within tolerance")
    print("- Scaling: 80/80 cells completed")
    print("- Defect/control library: 18/18 defects and 8/8 controls classified correctly")
    print("- Private absolute paths: none detected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
