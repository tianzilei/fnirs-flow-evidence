# fnirs-flow v1.2.4 runtime MethodAtom snapshot

This directory is the runtime library bundled by public fnirs-flow v1.2.4,
tag `v1.2.4`, commit `aae97c79bcdea3d6668c71e674f1b216898b8459`.

The public evidence export is release-sanitized rather than byte-identical to
the software CSVs. Seven background-only evidence summaries replace an
inherited placeholder phrase with an explicit statement that no method quote
was captured; identifiers, targets, and object counts are unchanged.

It is separate from the literature evidence-library snapshot under
`S3_methodatom_traceability/` and `S4_risk_and_reporting_rules/`. The runtime
snapshot reflects software-facing curation and readiness decisions; it does
not replace the v2.0.0 literature snapshot or promote reported parameters to
defaults merely because they appear in the literature.

Object counts:

- 1,640 sources
- 114 MethodAtoms
- 417 ParameterCandidates
- 1 AdapterDefinition
- 55 FlowSlotContracts
- 7 RiskRuleCandidates
- 8 ReportingRequirements
- 5 FlowTemplates
- 3,244 AtomEvidenceLinks

The five templates and metadata-only source records remain in the human-review
queue documented by the public software release. Run
`python validation/validate_v124_evidence.py` from the repository root to
validate this snapshot.
