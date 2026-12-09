# fnirs-flow-evidence

Versioned evidence and traceability archive for fNIRS workflow methods and
fnirs-flow execution records.

- Evidence repository: <https://github.com/tianzilei/fnirs-flow-evidence>
- Software repository: <https://github.com/tianzilei/fnirs-flow>
- Repository release: `v2.3.0`, 2026-12-09
- Included literature evidence-library snapshot: `v2.0.0`, 2026-07-16
- Included runtime MethodAtom snapshot: `v1.2.4`, from fnirs-flow commit `aae97c7`
- Included execution evidence: fnirs-flow `v1.2.4` and `v1.3.1`

## Scope

This repository documents how structured literature records were converted into the runtime MethodAtom library used by fnirs-flow. It contains source identifiers, MethodAtoms, parameter candidates, workflow-slot contracts, candidate risk rules, reporting requirements, templates, evidence links, schemas, and QA summaries.

This snapshot supports **software traceability**, not a systematic review or meta-analysis of method effectiveness. ParameterCandidates are evidence-linked configuration options and must not be interpreted as expert-approved or universally appropriate defaults.

## Start here

For the current guided and batch examples, use the [v1.3.1 evidence index](execution_evidence/v1.3.1/). It links the derived outputs, figures, scripts and evaluation records for the v1.3.1 workflow.

1. Read the archive report in [`S6_evidence_report/evidence_snapshot_report.md`](S6_evidence_report/evidence_snapshot_report.md).
2. Inspect object counts and validation status in [`S5_validation_and_qa/qa_report.md`](S5_validation_and_qa/qa_report.md).
3. Inspect MethodAtoms and their source links in [`S3_methodatom_traceability/`](S3_methodatom_traceability/).
4. Run `python validation/validate_evidence.py` from the repository root.
5. Run `python validation/validate_execution_evidence.py` to cross-check the historical v1.2.3 source data.
6. Run `python validation/validate_v124_evidence.py` to check the v1.2.4 runtime snapshot and execution results.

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
| `execution_evidence/v1.2.4/source_data/` | Public v1.2.4 equivalence, scaling, and defect-validation source data |
| `execution_evidence/v1.3.1/` | v1.3.1 execution, figure and model-evaluation data downloads |
| `runtime_snapshot/v1.2.4/` | Runtime MethodAtom and governance assets bundled by fnirs-flow v1.2.4 |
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

The v1.2.4 source data additionally record all 55 completed ds007738 Task-GLM
runs, 495 tolerance-defined operation comparisons, the post-fix scaling
benchmark, and the curated defect/control summary. The v1.2.3 and v1.2.0
archives remain historical layers and are not mixed with the v1.2.4 tables.

## Evaluation claim-to-artifact map

The v1.2.4 execution evidence combines four independently interpreted blocks.
All source tables are public in `execution_evidence/v1.2.4/source_data/`:

| Evidence block | Public source tables | Supported claim | Boundary |
|---|---|---|---|
| Terminal states | `baseline_summary.json`, `run_level_summary.csv` | Terminal states are accounted for all 223 SNIRF runs | Run-level accounting in one dataset and environment |
| Scaling | `scaling_benchmark_summary.csv`, `scaling_benchmark_raw.csv` | 80 completed workload/worker/repetition cells; 55-run median decreased from 258.434 s to 44.954 s with 1 vs 8 workers | Workload timing with uncontrolled operating-system cache; no universal speed claim |
| Operation comparison | `equivalence_summary.json`, `equivalence_results.csv`, `selected_runs.csv` | Nine selected operations met tolerance in all 55 completed runs (495 run-operation comparisons) | Covers the completed Task-GLM stratum only; the 168 other runs did not enter equivalence testing |
| Defect/control library | `defect_truth_summary.json`, `defect_case_results.csv` | All 18 injected defects and eight valid controls were classified correctly | Curated regression library, not a population estimate |

The operation-comparison block replaces the earlier nine-run stratified audit
with all 55 runs that completed the Task-GLM path. This removes sampling within
the completed stratum while preserving the stated operation-level,
tolerance-defined, single-environment boundary.

## Traceability example

To inspect the support for a MethodAtom:

1. Find its `atom_id` and `evidence_refs` in `S3_methodatom_traceability/method_atoms.csv`.
2. Match the atom or evidence reference in `S3_methodatom_traceability/atom_evidence_links.csv`.
3. Resolve the link's `source_id` in `S3_methodatom_traceability/sources.csv`.
4. Use the DOI, PMID, PMCID, or `source_path_or_url` field to inspect the public bibliographic record.

The v2.0.0 literature snapshot records method-atom evidence links directly where available and also retains fallback provenance through the `evidence_refs` field. The v1.2.4 runtime snapshot is a separate software-facing export and does not replace the literature snapshot.

## Public-release boundaries

The repository deliberately excludes downloaded PDFs, OCR full text, publisher-copied article text, raw research data, local caches, temporary execution directories, and local filesystem paths. Short evidence summaries are included to support traceability without redistributing source articles.

The runtime source index is included, but the complete 10-table extraction corpus used during development is not part of this snapshot. The search log and screening flow are also not complete enough to support PRISMA-style systematic-review claims. These boundaries are described in S1 and S6.

## Citation and archiving

Cite [evidence release v2.3.0](https://github.com/tianzilei/fnirs-flow-evidence/releases/tag/v2.3.0) for the v1.3.1 output and evaluation records. Earlier results retain their original software and archive versions. `CITATION.cff` and `.zenodo.json` provide machine-readable citation and archival metadata.

## Licensing

Except where otherwise noted, original evidence tables, schemas, documentation, summaries, and validation materials are licensed under [Creative Commons Attribution 4.0 International](LICENSE). The license applies only to rights held by the repository contributors. It does not relicense source articles, third-party software, downloaded full text, trademarks, or third-party database content.

Recommended attribution:

> Tian, Z. (2026). fnirs-flow-evidence: Evidence and traceability archive for fNIRS workflow methods (Version 2.3.0). https://github.com/tianzilei/fnirs-flow-evidence. Licensed under CC BY 4.0.
