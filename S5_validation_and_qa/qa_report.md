# Literature library quality checks

The [manifest](library_manifest.json) identifies `fnirs_methodatom_library` v2.0.0, dated 16 July 2026. The original library generation passed with **zero errors and one warning**. The warning calls for expert review before promoting parameter candidates to defaults. All 562 [parameter candidates](../S3_methodatom_traceability/parameter_candidates.csv) retain `promote_to_default=no`.

## Structural readiness

The [recorded summary](library_summary.csv) reports the following statuses. No object was marked blocked.

| Object | Rows | Ready | Needs attention |
|---|---:|---:|---:|
| Sources | 1,637 | 1,637 | 0 |
| MethodAtoms | 114 | 114 | 0 |
| Parameter candidates | 562 | 562 | 0 |
| Adapters | 9 | 9 | 0 |
| Workflow contracts | 22 | 22 | 0 |
| Risk-rule candidates | 17 | 17 | 0 |
| Reporting requirements | 13 | 13 | 0 |
| Templates | 8 | 2 | 6 |
| Evidence links | 2,108 | 2,108 | 0 |

The two ready [templates](../S3_methodatom_traceability/templates.csv) are `TMPL_reporting_export` and `TMPL_spm_style_group_model`. Structural readiness and the review flag answer different questions. For example, 15 of the 17 structurally ready [risk rules](../S4_risk_and_reporting_rules/README.md) still carry a review flag.

## Source and method coverage

The 2,108 [link records](../S3_methodatom_traceability/atom_evidence_links.csv) resolve to the [source index](../S3_methodatom_traceability/sources.csv) except for the external NIRS-SPM v4 user guide. The library summary counts 114 methods with provenance. Two link rows identify the same method directly. The other 113 methods carry provenance in their own `evidence_refs` fields. The [worked example](../S3_methodatom_traceability/README.md#worked-example) shows the distinction.

The [software registry](../execution_evidence/v1.3.3/registry/README.md) has 141 methods, 475 parameter candidates and 3,251 links. It contains all 114 earlier method identifiers. Use its own tables for the software evaluation. The library QA status does not establish scientific performance or suitability for a particular dataset.

## Verify the public snapshot

Run the following from the repository root with Python 3.10 or later.

```sh
python3 -B validation/validate_evidence.py
```

The [validator](../validation/validate_evidence.py) checks row counts, key uniqueness where defined, JSON parsing, source references and common private path patterns. The [repository checks](../README.md#verification) also cover execution evidence and release metadata. Local recovery scores are documented in the [execution guide](../execution_evidence/v1.3.3/REPRODUCE.md#local-trial-scores).
