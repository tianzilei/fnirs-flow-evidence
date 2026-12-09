# Changelog

All notable changes to the repository-level evidence archive are documented
here. The repository release version is distinct from the version of an
included evidence-library snapshot or the fnirs-flow software release used to
generate execution records.

## 2.3.0 - 2026-12-09

- Added the fnirs-flow v1.3.1 finger-tapping and whole-head batch materials,
  including the initial and first-sample-adjusted contrast exports.
- Published figure source data, controlled recovery records and offline
  model-evaluation archives.
- Added a fixed-rule comparison of raw and evidence-checked references for
  24 held-out group-analysis cases.
- Retained the earlier execution and runtime snapshots under their own versions.

## 2.2.2 - 2026-08-23

- Added sanitized `baseline_summary.json` and `run_level_summary.csv` source
  data for terminal-state accounting across all 223 ds007738 runs.
- Added an evaluation claim-to-artifact map covering terminal states, scaling,
  operation-level comparison, and the curated defect/control library.
- Identified the all-completed comparison scope as 55 Task-GLM runs, nine
  operations, and 495 tolerance-defined run-operation comparisons.
- Rebuilt the v1.2.4 public evidence archive to include all four source-data
  blocks and extended release validation accordingly.

## 2.2.1 - 2026-08-23

- Clarified that the v1.2.4 runtime evidence export is release-sanitized and
  semantically aligned with, but not byte-identical to, the software CSVs.
- Documented the seven background-only summary substitutions; identifiers,
  targets, counts, and validation results are unchanged.

## 2.2.0 - 2026-08-23

- Added the `runtime_snapshot/v1.2.4/` export of the MethodAtom, adapter,
  FlowSlot, risk, reporting, template, and source assets bundled by public
  fnirs-flow v1.2.4 (`aae97c7`).
- Added `execution_evidence/v1.2.4/source_data/` with 55-run numerical-
  equivalence results, scaling benchmark tables, and a curated defect/control
  summary.
- Public v1.2.4 source tests passed: 1,287 passed, 13 skipped; all 55
  completed ds007738 runs and 495 operation comparisons passed the prespecified
  `rtol=1e-10`, `atol=1e-12` tolerances.
- The literature evidence snapshot remains v2.0.0; the v1.2.3 five-run assets
  remain available as historical release material.

## 2.1.0 - 2026-08-21

- Added the canonical five-run task-GLM execution archive generated with
  fnirs-flow v1.2.3.
- Added versioned execution source data and direct archive-to-table validation.
- Added the portable ds007738 reproducibility-profile `.fnirsflow.zip`.
- Distinguished artifact-manifest, file-backed, and in-memory record counts.
- Removed repository-wide and release-asset checksum sidecars.
- Decoupled the archive structure and documentation from any specific
  publication, figure, or table numbering.
- Added citation, Zenodo, third-party, release, and continuous-validation
  metadata.

## 2.0.0 - 2026-07-16

- Released evidence-library snapshot v2.0.0 with 1,637 public source records,
  114 MethodAtoms, 562 ParameterCandidates, and 2,108 evidence links.
- Added search, screening, schema, traceability, risk, reporting, and QA records.
- Added the historical v1.2.0 task-GLM execution snapshot.
