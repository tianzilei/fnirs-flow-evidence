# Runtime registry for fnirs-flow v1.3.3

This directory contains the library used by the [tested software](https://github.com/tianzilei/fnirs-flow/tree/e1afb32821297166791c5efde98b3cef6d0b09df/fnirs_flow/registry/methodatom_lib). The [environment record](../versions.json) identifies the commit. The [earlier literature library](../../../S3_methodatom_traceability/README.md) has its own search, extraction and quality checks. See the [side-by-side inventory](../../../S6_evidence_report/evidence_snapshot_report.md#collection-sizes) for the two sets of counts.

## Files and identifiers

| Table | Rows | Key |
|---|---:|---|
| [Source records](sources.csv) | 1,635 | `source_id` |
| [Canonical methods](method_atoms.csv) | 141 | `atom_id` |
| [Parameter candidates](parameter_candidates.csv) | 475 | `candidate_id` |
| [Workflow slots](flow_slot_contracts.csv) | 63 | `slot_id` |
| [Adapter definitions](adapter_definitions.csv) | 1 | `adapter_id` |
| [Risk-rule candidates](risk_rule_candidates.csv) | 7 | `rule_id` |
| [Reporting requirements](reporting_requirements.csv) | 8 | `requirement_id` |
| [Library templates](templates.csv) | 5 | `template_id` |
| [Evidence links](atom_evidence_links.csv) | 3,251 | `link_id` |

The five library templates and the [255 entries in the software catalog](../tables/S11_templates.csv) count different objects. All 475 parameter candidates have `promote_to_default=no`.

## Trace a method

Filter the links to `target_object_type=method_atom`, match `target_object_id` to `atom_id` and then join `source_id` to the sources table. All 141 methods have at least one matching link and a matching workflow slot. For example, the spatial-registration method `ATOM_nirs_spm_spatial_registration_projection` links to the NIRS-SPM user guide and PMID 23891905 via `EVLINK_9007` and `EVLINK_9008`. Here the guide has a source row. The [earlier snapshot](../../../S3_methodatom_traceability/README.md#worked-example) treats it as an external reference.

The source count includes software records, a manual and a preprint. Four rows have no DOI, PMID or PMCID. Inspect `source_path_or_url` to identify them. Multiple links may refer to one source.

## Count links by target or use

| Classification | By `target_object_type` | By `evidence_use` |
|---|---:|---:|
| Method | 1,200 | 1,195 |
| Risk rule | 148 | 153 |
| Reporting requirement | 24 | 24 |
| Template | 15 | 15 |
| Background | 1,864 | 1,864 |
| **Total** | **3,251** | **3,251** |

Five links target methods and serve as risk evidence. They are `EVLINK_0008`, `EVLINK_0021`, `EVLINK_0037`, `EVLINK_0060` and `EVLINK_2054`. Group by target type to reproduce the object counts. A background row can contain a target identifier, so filtering on a nonempty identifier alone changes the interpretation.

## Evidence ranking

The [evidence scorer](evidence_count.py) checks source validity, locators, claims, targets and direction. It assigns weights of 1.0 to full text, 0.5 to abstracts and 0.1 to metadata or unrecognized content labels. It multiplies these by 1.0 for verbatim support and 0.5 for inferred evidence. Unreported and inapplicable fields receive zero weight.

For each candidate, the scorer keeps the highest-weight row per cluster and direction. It prefers dataset identity, then study identity, with a record-based fallback. The score is `log1p(supporting weight) − log1p(opposing weight)` when eligible evidence exists. The default threshold is two clusters. The [calibration record](../source_data/holdout/calibration.json) documents a one-cluster threshold for that experiment. The [local workflow trials](../REPRODUCE.md#local-trial-scores) use separate stage points.

## Public copy and license

The [software counts and hashes](../tables/S2_evidence.csv) refer to the tagged files. The [comparison inventory](inventory.csv) gives both software and public hashes. Eight of the nine CSVs match byte for byte. In the links table, the public copy clarifies seven generic descriptions in `quote_or_summary` for `EVLINK_2017` through `EVLINK_2023`. Each is a background record with no target ID or method quotation. Other fields, identifiers and counts are unchanged.

The [MIT license](LICENSE) accompanies the software copy. See the [resource notices](../../../THIRD_PARTY_NOTICES.md) for bibliographic sources and software dependencies.
