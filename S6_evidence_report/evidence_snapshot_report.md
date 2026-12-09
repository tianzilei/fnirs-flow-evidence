# fnirs-flow-evidence archive report

**Repository release:** fnirs-flow-evidence v2.2.2, 2026-08-23
**Included literature evidence-library snapshot:** v2.0.0, 2026-07-16
**Included runtime MethodAtom snapshot:** fnirs-flow v1.2.4, commit `aae97c7`
**Evidence repository:** <https://github.com/tianzilei/fnirs-flow-evidence>
**Software repository:** <https://github.com/tianzilei/fnirs-flow>
**Software release used for the new execution evidence:** v1.2.4
**Historical five-run execution snapshot:** v1.2.3
**Historical execution snapshot:** v1.2.0
**License:** Creative Commons Attribution 4.0 International (CC BY 4.0)

## Archive overview

This report documents the scope, interpretation, validation, and release boundaries of the public evidence archive. The archive connects structured source identifiers to MethodAtoms, ParameterCandidates, FlowSlotContracts, RiskRuleCandidates, ReportingRequirements, templates, and runtime integration metadata. It also contains versioned execution and reproducibility records. It does not redistribute downloaded articles, publisher full text, OCR-derived full text, or raw research data.

The evidence package supports a bounded claim: fnirs-flow's runtime method objects and candidate rules were derived from structured literature records and retain inspectable provenance identifiers. It does not establish that the literature search was exhaustive, that a parameter is optimal, or that every candidate object has completed expert validation.

## S1. Evidence scope and source handling

### S1.1 Intended use

The evidence base supports four software functions:

1. defining reusable MethodAtoms;
2. recording provenance-linked ParameterCandidates;
3. identifying candidate methodological and reporting risks; and
4. defining information that should appear in methods reports and reproducibility packages.

Literature frequency was not treated as evidence for a universal default. Parameter values remain candidates until their applicability and evidence have been reviewed for a specific analysis context.

### S1.2 Public source index

The public runtime source index contains 1,637 rows. Public DOI, PubMed, or PMC locators replace local extraction paths.

| Content level | Rows |
|---|---:|
| Full text used during development | 1,630 |
| Metadata only | 7 |
| **Total** | **1,637** |

The source index is a runtime provenance table rather than a publication-quality bibliography. Some records retain incomplete title or year metadata but can be resolved through PMID, PMCID, or DOI identifiers.

### S1.3 Search and screening boundary

The development evidence base was PubMed-centered. A record-level audit of the 10 core development CSV tables counted 16,997 rows. An earlier status report stated 17,882 rows, but the per-table counts in that report sum to 16,997; the public count audit therefore treats 17,882 as an arithmetic/reporting error. The runtime synchronization snapshot contains 1,637 source rows and is reported separately from the complete row count of the development extraction tables.

The repository contains the exact 2026-07-06 PubMed module queries, search URLs, module counts, and a 151-record screening-decision summary. It does not contain a complete full-text exclusion table or finalized PRISMA flow and therefore cannot support claims of exhaustive literature coverage or a completed systematic review. `S1_search_and_screening/neuroimage_toolbox_software_PMID.csv` is a 15-record comparator corpus used to examine NeuroImage software-paper conventions, not a systematic review of neuroimaging software.

### S1.4 Excluded source material

The public snapshot excludes downloaded PDFs, OCR-derived full text, publisher-copied HTML, local parser caches, local filesystem paths, and temporary execution outputs. DOI, PMID, PMCID, short summaries, and structured evidence links provide the public traceability layer.

## S2. Extraction schema and evidence interpretation

### S2.1 Development extraction tables

The development schema defines 10 core tables:

| Table | Purpose |
|---|---|
| `sources` | Source identity, locator, content level, and retrieval metadata |
| `studies` | Study metadata, relevance, scenario, and project use |
| `samples` | Sample composition and inclusion/exclusion reporting |
| `acquisition` | Device, wavelength, sampling, geometry, and data-format details |
| `preprocessing_methods` | QC, motion, filtering, MBLL, physiology, and pipeline order |
| `analysis_methods` | Statistical or ML model, validation, and leakage fields |
| `results_claims` | Method-relevant findings, limitations, and cautions |
| `risk_register` | Methodological risks, severity, and mitigation |
| `evidence_quotes` | Short evidence excerpts or summaries linked to fields |
| `agent_tasks` | Extraction, review, and QA task state |

The field dictionary and JSON schema are provided in `S2_extraction_schema/`. The complete row-level versions of all 10 development tables are not included in this public snapshot.

### S2.2 Evidence levels

| Evidence level | Meaning | Permitted use |
|---|---|---|
| `verbatim` | A short source excerpt directly supports a field | Traceability with source verification |
| `inferred` | A cautious interpretation of reported methods | Candidate configuration or rule; requires review |
| `not_reported` | The source was checked but the field was absent | Reporting-gap or readiness prompt |
| `not_applicable` | The field does not apply to the source or scenario | Excluded from completeness assessment |

Evidence levels distinguish direct reporting from interpretation. An inferred field must not be presented as a verbatim source claim.

### S2.3 Code-reconstruction fields

The schema includes fields for machine-readable workflow reconstruction, including signal domains, step order, parameter boundaries, software functions, design matrices, contrasts, cross-validation schemes, and readiness status. These fields indicate whether a record can support a MethodAtom, ParameterCandidate, RiskRuleCandidate, or only background context; they do not guarantee executable reconstruction from every source.

## S3. Runtime MethodAtom traceability

### S3.1 Object counts

| Object type | Public file | Rows | Ready | Needs attention | Blocked |
|---|---|---:|---:|---:|---:|
| Sources | `S3_methodatom_traceability/sources.csv` | 1,637 | 1,637 | 0 | 0 |
| MethodAtoms | `S3_methodatom_traceability/method_atoms.csv` | 114 | 114 | 0 | 0 |
| ParameterCandidates | `S3_methodatom_traceability/parameter_candidates.csv` | 562 | 562 | 0 | 0 |
| AdapterDefinitions | `S3_methodatom_traceability/adapter_definitions.csv` | 9 | 9 | 0 | 0 |
| FlowSlotContracts | `S3_methodatom_traceability/flow_slot_contracts.csv` | 22 | 22 | 0 | 0 |
| FlowTemplates | `S3_methodatom_traceability/templates.csv` | 8 | 2 | 6 | 0 |
| AtomEvidenceLinks | `S3_methodatom_traceability/atom_evidence_links.csv` | 2,108 | 2,108 | 0 | 0 |
| RiskRuleCandidates | `S4_risk_and_reporting_rules/risk_rule_candidates.csv` | 17 | 17 | 0 | 0 |
| ReportingRequirements | `S4_risk_and_reporting_rules/reporting_requirements.csv` | 13 | 13 | 0 | 0 |

### S3.2 MethodAtom domains

The 114 MethodAtoms comprise 62 analysis, 20 preprocessing, 19 deep-learning, 3 quality-control, 3 machine-learning, 2 data-import, 2 simulation, 1 physiology, 1 reporting, and 1 export object.

### S3.3 Evidence linkage

The evidence snapshot contains 2,108 AtomEvidenceLinks. Each row includes an evidence reference, target type and identifier, evidence use, confidence, source identifier, and short quote or summary. Link-level `source_id` values resolve to the public runtime source index, except for one explicitly allowed external NIRS-SPM user-guide reference used by the spatial-registration MethodAtom. The current software checkout's bundled `atom_evidence_links.csv` contains 3,108 data rows; the evidence snapshot and current code checkout therefore represent related but non-identical snapshots and should not be treated as byte-identical exports.

Direct-link coverage is not uniform. MethodAtoms without a direct target row retain provenance through the `evidence_refs` field in `method_atoms.csv`. This fallback is a traceability mechanism, not equivalent to a manually adjudicated one-to-one evidence link.

### S3.4 ParameterCandidate boundary

ParameterCandidates record reported or inferred values and configuration options. They remain provenance records rather than automatic defaults. The library QA warning—manual expert review is required before treating parameter candidates as defaults—is an interpretive safeguard, not a structural failure.

## S4. Candidate risks and reporting requirements

RiskRuleCandidates encode conditions that can trigger workflow warnings, including unspecified QC thresholds, missing motion documentation, unclear physiology handling, absent multiple-comparison control, and ML leakage risks. ReportingRequirements identify information needed to interpret or reproduce a workflow, such as dataset provenance, acquisition metadata, QC rules, preprocessing parameters, GLM specifications, validation units, and software versions.

These objects are candidate governance rules. A warning identifies an under-specified or potentially risky condition; it does not establish that every workflow satisfying the rule is scientifically valid.

## S5. Validation and QA

The versioned manifest and QA report are provided in `S5_validation_and_qa/`. The library-level validation reported:

| Result | Value |
|---|---:|
| Errors | 0 |
| Warnings | 1 |
| Evidence-snapshot MethodAtoms | 114 |
| Evidence-snapshot links | 2,108 |

The warning concerns expert review before ParameterCandidate promotion. Structural QA checks object counts, identifier uniqueness, readiness fields, evidence-link availability, and runtime synchronization. It does not validate the scientific optimality of parameter values or replace source-level expert review.

The repository-level command below checks CSV row counts and unique identifiers, parses JSON files, verifies evidence-link source foreign keys, and scans public files for common private absolute-path patterns:

```bash
python validation/validate_evidence.py
```

The command below additionally cross-checks the canonical v1.2.3 CSV
tables against the archived execution outputs:

```bash
python validation/validate_execution_evidence.py
```

The v1.2.4 runtime snapshot, 55-run equivalence results, scaling tables, and
defect/control summary are checked separately:

```bash
python validation/validate_v124_evidence.py
```

## S6. Execution evidence and relationship to the software repository

The historical five-run execution evidence is the v1.2.3
task-GLM snapshot. All five runs completed, with 11 completed analytical or
output steps per run. Each run contained 56 channels sampled at 7.8125 Hz. Mean
SCI ranged from 0.661168 to 0.922754, and the SCI threshold of 0.8 identified
4–30 bad channels per run. The first-level GLM used three conditions
(`Tapping/Left`, `Tapping/Right`, and `Control`) and one contrast
(`bilateral_tapping_vs_control`); degrees of freedom ranged from 18,822 to
23,175. ROI mapping was not configured, so no ROI summary was produced.

The artifact manifest contains 105 records: 55 file-backed records with
persistent URIs and 50 in-memory records without persistent URIs. Each run has
21 records (11 file-backed and 10 in-memory). The source-data tables preserve
all three counts so that manifest records are not misreported as generated
files.

The software implementation is maintained separately at <https://github.com/tianzilei/fnirs-flow>. This release preserves both the public v2.0.0 literature traceability snapshot and a versioned, release-sanitized export derived from the runtime MethodAtom library bundled by fnirs-flow v1.2.4. Seven background-only rows replace an inherited placeholder wording with an explicit statement that no method quote was captured; identifiers, targets, and object counts are unchanged. The evidence export and software CSVs are therefore semantically aligned but not byte-identical. These layers have different curation and readiness purposes and should not be conflated.

The v1.2.4 source data record terminal-state accounting for all 223 ds007738 runs, all 55 completed Task-GLM runs, and 495 operation comparisons, with all comparisons inside `rtol=1e-10` and `atol=1e-12`. They also record 80 completed scaling cells and the curated 26-case defect/control library. The v1.2.0 and v1.2.3 archives remain historical material. Repository release v2.2.2, literature snapshot v2.0.0, runtime/software release v1.2.4, and exact asset names identify the layers independently.

### S6.1 Evaluation evidence map

The evaluation combines four complementary evidence blocks while retaining a
separate interpretation for each. All four are present in the v1.2.4 public
source-data directory:

| Evidence block | Evidence source | Result | Interpretation boundary |
|---|---|---|---|
| Terminal states | `execution_evidence/v1.2.4/source_data/baseline_summary.json` and `run_level_summary.csv` | 223 runs received terminal-state accounting: 55 completed, 156 SCI-gate failures, 11 without usable task events, and 1 invalid SNIRF | Exhaustive run accounting for ds007738 in one environment |
| Scaling | `execution_evidence/v1.2.4/source_data/scaling_benchmark_summary.csv` and `scaling_benchmark_raw.csv` | All 80 prespecified cells completed; the 55-run median was 258.434 s with one worker and 44.954 s with eight workers | Workload-level repetitions; operating-system cache was not controlled |
| Operation comparison | `execution_evidence/v1.2.4/source_data/equivalence_summary.json`, `equivalence_results.csv`, and `selected_runs.csv` | All nine operations met tolerance in all 55 completed runs, for 495 run-operation comparisons | Operation-level agreement for completed Task-GLM runs only, not whole-pipeline or cross-software equivalence |
| Defect/control library | `execution_evidence/v1.2.4/source_data/defect_truth_summary.json` and `defect_case_results.csv` | 18 injected defects and 8 valid controls were classified correctly | Deliberately constructed regression cases, not sensitivity or specificity estimates for unseen defects |

The operation-comparison block expands the earlier nine-run stratified audit
to every completed Task-GLM run (22 covert, 22 overt, and 11 visualorient). The
expanded coverage eliminates within-stratum sampling but does not extend
equivalence claims to the 168 runs that did not yield a usable GLM, other
datasets, or other software pipelines.

## S7. Limitations

This evidence snapshot has five principal limitations. First, the evidence base is PubMed-centered and is not an exhaustive survey of fNIRS methodology. Second, the public snapshot omits the full 10-table development extraction corpus. Third, some runtime source records contain incomplete bibliographic metadata even though a PMID, PMCID, or DOI remains available. Fourth, direct MethodAtom evidence-link coverage is not uniform; some MethodAtoms use `evidence_refs` fallback provenance, and one NIRS-SPM method atom also cites an external software manual. Fifth, candidate parameters and rules require expert review before use as authoritative defaults or universal recommendations.

These limitations constrain the supported interpretation to software-object provenance and runtime traceability. The package is not a meta-analysis, a method-ranking study, or proof that any listed pipeline is optimal.

## S8. Public snapshot validation

Repository and software URLs, component versions, creator metadata, licensing,
and third-party boundaries are recorded in the release files. Automated checks
cover object counts, identifier uniqueness, evidence-link foreign keys,
execution source-data consistency, archive readability, private-path patterns,
version layers, and snapshot metadata. The
[public evidence checklist](../RELEASE_CHECKLIST.md) describes the checks for
repository updates, and the [archive index](../release_assets/README.md)
links to the execution downloads.
