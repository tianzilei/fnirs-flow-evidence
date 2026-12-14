# Tracing methods to sources

These files belong to the [v2.0.0 literature snapshot](../S5_validation_and_qa/library_manifest.json). Use the separate [runtime registry](../execution_evidence/v1.3.3/registry/README.md) to inspect the methods available in fnirs-flow v1.3.3. Join rows within one collection at a time.

| Table | Rows | Key | What to inspect |
|---|---:|---|---|
| [Sources](sources.csv) | 1,637 | `source_id` | PMID, PMCID, DOI and public locator |
| [Methods](method_atoms.csv) | 114 | `atom_id` | Operation, input and output schemas, applicability and evidence references |
| [Parameter candidates](parameter_candidates.csv) | 562 | `candidate_id` | Operation, parameter, value, unit and evidence references |
| [Adapters](adapter_definitions.csv) | 9 | `adapter_id` | Source and target ports, transformations and information loss |
| [Workflow contracts](flow_slot_contracts.csv) | 22 | `slot_id` | Allowed operations, required fields and risk rule IDs |
| [Templates](templates.csv) | 8 | `template_id` | Sequences of operations and slots, required checks and readiness |
| [Evidence links](atom_evidence_links.csv) | 2,108 | `link_id` | Source, target type, target identifier when available, and evidence use |

## Worked example

1. Find `ATOM_nirs_spm_spatial_registration_projection` in the methods table.
2. In the links table select `target_object_type=method_atom` and match `target_object_id` to that method. The two records are `EVLINK_9007` and `EVLINK_9008`.
3. Follow `EVLINK_9008` to `SRC_23891905` in the sources table and then to [PMID 23891905](https://pubmed.ncbi.nlm.nih.gov/23891905/).
4. The other row refers to `SRC_NIRS_SPM_USER_GUIDE_V4`. This external manual is listed in the [manifest](../S5_validation_and_qa/library_manifest.json) as the sole permitted exception to the source lookup. The runtime registry includes a source row for the same identifier.

## Coverage and limits

Of the 2,108 links, 1,680 are background records, 371 have a method target type and 57 have a risk-rule target type. Only the two rows above specify a target ID. The remaining 113 methods have entries in `evidence_refs`, which can describe a synthesis or another form of provenance. A generic synthesis label alone cannot establish that a particular article supports the method.

The 22 contracts cover a subset of the slot names used during development. Match `target_flow_slot` to `slot_id` where available. A missing match provides no executable contract. In the tested registry all 141 methods have a matching slot and a direct method link.

See the [risk and reporting tables](../S4_risk_and_reporting_rules/README.md), [QA results](../S5_validation_and_qa/qa_report.md) and [search boundary](../S1_search_and_screening/search_and_screening_summary.md).
