#!/usr/bin/env python3
"""Validate the public fnirs-flow evidence snapshot without external packages."""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

CSV_SPECS = {
    "S1_search_and_screening/neuroimage_toolbox_software_PMID.csv": (15, None),
    "S1_search_and_screening/query_index.csv": (9, "module_id"),
    "S1_search_and_screening/search_summary.csv": (9, "module_id"),
    "S3_methodatom_traceability/sources.csv": (1637, "source_id"),
    "S3_methodatom_traceability/method_atoms.csv": (114, "atom_id"),
    "S3_methodatom_traceability/parameter_candidates.csv": (562, "candidate_id"),
    "S3_methodatom_traceability/adapter_definitions.csv": (9, "adapter_id"),
    "S3_methodatom_traceability/flow_slot_contracts.csv": (22, "slot_id"),
    "S3_methodatom_traceability/templates.csv": (8, "template_id"),
    "S3_methodatom_traceability/atom_evidence_links.csv": (2108, "link_id"),
    "S4_risk_and_reporting_rules/risk_rule_candidates.csv": (17, "rule_id"),
    "S4_risk_and_reporting_rules/reporting_requirements.csv": (13, "requirement_id"),
    "S5_validation_and_qa/library_summary.csv": (9, "object_type"),
    "execution_evidence/v1.2.3/source_data/qc_run_summary.csv": (5, "run_id"),
    "execution_evidence/v1.2.3/source_data/execution_metrics.csv": (21, "metric"),
    "execution_evidence/v1.2.3/source_data/run_summary.csv": (5, "run_id"),
    "execution_evidence/v1.2.3/source_data/artifact_summary.csv": (5, "run_id"),
    "execution_evidence/v1.2.3/source_data/glm_results.csv": (5, "run_id"),
    "execution_evidence/v1.2.3/source_data/pipeline_summary.csv": (1, "batch_id"),
}

ALLOWED_EXTERNAL_SOURCE_IDS = {
    "SRC_NIRS_SPM_USER_GUIDE_V4",
}

JSON_FILES = (
    "S1_search_and_screening/search_queries.json",
    "S1_search_and_screening/screening_summary.json",
    "S1_search_and_screening/organized_download_audit.json",
    "S1_search_and_screening/extraction_table_counts.json",
    "S2_extraction_schema/literature_flow_evidence.schema.json",
    "S5_validation_and_qa/library_manifest.json",
)

PRIVATE_PATH_PATTERNS = (
    re.compile(r"/Volumes/"),
    re.compile(r"/Users/"),
    re.compile(r"[A-Za-z]:[\\/](?:Users|Documents|Projects|2026)"),
)

FORBIDDEN_RELEASE_MARKERS = (
    "[PLACEHOLDER",
    "PLACEHOLDER:",
    "Placeholder evidence row.",
)


def read_csv(relative_path: str) -> list[dict[str, str]]:
    path = ROOT / relative_path
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    errors: list[str] = []

    for relative_path, (expected_rows, id_field) in CSV_SPECS.items():
        rows = read_csv(relative_path)
        if len(rows) != expected_rows:
            errors.append(f"{relative_path}: expected {expected_rows} rows, found {len(rows)}")
        if id_field:
            identifiers = [row.get(id_field, "") for row in rows]
            if any(not identifier for identifier in identifiers):
                errors.append(f"{relative_path}: empty {id_field}")
            if len(identifiers) != len(set(identifiers)):
                errors.append(f"{relative_path}: duplicate {id_field}")

    for relative_path in JSON_FILES:
        try:
            json.loads((ROOT / relative_path).read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{relative_path}: invalid JSON ({exc})")

    sources = read_csv("S3_methodatom_traceability/sources.csv")
    source_ids = {row["source_id"] for row in sources}
    links = read_csv("S3_methodatom_traceability/atom_evidence_links.csv")
    missing_sources = sorted({row["source_id"] for row in links} - source_ids - ALLOWED_EXTERNAL_SOURCE_IDS)
    if missing_sources:
        errors.append(f"atom_evidence_links.csv: {len(missing_sources)} unknown source_id values")

    for path in ROOT.rglob("*"):
        if (
            not path.is_file()
            or path.resolve() == Path(__file__).resolve()
            or path.name.startswith("._")
            or path.suffix.lower() not in {".md", ".csv", ".json", ".py"}
        ):
            continue
        text = path.read_text(encoding="utf-8-sig")
        for marker in FORBIDDEN_RELEASE_MARKERS:
            if marker in text:
                errors.append(f"{path.relative_to(ROOT)}: unresolved release marker {marker!r}")
        for pattern in PRIVATE_PATH_PATTERNS:
            if pattern.search(text):
                errors.append(f"{path.relative_to(ROOT)}: possible private absolute path")
                break

    if errors:
        print("Evidence validation: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Evidence validation: PASS")
    print(f"- CSV tables checked: {len(CSV_SPECS)}")
    print(f"- JSON files checked: {len(JSON_FILES)}")
    print(f"- Runtime sources: {len(sources)}")
    print(f"- AtomEvidenceLinks: {len(links)}")
    print("- Source-link foreign keys: valid")
    if ALLOWED_EXTERNAL_SOURCE_IDS:
        print(f"- Allowed external method references: {len(ALLOWED_EXTERNAL_SOURCE_IDS)}")
    print("- Private absolute paths: none detected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
