# Evidence archive report

The [literature snapshot](../S5_validation_and_qa/library_manifest.json) documents how the method library was assembled on 16 July 2026. The [execution snapshot](../execution_evidence/v1.3.3/README.md) documents analyses performed with [fnirs-flow v1.3.3](https://github.com/tianzilei/fnirs-flow/tree/e1afb32821297166791c5efde98b3cef6d0b09df). Use the first collection for the development history and the second for the tested software, figures and numerical results.

## Collection sizes

The counts below come from the [literature summary](../S5_validation_and_qa/library_summary.csv) and the [software inventory](../execution_evidence/v1.3.3/registry/inventory.csv). Each count refers to rows in one table. The two collections share identifiers, so adding the columns would double-count records.

| Record type | Literature v2.0.0 | Runtime v1.3.3 |
|---|---:|---:|
| Sources | [1,637](../S3_methodatom_traceability/sources.csv) | [1,635](../execution_evidence/v1.3.3/registry/sources.csv) |
| Methods | [114](../S3_methodatom_traceability/method_atoms.csv) | [141](../execution_evidence/v1.3.3/registry/method_atoms.csv) |
| Parameter candidates | [562](../S3_methodatom_traceability/parameter_candidates.csv) | [475](../execution_evidence/v1.3.3/registry/parameter_candidates.csv) |
| Adapter definitions | [9](../S3_methodatom_traceability/adapter_definitions.csv) | [1](../execution_evidence/v1.3.3/registry/adapter_definitions.csv) |
| Workflow contracts | [22](../S3_methodatom_traceability/flow_slot_contracts.csv) | [63](../execution_evidence/v1.3.3/registry/flow_slot_contracts.csv) |
| Risk-rule candidates | [17](../S4_risk_and_reporting_rules/risk_rule_candidates.csv) | [7](../execution_evidence/v1.3.3/registry/risk_rule_candidates.csv) |
| Reporting requirements | [13](../S4_risk_and_reporting_rules/reporting_requirements.csv) | [8](../execution_evidence/v1.3.3/registry/reporting_requirements.csv) |
| Library templates | [8](../S3_methodatom_traceability/templates.csv) | [5](../execution_evidence/v1.3.3/registry/templates.csv) |
| Evidence links | [2,108](../S3_methodatom_traceability/atom_evidence_links.csv) | [3,251](../execution_evidence/v1.3.3/registry/atom_evidence_links.csv) |

The [software catalog](../execution_evidence/v1.3.3/tables/S11_templates.csv) counts 255 templates across seven functional categories. One method can support several catalog entries. The 24 [research-tagged entries](../execution_evidence/v1.3.3/tables/S11_research.csv) count toward the total.

## Search and source handling

The [nine PubMed queries](../S1_search_and_screening/search_queries.md) returned 11,694 records on 6 July 2026. The development summary reports 7,997 distinct PMIDs. A separate [screening snapshot](../S1_search_and_screening/screening_summary.json) records 151 decisions. The [15 software comparators](../S1_search_and_screening/neuroimage_toolbox_software_PMID.csv) informed the review of software reporting conventions.

The [literature source index](../S3_methodatom_traceability/sources.csv) records 1,630 full-text and seven metadata-only sources. Each row has at least one DOI, PMID or PMCID. Some titles and years are incomplete. The [download audit](../S1_search_and_screening/organized_download_audit.json) measures availability within a separate collection. The archive excludes downloaded articles, publisher HTML, OCR full text and parser caches.

The search was targeted and PubMed-centered. The [search documentation](../S1_search_and_screening/search_and_screening_summary.md) explains the distinct denominators. The archive has no complete full-text exclusion log or final PRISMA flow. It supports tracing software objects to their recorded evidence but cannot establish exhaustive coverage of fNIRS methods.

## Extraction and interpretation

The [extraction audit](../S1_search_and_screening/extraction_table_counts.json) counts 16,997 data rows across ten development tables, correcting an earlier total of 17,882. Those rows include study, sample, acquisition, preprocessing, analysis, claim, risk, quotation and task records as well as source records. The public files include the [field dictionary](../S2_extraction_schema/literature_extraction_tables.md) and [JSON schema](../S2_extraction_schema/literature_flow_evidence.schema.json). The complete development tables remain outside the archive.

| Evidence level | Interpretation |
|---|---|
| `verbatim` | The source passage directly supports a field. The locator allows a reviewer to check the context. |
| `inferred` | The field reflects an interpretation that requires review before use. |
| `not_reported` | The source was checked and the field was absent. |
| `not_applicable` | The field falls outside the source or scenario. |

Fields for signal domains, operation order, design matrices and validation schemes describe how much information the source provides. Additional settings or source verification may be needed to run an analysis.

## Method and rule provenance

The 114 earlier methods comprise 62 analysis, 20 preprocessing, 19 deep-learning, three quality-control, three machine-learning, two data-import and two simulation records, plus one each for physiology, reporting and export. All 114 identifiers occur in the software registry. Their associated fields and links can differ between collections.

- In the literature snapshot, two rows explicitly target the same spatial-registration method. The other 113 methods retain references in their own records. The [traceability example](../S3_methodatom_traceability/README.md#worked-example) identifies the permitted external NIRS-SPM manual reference.
- In the tested registry, all 141 methods have a direct method link. The [registry guide](../execution_evidence/v1.3.3/registry/README.md) explains the 1,864 background rows, the distinction between target type and use, and the changes to seven public descriptions.
- The [risk and reporting guide](../S4_risk_and_reporting_rules/README.md) shows how to follow a workflow slot to a rule and a reporting requirement. Neither collection promotes its parameter candidates to defaults.

The original [library QA](../S5_validation_and_qa/qa_report.md) recorded zero errors and one warning about expert review. Two of eight library templates passed the readiness check and six needed attention. Structural readiness alone cannot establish that a method is appropriate for a particular recording or research question.

## Execution and evaluation

| Analysis | Unit and result | Supporting evidence |
|---|---|---|
| Finger tapping | Five recordings, 56 channels each and 280 channel contrasts | [Channel comparisons](../execution_evidence/v1.3.3/source_data/tapping_channels.csv) · [Group estimates](../execution_evidence/v1.3.3/source_data/tapping_group.csv) |
| Whole-head recordings | 223 entries, 222 readable, 55 initial exports and 183 adjusted exports | [Run pairs](../execution_evidence/v1.3.3/source_data/ds007738/paired_runs.csv) · [Task counts](../execution_evidence/v1.3.3/tables/S8_S9_batch.csv) |
| Local recovery | Four trials per condition. Completion counts were 4, 4 and 0. Mean scores were 100, 100 and 10 out of 100 for response loss, receipt lookup and no lookup, respectively. | [Original receipts](../execution_evidence/v1.3.3/source_data/recovery/) · [Server requests](../execution_evidence/v1.3.3/source_data/recovery_http.csv) · [Stage scores](../execution_evidence/v1.3.3/tables/S5_trial_scores.csv) |
| Online workflow | 86 attempts across 73 configurations, 66 verified completions and 396 matching tables | [Attempts](../execution_evidence/v1.3.3/online/S6_attempts.csv) · [Verified exports](../execution_evidence/v1.3.3/online/S6_verified_exports.csv) |
| Paired record review | 70 configurations assessed on ten common cases | [Case definitions](../execution_evidence/v1.3.3/online/cases.json) · [Paired results](../execution_evidence/v1.3.3/online/S7D_panel_reviews.csv) |

The [local scoring procedure](../execution_evidence/v1.3.3/REPRODUCE.md#local-trial-scores) assigns points to events recorded in the original trials. In the no-lookup condition the client obtained no usable approval ID and stopped after binding. The eight completed trials recorded six matching tables each. The original local export packages are unavailable for a new comparison. The [online archive](../execution_evidence/v1.3.3/online/records.zip) includes the separate set of 66 verified online exports.

## Verification and reuse

The [execution index](../execution_evidence/v1.3.3/README.md) links each result to the available data and explains the limits of the branch reports. The [reproduction guide](../execution_evidence/v1.3.3/REPRODUCE.md) separates checks that run entirely offline from analyses that require original recordings or additional software.

See the [repository checks](../README.md#verification), [public evidence checklist](../RELEASE_CHECKLIST.md), [citation record](../CITATION.cff) and [third-party notices](../THIRD_PARTY_NOTICES.md). Original archive materials are covered by [CC BY 4.0](../LICENSE).
