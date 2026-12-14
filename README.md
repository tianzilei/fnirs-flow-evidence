# fnirs-flow-evidence

This archive supports *fnirs-flow: A graph-compiled, interoperable, and provenance-tracked workflow platform for multi-paradigm functional near-infrared spectroscopy*. The analyses used [fnirs-flow v1.3.3](https://github.com/tianzilei/fnirs-flow/releases/tag/v1.3.3) at [commit e1afb32](https://github.com/tianzilei/fnirs-flow/tree/e1afb32821297166791c5efde98b3cef6d0b09df).

## Find an analysis

| Question | Start here |
|---|---|
| Which files support a result? | [Index by section, figure and table](execution_evidence/v1.3.3/README.md) · [Reproduction guide](execution_evidence/v1.3.3/REPRODUCE.md) |
| How do the tapping estimates compare? | [Browser, command-line and independent fits](execution_evidence/v1.3.3/source_data/tapping_channels.csv) · [Group results](execution_evidence/v1.3.3/source_data/tapping_group.csv) |
| What changed between the two whole-head analyses? | [Paired run records](execution_evidence/v1.3.3/source_data/ds007738/paired_runs.csv) · [Task totals](execution_evidence/v1.3.3/tables/S8_S9_batch.csv) |
| How were the local recovery trials scored? | [Original client receipts](execution_evidence/v1.3.3/source_data/recovery/) · [Server requests](execution_evidence/v1.3.3/source_data/recovery_http.csv) · [Stage scores](execution_evidence/v1.3.3/tables/S5_trial_scores.csv) · [Scoring rules](execution_evidence/v1.3.3/REPRODUCE.md#local-trial-scores) |
| Which configurations entered the online evaluations? | [Workflow configurations](execution_evidence/v1.3.3/online/configurations.csv) · [Paired reviews](execution_evidence/v1.3.3/online/S7D_panel_reviews.csv) · [Recorded responses and exports](execution_evidence/v1.3.3/online/records.zip) |
| Where are the figures and plotting inputs? | [12 figures, inputs and source code](execution_evidence/v1.3.3/figures.zip) · [Rendering instructions](execution_evidence/v1.3.3/REPRODUCE.md#rebuild-the-plots) |

The local client completed four trials after response loss and four with receipt lookup. All four controls without lookup stopped before execution. Scoring the original records gives group means of 100, 100 and 10 points out of 100. The online workflow evaluation separately covered 73 configurations and 86 attempts.

## Choose the right collection

The literature evidence library is snapshot v2.0.0, dated 16 July 2026. The top-level S1–S6 directories document its development. For the methods, parameters and links available to the tested software, use the [v1.3.3 runtime registry](execution_evidence/v1.3.3/registry/README.md). Numbered exhibits are indexed inside the execution snapshot.

| Collection | Source records | Methods | Parameter candidates | Workflow slots | Evidence links |
|---|---:|---:|---:|---:|---:|
| [Literature snapshot v2.0.0](S5_validation_and_qa/library_summary.csv) | 1,637 | 114 | 562 | 22 | 2,108 |
| [Software registry v1.3.3](execution_evidence/v1.3.3/registry/inventory.csv) | 1,635 | 141 | 475 | 63 | 3,251 |

All 114 earlier method identifiers also occur in the software registry. Counts of evidence links include background records and multiple rows per source. The [255 software templates](execution_evidence/v1.3.3/tables/S11_templates.csv) form a separate catalog.

### Literature provenance

Follow the [search and screening summary](S1_search_and_screening/search_and_screening_summary.md), [extraction dictionary](S2_extraction_schema/literature_extraction_tables.md) and [object schema](S2_extraction_schema/literature_flow_evidence_schema.md) to the [method and source tables](S3_methodatom_traceability/README.md) and [risk and reporting rules](S4_risk_and_reporting_rules/README.md). The [QA report](S5_validation_and_qa/qa_report.md) explains structural checks. The [archive report](S6_evidence_report/evidence_snapshot_report.md) covers the scope and limitations of both collections.

## Data and code availability

| Resource | Original data or software | Evidence in this archive |
|---|---|---|
| Finger tapping | [BIDS-NIRS Finger Tapping on Zenodo](https://doi.org/10.5281/zenodo.5529797) | [Five input pairs](execution_evidence/v1.3.3/source_data/tapping_inputs.csv), derived estimates and [portable workflow](execution_evidence/v1.3.3/source_data/tapping_v1.3.3.fnirsflow.zip) |
| Whole-head fNIRS | [OpenNeuro ds007738 v1.0.0](https://doi.org/10.18112/openneuro.ds007738.v1.0.0) | [Inventory of 223 entries](execution_evidence/v1.3.3/source_data/ds007738_inventory.csv), [exported channels and reports](execution_evidence/v1.3.3/source_data/ds007738/) |
| Analysis and verification | [fnirs-flow source](https://github.com/tianzilei/fnirs-flow/tree/e1afb32821297166791c5efde98b3cef6d0b09df) | [Environment](execution_evidence/v1.3.3/versions.json), [analysis drivers and offline checks](execution_evidence/v1.3.3/scripts/) |

Obtain the original recordings from the dataset repositories for analyses that require them. The [selection notes](OUTPUTS_SELECTION.md) describe the included records, filtering and limits on independent verification.

## Verification

Run these commands from the repository root with Python 3.10 or later. The checks use the standard library and require neither credentials nor network access.

```sh
python3 -B validation/validate_evidence.py
python3 -B validation/validate_execution_evidence.py
python3 -B validation/validate_release_metadata.py
```

The checks cover the literature tables, [execution checksums](execution_evidence/v1.3.3/SHA256SUMS), trial scores, numerical comparisons, figure inputs, links and release metadata. See the [release checklist](RELEASE_CHECKLIST.md) and [change history](CHANGELOG.md).

## Citation and licensing

Use [CITATION.cff](CITATION.cff) for the evidence archive and identify the collection and files used. Cite the original datasets and software separately. The [CC BY 4.0 license](LICENSE) covers original archive materials. See [third-party notices](THIRD_PARTY_NOTICES.md) for the software copy, bibliographic material and evaluation records.
