# fnirs-flow v1.2.4 runtime MethodAtom snapshot QA

## Validation result

- Status: PASS
- Errors: 0
- Warnings: 0
- Validator: `validation/validate_v124_evidence.py` and the
  `literature-to-methodatom-library` structural validator

## Object counts

- Sources: 1,640
- MethodAtoms: 114
- ParameterCandidates: 417
- AdapterDefinitions: 1
- FlowSlotContracts: 55
- RiskRuleCandidates: 7
- ReportingRequirements: 8
- FlowTemplates: 5
- AtomEvidenceLinks: 3,244

## Evidence coverage and promotion policy

All link-level source identifiers resolve to the runtime source table. No
literature parameter is promoted merely because it was reported or common.
Only values explicitly marked `project_default` by project policy are
executable defaults; the remaining values stay ParameterCandidates.

## Human review queue

- Bibliographic metadata remain incomplete for some metadata-only sources.
- Five templates remain `needs_attention` pending scenario-owner review.
- Unverified backend bindings remain excluded from the executable registry.

This QA status covers structural integrity and traceability. It is not an
expert endorsement of every parameter or a claim of exhaustive literature
coverage.
