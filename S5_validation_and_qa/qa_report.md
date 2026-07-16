# MethodAtom library QA report

**Library:** `fnirs_methodatom_library`
**Library version:** `2.0.0`
**Public snapshot:** `fnirs-flow-evidence`, 2026-07-16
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
| Sources | 1,637 | 1,637 | 0 | 0 |
| MethodAtoms | 114 | 114 | 0 | 0 |
| ParameterCandidates | 562 | 562 | 0 | 0 |
| AdapterDefinitions | 9 | 9 | 0 | 0 |
| FlowSlotContracts | 22 | 22 | 0 | 0 |
| RiskRuleCandidates | 17 | 17 | 0 | 0 |
| ReportingRequirements | 13 | 13 | 0 | 0 |
| FlowTemplates | 8 | 2 | 6 | 0 |
| AtomEvidenceLinks | 2,108 | 2,108 | 0 | 0 |

## Evidence linkage

- The public snapshot contains 2,108 AtomEvidenceLinks.
- Link-level `source_id` values resolve to rows in `sources.csv`, except for one explicitly allowed external NIRS-SPM user-guide reference used by the spatial-registration MethodAtom.
- MethodAtoms with direct target rows and MethodAtoms with fallback `evidence_refs` provenance are reported separately because they do not represent the same linkage specificity.

## Runtime integration

The software repository bundles the 114 MethodAtoms under `fnirs_flow/registry/methodatom_lib/`. The loader exposes them as evidence-derived templates while preserving existing handwritten template identifiers. ParameterCandidates remain provenance-linked configuration candidates and are not promoted to authoritative defaults by this snapshot.

## Public-snapshot validation

Run from the evidence repository root:

```bash
python validation/validate_evidence.py
```

The script checks expected row counts, identifier uniqueness, JSON parsing, evidence-link source foreign keys, the explicitly allowed external manual reference, and common private absolute-path patterns. It uses only the Python standard library and does not modify the evidence files.

## Interpretation limits

A `ready` status means that the generated object passed the library's structural readiness checks. It does not mean that the object or its parameters are universally appropriate, independently replicated, or expert-approved for all fNIRS analyses. The snapshot supports runtime traceability and software-object provenance; it is not a systematic review or meta-analysis of method performance.
