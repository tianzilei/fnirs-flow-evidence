# MethodAtom library QA report

**Library:** `fnirs_methodatom_library`  
**Library version:** `2.1.0`  
**Public snapshot:** `fnirs-flow-evidence`, 2026-07-12  
**Repository:** <https://github.com/tianzilei/fnirs-flow-evidence>

## Library-generation result

```text
Status: PASS
Errors: 0
Warnings: 1
```

The warning records that manual expert review is required before ParameterCandidates can be treated as defaults.

## Object counts

| Object type | Rows | Ready | Needs attention | Blocked |
|---|---:|---:|---:|---:|
| Sources | 1,638 | 1,638 | 0 | 0 |
| MethodAtoms | 96 | 96 | 0 | 0 |
| ParameterCandidates | 562 | 562 | 0 | 0 |
| AdapterDefinitions | 6 | 6 | 0 | 0 |
| FlowSlotContracts | 45 | 45 | 0 | 0 |
| RiskRuleCandidates | 13 | 13 | 0 | 0 |
| ReportingRequirements | 16 | 16 | 0 | 0 |
| FlowTemplates | 5 | 4 | 1 | 0 |
| AtomEvidenceLinks | 3,106 | 3,106 | 0 | 0 |
| Runtime MethodAtom templates | 96 | 96 | 0 | 0 |

## Evidence linkage

- The public snapshot contains 3,106 AtomEvidenceLinks.
- Every link-level `source_id` resolves to a row in `sources.csv`.
- Direct `ATOM_*` target rows cover 33 synthesized MethodAtoms.
- Other MethodAtoms retain provenance through the `evidence_refs` field in `method_atoms.csv`.

Direct and fallback provenance are reported separately because they do not represent the same level of linkage specificity.

## Runtime integration

The software repository bundles the 96 synthesized MethodAtoms under `fnirs_flow/registry/methodatom_lib/`. The loader exposes them as evidence-derived templates while preserving existing handwritten template identifiers. Literature-derived template identifiers use an `atom_` prefix to prevent collisions.

## Public-snapshot validation

Run from the evidence repository root:

```bash
python validation/validate_evidence.py
```

The script checks expected row counts, identifier uniqueness, JSON parsing, evidence-link source foreign keys, and common private absolute-path patterns. It uses only the Python standard library and does not modify the evidence files.

## Interpretation limits

A `ready` status means that the generated object passed the library's structural readiness checks. It does not mean that the object or its parameters are universally appropriate, independently replicated, or expert-approved for all fNIRS analyses. The snapshot supports runtime traceability and software-object provenance; it is not a systematic review or meta-analysis of method performance.
