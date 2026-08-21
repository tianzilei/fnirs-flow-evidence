#!/usr/bin/env python3
"""Cross-check v1.2.3 source data against the canonical execution archive."""

from __future__ import annotations

import csv
import json
import math
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "release_assets/fnirs-flow-task-glm-execution-snapshot-v1.2.3-20260821.zip"
DS_ARCHIVE = ROOT / "release_assets/ds007738-covert-glm-v1.2.3-20260821.fnirsflow.zip"
SOURCE = ROOT / "execution_evidence/v1.2.3/source_data"
PREFIX = "fnirs-flow-task-glm-execution-snapshot-v1.2.3-20260821/"
PRIVATE_PATH = re.compile(r"(?:[A-Za-z]:[\\/](?:Users|Documents)|/(?:Users|home)/)")


def csv_rows(name: str) -> list[dict[str, str]]:
    with (SOURCE / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def archive_json(bundle: zipfile.ZipFile, relative: str):
    return json.loads(bundle.read(PREFIX + relative).decode("utf-8-sig"))


def as_int(value) -> int:
    return int(value)


def close(left, right) -> bool:
    return math.isclose(float(left), float(right), rel_tol=0.0, abs_tol=1e-12)


def compare(errors: list[str], label: str, actual, expected) -> None:
    if str(actual) != str(expected):
        errors.append(f"{label}: source data {actual!r}, archive {expected!r}")


def compare_float(errors: list[str], label: str, actual, expected) -> None:
    if not close(actual, expected):
        errors.append(f"{label}: source data {actual!r}, archive {expected!r}")


def check_archive_privacy(bundle: zipfile.ZipFile, errors: list[str], label: str) -> None:
    bad_member = bundle.testzip()
    if bad_member:
        errors.append(f"{label}: unreadable member {bad_member}")
    text_suffixes = {".csv", ".json", ".md", ".tsv", ".txt"}
    for info in bundle.infolist():
        if PRIVATE_PATH.search(info.filename):
            errors.append(f"{label}: private path in member name {info.filename}")
            continue
        if info.file_size > 2_000_000 or Path(info.filename).suffix.lower() not in text_suffixes:
            continue
        text = bundle.read(info).decode("utf-8-sig", errors="ignore")
        if PRIVATE_PATH.search(text):
            errors.append(f"{label}: private absolute path in {info.filename}")


def main() -> int:
    errors: list[str] = []
    if not ARCHIVE.is_file():
        errors.append(f"missing execution archive: {ARCHIVE.name}")
    if not DS_ARCHIVE.is_file():
        errors.append(f"missing ds007738 archive: {DS_ARCHIVE.name}")
    if errors:
        return report(errors)

    with zipfile.ZipFile(ARCHIVE) as bundle:
        check_archive_privacy(bundle, errors, "execution archive")
        summary = archive_json(bundle, "execution/logs/execution_summary.json")
        artifact_payload = archive_json(bundle, "execution/logs/artifact_manifest.json")
        artifacts = artifact_payload.get("artifacts", artifact_payload)
        if not isinstance(artifacts, list):
            errors.append("artifact manifest is not a record list")
            return report(errors)

        compare(errors, "total runs", 5, summary["total_runs"])
        compare(errors, "successful runs", 5, summary["successful_runs"])
        compare(errors, "failed runs", 0, summary["failed_runs"])
        compare(errors, "skipped runs", 0, summary["skipped_runs"])

        run_source = {row["run_id"]: row for row in csv_rows("run_summary.csv")}
        qc_source = {row["run_id"]: row for row in csv_rows("qc_run_summary.csv")}
        artifact_source = {row["run_id"]: row for row in csv_rows("artifact_summary.csv")}
        glm_source = {row["run_id"]: row for row in csv_rows("glm_results.csv")}
        result_source = {
            result["run_id"].replace("_task-tapping", ""): result
            for result in summary["run_results"]
        }

        for run_id in sorted(run_source):
            subject = run_id.removeprefix("sub-")
            stem = f"execution/sub-{subject}_task-tapping/sub-{subject}_task-tapping_desc-"
            imported = archive_json(bundle, stem + "import_summary.json")
            qc = archive_json(bundle, stem + "qc_summary.json")
            glm = archive_json(bundle, stem + "glm_summary.json")
            run_artifacts = [row for row in artifacts if row.get("subject") == subject]
            file_backed = [row for row in run_artifacts if row.get("uri")]
            in_memory = [row for row in run_artifacts if not row.get("uri")]
            producing_steps = {row.get("step_id") for row in run_artifacts if row.get("step_id")}
            completed_steps = len(result_source[run_id]["completed_steps"])

            row = run_source[run_id]
            for field in ("n_channels", "n_times"):
                compare(errors, f"{run_id} {field}", as_int(row[field]), imported[field])
            compare_float(errors, f"{run_id} sfreq", row["sfreq"], imported["sfreq"])
            for field in ("sci_mean", "sci_min", "sci_pass_rate", "sci_threshold"):
                compare_float(errors, f"{run_id} {field}", row[field], qc[field])
                compare_float(errors, f"{run_id} QC source {field}", qc_source[run_id][field], qc[field])
            compare(errors, f"{run_id} bad channels", as_int(row["n_bad_channels"]), qc["n_bad_channels"])
            compare(errors, f"{run_id} QC source bad channels", as_int(qc_source[run_id]["n_bad_channels"]), qc["n_bad_channels"])
            compare(errors, f"{run_id} completed steps", as_int(row["completed_steps"]), completed_steps)
            compare(errors, f"{run_id} manifest records", as_int(row["manifest_records"]), len(run_artifacts))
            compare(errors, f"{run_id} file-backed records", as_int(row["file_backed_records"]), len(file_backed))
            compare(errors, f"{run_id} in-memory records", as_int(row["in_memory_records"]), len(in_memory))

            artifact_row = artifact_source[run_id]
            compare(errors, f"{run_id} artifact table records", as_int(artifact_row["manifest_records"]), len(run_artifacts))
            compare(errors, f"{run_id} artifact table file-backed", as_int(artifact_row["file_backed_records"]), len(file_backed))
            compare(errors, f"{run_id} artifact table in-memory", as_int(artifact_row["in_memory_records"]), len(in_memory))
            compare(errors, f"{run_id} artifact-producing steps", as_int(artifact_row["artifact_producing_steps"]), len(producing_steps))

            glm_row = glm_source[run_id]
            for field in ("n_channels", "n_conditions", "n_regressors", "df"):
                compare(errors, f"{run_id} GLM {field}", as_int(glm_row[field]), glm[field])
            compare(errors, f"{run_id} GLM conditions", glm_row["conditions"], "|".join(glm["conditions"]))
            compare(errors, f"{run_id} GLM quality", glm_row["data_quality_status"], glm["data_quality_status"])
            compare(errors, f"{run_id} contrast", glm_row["contrast"], "bilateral_tapping_vs_control")

        counts = Counter("file_backed" if row.get("uri") else "in_memory" for row in artifacts)
        pipeline = csv_rows("pipeline_summary.csv")[0]
        compare(errors, "pipeline software release", pipeline["software_release"], "v1.2.3")
        compare(errors, "pipeline total runs", as_int(pipeline["total_runs"]), summary["total_runs"])
        compare(errors, "pipeline successful runs", as_int(pipeline["successful_runs"]), summary["successful_runs"])
        compare(errors, "pipeline failed runs", as_int(pipeline["failed_runs"]), summary["failed_runs"])
        compare(errors, "pipeline skipped runs", as_int(pipeline["skipped_runs"]), summary["skipped_runs"])
        compare(errors, "pipeline manifest records", as_int(pipeline["manifest_records"]), len(artifacts))
        compare(errors, "pipeline file-backed records", as_int(pipeline["file_backed_records"]), counts["file_backed"])
        compare(errors, "pipeline in-memory records", as_int(pipeline["in_memory_records"]), counts["in_memory"])
        compare(errors, "pipeline conditions", as_int(pipeline["n_conditions"]), 3)
        compare(errors, "pipeline contrasts", as_int(pipeline["n_contrasts"]), 1)
        compare(errors, "pipeline ROI summaries", as_int(pipeline["roi_summaries"]), 0)

        metrics = {row["metric"]: row["value"] for row in csv_rows("execution_metrics.csv")}
        expected_metrics = {
            "software_release": "v1.2.3",
            "total_runs": str(summary["total_runs"]),
            "successful_runs": str(summary["successful_runs"]),
            "failed_runs": str(summary["failed_runs"]),
            "skipped_runs": str(summary["skipped_runs"]),
            "completed_steps_per_run": "11",
            "manifest_records_total": str(len(artifacts)),
            "file_backed_records_total": str(counts["file_backed"]),
            "in_memory_records_total": str(counts["in_memory"]),
            "manifest_records_per_run": "21",
            "file_backed_records_per_run": "11",
            "in_memory_records_per_run": "10",
            "channels_per_run": "56",
            "sampling_frequency": "7.8125",
            "bad_channels_min": "4",
            "bad_channels_max": "30",
            "glm_df_min": "18822",
            "glm_df_max": "23175",
            "roi_summaries": "0",
        }
        for metric, expected in expected_metrics.items():
            compare(errors, f"execution metrics {metric}", metrics.get(metric), expected)
        compare_float(errors, "execution metrics sci_mean_min", metrics.get("sci_mean_min"), 0.661168017108282)
        compare_float(errors, "execution metrics sci_mean_max", metrics.get("sci_mean_max"), 0.9227539926565507)

    with zipfile.ZipFile(DS_ARCHIVE) as bundle:
        check_archive_privacy(bundle, errors, "ds007738 archive")

    return report(errors)


def report(errors: list[str]) -> int:
    if errors:
        print("Execution evidence validation: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Execution evidence validation: PASS")
    print("- Five v1.2.3 runs matched the versioned source-data tables")
    print("- Artifact records: 105 total, 55 file-backed, 50 in-memory")
    print("- Task design: 3 conditions, 1 contrast")
    print("- Execution and ds007738 archives: readable, no private paths detected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
