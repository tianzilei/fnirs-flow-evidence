# v1.2.3 execution source data

These tables are derived from
`release_assets/fnirs-flow-task-glm-execution-snapshot-v1.2.3-20260821.zip`.
They are the canonical numerical source for repository release v2.1.0 and can
be reused by downstream reports, visualizations, and publications. The earlier
v1.2.0 source tables must not be mixed with these values.

## Files

- `qc_run_summary.csv`: run-level SCI and bad-channel values.
- `execution_metrics.csv`: release-level execution metrics with explicit units
  and definitions.
- `run_summary.csv`: consolidated run-level acquisition, QC, step, and
  artifact-record data.
- `artifact_summary.csv`: artifact-manifest counts by persistence class.
- `glm_results.csv`: run-level GLM dimensions, conditions, and degrees of
  freedom.
- `pipeline_summary.csv`: one-row execution and workflow summary.

## Counting rules

The artifact manifest contains 105 records, comprising 55 file-backed records
with persistent `project://` URIs and 50 in-memory records without persistent
URIs. Each run has 21 manifest records (11 file-backed and 10 in-memory). These
counts describe manifest records and must not be relabeled as 105 generated
files.

Each run completed 11 analytical or output steps. The completed `roi_output`
step recorded that no ROI mapping was configured and did not produce an ROI
summary. Artifact-producing step counts and completed-step counts therefore
describe different units.

## Validation

From the repository root, run:

```bash
python validation/validate_execution_evidence.py
```

The validator reads the archived execution, recalculates the run-level values
and artifact counts, and compares them with these CSV files. No repository-wide
or release-asset checksum file is required.
