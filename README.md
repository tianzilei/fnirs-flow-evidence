# fnirs-flow-evidence

Versioned evidence and traceability archive for fNIRS workflow methods and
fnirs-flow execution records.

- Evidence repository: <https://github.com/tianzilei/fnirs-flow-evidence>
- Software repository: <https://github.com/tianzilei/fnirs-flow>
- Repository release: `v2.1.0`, 2026-08-21
- Included evidence-library snapshot: `v2.0.0`, 2026-07-16
- Included execution evidence: fnirs-flow `v1.2.3`, 2026-08-21

## Scope

This repository documents how structured literature records were converted into the runtime MethodAtom library used by fnirs-flow. It contains source identifiers, MethodAtoms, parameter candidates, workflow-slot contracts, candidate risk rules, reporting requirements, templates, evidence links, schemas, and QA summaries.

This snapshot supports **software traceability**, not a systematic review or meta-analysis of method effectiveness. ParameterCandidates are evidence-linked configuration options and must not be interpreted as expert-approved or universally appropriate defaults.

## Start here

1. Read the archive report in [`S6_evidence_report/evidence_snapshot_report.md`](S6_evidence_report/evidence_snapshot_report.md).
2. Inspect object counts and validation status in [`S5_validation_and_qa/qa_report.md`](S5_validation_and_qa/qa_report.md).
3. Inspect MethodAtoms and their source links in [`S3_methodatom_traceability/`](S3_methodatom_traceability/).
4. Run `python validation/validate_evidence.py` from the repository root.
5. Run `python validation/validate_execution_evidence.py` to cross-check the v1.2.3 source data against the archived execution.

## Repository contents

| Directory | Contents |
|---|---|
| `S1_search_and_screening/` | Scope statement and NeuroImage software-paper comparator corpus |
| `S2_extraction_schema/` | Extraction table definitions and machine-readable schema |
| `S3_methodatom_traceability/` | Runtime source index, MethodAtoms, parameter candidates, contracts, templates, adapters, and evidence links |
| `S4_risk_and_reporting_rules/` | Candidate risk rules and reporting requirements |
| `S5_validation_and_qa/` | Versioned library metadata, object counts, and QA report |
| `S6_evidence_report/` | Scope, interpretation, validation, and release report |
| `release_assets/` | Versioned software-execution and portable fnirs-flow archives |
| `execution_evidence/v1.2.3/source_data/` | Versioned tables derived from the canonical v1.2.3 five-run execution |
| `validation/` | Read-only integrity and privacy checks for the public snapshot |

`OUTPUTS_SELECTION.md` records which development outputs were incorporated or excluded and why.

## Verified object counts

| Object | Rows |
|---|---:|
| Runtime sources | 1,637 |
| MethodAtoms | 114 |
| ParameterCandidates | 562 |
| AdapterDefinitions | 9 |
| FlowSlotContracts | 22 |
| RiskRuleCandidates | 17 |
| ReportingRequirements | 13 |
| FlowTemplates | 8 |
| AtomEvidenceLinks | 2,108 |

The QA report records one interpretive warning: parameter candidates require manual expert review before promotion to defaults.

## Canonical execution evidence

The canonical execution asset is
`release_assets/fnirs-flow-task-glm-execution-snapshot-v1.2.3-20260821.zip`.
All five public BIDS-NIRS finger-tapping runs completed. The corresponding
source-data tables are versioned in `execution_evidence/v1.2.3/source_data/`.

Artifact counts are reported with explicit units. The execution manifest has
105 records: 55 records have persistent `project://` URIs and 50 represent
in-memory results without a persistent URI. Each run therefore has 21 manifest
records (11 file-backed and 10 in-memory). These counts should not be described
as 105 generated files. The workflow completed 11 analytical or output steps
per run; ROI mapping was not configured, so no ROI summary was produced.

The earlier v1.2.0 archive is retained only as historical release material. It
is not part of the canonical v2.1.0 execution evidence.

## Traceability example

To inspect the support for a MethodAtom:

1. Find its `atom_id` and `evidence_refs` in `S3_methodatom_traceability/method_atoms.csv`.
2. Match the atom or evidence reference in `S3_methodatom_traceability/atom_evidence_links.csv`.
3. Resolve the link's `source_id` in `S3_methodatom_traceability/sources.csv`.
4. Use the DOI, PMID, PMCID, or `source_path_or_url` field to inspect the public bibliographic record.

The v2.0.0 snapshot records method-atom evidence links directly where available and also retains fallback provenance through the `evidence_refs` field. One NIRS-SPM spatial-registration atom uses an external software-manual reference in addition to the indexed spatial-registration review; this external manual is reported separately rather than counted as a PubMed source row.

## Public-release boundaries

The repository deliberately excludes downloaded PDFs, OCR full text, publisher-copied article text, raw research data, local caches, temporary execution directories, and local filesystem paths. Short evidence summaries are included to support traceability without redistributing source articles.

The runtime source index is included, but the complete 10-table extraction corpus used during development is not part of this snapshot. The search log and screening flow are also not complete enough to support PRISMA-style systematic-review claims. These boundaries are described in S1 and S6.

## Citation and archiving

Until an archived release DOI is available, cite repository release v2.1.0 and
the repository URL. When referring to execution results, also report fnirs-flow
v1.2.3 and the exact release-asset name. `CITATION.cff` and `.zenodo.json`
provide machine-readable citation and archival metadata. After Zenodo ingests
the GitHub Release, use the version-specific DOI shown on the Zenodo record.

## Licensing

Except where otherwise noted, original evidence tables, schemas, documentation, summaries, and validation materials are licensed under [Creative Commons Attribution 4.0 International](LICENSE). The license applies only to rights held by the repository contributors. It does not relicense source articles, third-party software, downloaded full text, trademarks, or third-party database content.

Recommended attribution:

> Tian, Z. (2026). fnirs-flow-evidence: Evidence and traceability archive for fNIRS workflow methods (Version 2.1.0). https://github.com/tianzilei/fnirs-flow-evidence. Licensed under CC BY 4.0.
