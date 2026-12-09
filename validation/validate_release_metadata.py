#!/usr/bin/env python3
"""Validate release metadata, version layers, and manuscript decoupling."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RELEASE_VERSION = "2.3.0"
LIBRARY_VERSION = "2.0.0"
RUNTIME_VERSION = "1.2.4"
SOFTWARE_VERSION = "1.2.4"
SOFTWARE_COMMIT = "aae97c7"
RELEASE_DATE = "2026-12-09"
TITLE = "fnirs-flow-evidence: Evidence and traceability archive for fNIRS workflow methods"
CREATOR = "Zilei Tian"
ZENODO_CREATOR = "Tian, Zilei"
ORCID = "0000-0002-6897-8473"
AFFILIATION = (
    "Chengdu University of Traditional Chinese Medicine, No. 1166 Liutai Avenue, "
    "Wenjiang District, Chengdu 611137, Sichuan, China"
)
REQUIRED_FILES = (
    "CITATION.cff",
    ".zenodo.json",
    "CHANGELOG.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "RELEASE_CHECKLIST.md",
    ".github/workflows/validate.yml",
    "S6_evidence_report/evidence_snapshot_report.md",
    "execution_evidence/v1.2.3/source_data/qc_run_summary.csv",
    "execution_evidence/v1.2.3/source_data/execution_metrics.csv",
    "execution_evidence/v1.2.4/source_data/equivalence_summary.json",
    "execution_evidence/v1.2.4/source_data/baseline_summary.json",
    "execution_evidence/v1.2.4/source_data/run_level_summary.csv",
    "runtime_snapshot/v1.2.4/library_manifest.json",
    "execution_evidence/v1.3.1/README.md",
    "execution_evidence/v1.3.1/group_reference_comparison.csv",
    "release_assets/fnirs-flow-task-glm-execution-snapshot-v1.2.3-20260821.zip",
    "release_assets/ds007738-covert-glm-v1.2.3-20260821.fnirsflow.zip",
)
FORBIDDEN_PATHS = (
    "S6_main_supplement_document/manuscript_supplementary_latest.md",
    "manuscript_source_data",
)
FORBIDDEN_COUPLING = re.compile(
    r"\bmanuscript(?:-facing)?\b|\bsupplementary\s+(?:material|table)\b|"
    r"\bfigure\s*4\b|\btable\s*s4\b",
    re.IGNORECASE,
)
TEXT_SUFFIXES = {".cff", ".csv", ".json", ".md", ".py", ".txt", ".yml", ".yaml"}


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8-sig")


def main() -> int:
    errors: list[str] = []

    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required release file: {relative}")

    for relative in FORBIDDEN_PATHS:
        if (ROOT / relative).exists():
            errors.append(f"legacy coupled path remains: {relative}")

    citation = read("CITATION.cff")
    citation_checks = (
        (f'title: "{TITLE}"', "CITATION title"),
        (f'version: "{RELEASE_VERSION}"', "CITATION release version"),
        (f'date-released: "{RELEASE_DATE}"', "CITATION release date"),
        ("given-names: Zilei", "CITATION given name"),
        ("family-names: Tian", "CITATION family name"),
        (ORCID, "CITATION ORCID"),
        (AFFILIATION, "CITATION affiliation"),
        ("license: CC-BY-4.0", "CITATION license"),
    )
    for expected, label in citation_checks:
        if expected not in citation:
            errors.append(f"{label} missing or inconsistent")

    try:
        zenodo = json.loads(read(".zenodo.json"))
    except json.JSONDecodeError as exc:
        errors.append(f".zenodo.json: invalid JSON ({exc})")
        zenodo = {}
    creators = zenodo.get("creators", [])
    expected_creator = {"name": ZENODO_CREATOR, "orcid": ORCID, "affiliation": AFFILIATION}
    if zenodo.get("version") != RELEASE_VERSION:
        errors.append(f".zenodo.json: release version is not {RELEASE_VERSION}")
    if zenodo.get("title") != TITLE:
        errors.append(".zenodo.json: title does not match CITATION.cff")
    if zenodo.get("publication_date") != RELEASE_DATE:
        errors.append(f".zenodo.json: publication date is not {RELEASE_DATE}")
    if zenodo.get("license") != "cc-by-4.0":
        errors.append(".zenodo.json: license is not cc-by-4.0")
    if zenodo.get("upload_type") != "dataset":
        errors.append(".zenodo.json: upload_type is not dataset")
    if creators != [expected_creator]:
        errors.append(".zenodo.json: creator identity does not match the approved single creator")
    related = {
        (item.get("identifier"), item.get("relation"), item.get("resource_type"))
        for item in zenodo.get("related_identifiers", [])
    }
    expected_related = {
        ("https://github.com/tianzilei/fnirs-flow", "isSupplementTo", "software"),
        ("10.5281/zenodo.5529797", "references", "dataset"),
        ("10.18112/openneuro.ds007738.v1.0.0", "references", "dataset"),
    }
    if related != expected_related:
        errors.append(".zenodo.json: related identifiers are incomplete or inconsistent")

    manifest = json.loads(read("S5_validation_and_qa/library_manifest.json"))
    if manifest.get("version") != LIBRARY_VERSION:
        errors.append("library manifest: included evidence-library version is not 2.0.0")

    readme = read("README.md")
    for expected, label in (
        (f"Repository release: `v{RELEASE_VERSION}`", "repository release"),
        ("Included literature evidence-library snapshot: `v2.0.0`", "library snapshot"),
        ("Included runtime MethodAtom snapshot: `v1.2.4`", "runtime snapshot"),
        ("Included execution evidence: fnirs-flow `v1.2.4` and `v1.3.1`", "software execution releases"),
    ):
        if expected not in readme:
            errors.append(f"README: missing {label}")

    license_text = read("LICENSE")
    for marker in (
        "Creative Commons Attribution 4.0 International Public License",
        "Section 1 -- Definitions.",
        "Section 8 -- Interpretation.",
    ):
        if marker not in license_text:
            errors.append(f"LICENSE: standard CC-BY-4.0 marker missing: {marker}")

    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        relative = path.relative_to(ROOT).as_posix()
        if relative in {
            "CHANGELOG.md",
            "S3_methodatom_traceability/sources.csv",
            "S3_methodatom_traceability/atom_evidence_links.csv",
            "validation/validate_release_metadata.py",
        }:
            continue
        text = path.read_text(encoding="utf-8-sig")
        match = FORBIDDEN_COUPLING.search(text)
        if match:
            errors.append(f"{relative}: coupled term remains: {match.group(0)!r}")

    if errors:
        print("Release metadata validation: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Release metadata validation: PASS")
    print(f"- Repository release: v{RELEASE_VERSION}")
    print(f"- Included literature evidence-library snapshot: v{LIBRARY_VERSION}")
    print(f"- Runtime/software release: v{RUNTIME_VERSION} (commit {SOFTWARE_COMMIT})")
    print(f"- Creator: {CREATOR} ({ORCID})")
    print("- Manuscript-specific paths and figure/table coupling: none detected")
    print("- Required release metadata and archive assets: present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
