# Execution archives

Download the versioned execution and reproducibility archives from this directory.

## v1.2.4 evidence source-data archive

- Archive: [v1.2.4 evidence source data](fnirs-flow-v1.2.4-evidence-source-data-20260823.zip)
- Software release: `tianzilei/fnirs-flow` tag `v1.2.4`, commit `aae97c7`
- Contents: runtime MethodAtom snapshot plus 55-run equivalence, scaling, and
  curated defect/control source data
- Raw SNIRF data included: no
- SHA-256: `79e416b1777ff42010daa10e7f7da60bc57ab8f2c3fa08daa9c9234eff6cba43`

This archive is generated from `runtime_snapshot/v1.2.4/` and
`execution_evidence/v1.2.4/source_data/`. It contains no downloaded articles,
raw research data, or local absolute paths.

This asset supplies terminal-state accounting for all 223 runs, the 80-cell
scaling benchmark, nine operation comparisons across all 55 completed runs
(495 run-operation comparisons), and the curated 26-case defect/control
summary. The 55-run comparison covers only runs that reached a usable GLM; it
does not convert the 168 other terminal states into equivalence observations.

## Canonical v1.2.3 five-run Task-GLM execution snapshot

- Archive: [v1.2.3 five-run execution](fnirs-flow-task-glm-execution-snapshot-v1.2.3-20260821.zip)
- Software release: `tianzilei/fnirs-flow` tag `v1.2.3`
- Public dataset: BIDS-NIRS-Tapping, DOI `10.5281/zenodo.5529797`
- Result: 5 total, 5 successful, 0 failed, 0 skipped
- Completed steps: 11 per run
- Design: 3 conditions and 1 contrast (`bilateral_tapping_vs_control`)

This is a fresh execution from the public v1.2.3 wheel. It contains the
compiled flow, portable input inventory, five-run outputs and logs, provenance,
dependency versions, and verified package profiles. Raw SNIRF files are not
duplicated.

The artifact manifest contains 105 records across the five runs. Of these, 55
have persistent `project://` URIs and 50 represent in-memory results. Thus each
run contributes 21 manifest records: 11 file-backed records and 10 in-memory
records. These are manifest-record counts, not a claim that 105 files were
written. No ROI summary was produced because ROI mapping was not configured.

Source-data tables derived from this archive are stored in
`../execution_evidence/v1.2.3/source_data/`. Run
`python validation/validate_execution_evidence.py` from the repository root to
cross-check the tables against the archive.

## ds007738 fnirs-flow archive

- Archive: [ds007738 covert-GLM workflow](ds007738-covert-glm-v1.2.3-20260821.fnirsflow.zip)
- Software release: `tianzilei/fnirs-flow` tag `v1.2.3`
- Dataset: OpenNeuro ds007738 v1.0.0, DOI
  `10.18112/openneuro.ds007738.v1.0.0`, CC0
- Inventory discovered: 1,024 files and 223 BIDS runs

This reproducibility-profile `.fnirsflow.zip` stores the ds007738 covert-GLM
flow, plan, execution DAG, risk and reporting outputs, and a portable
`external-data://ds007738/` manifest. It does not copy the 40,309,234,988-byte
source dataset. Importing it with v1.2.3 and binding the local ds007738 root
passed package integrity and relink checks with zero quarantined files.

## Historical v1.2.0 snapshot

- Archive: [v1.2.0 five-run execution](fnirs-flow-task-glm-execution-snapshot-v1.2.0-20260716.zip)
- Software release: `tianzilei/fnirs-flow` tag `v1.2.0`
- Public dataset: BIDS-NIRS-Tapping, DOI `10.5281/zenodo.5529797`

The archive freezes an earlier five-run task-GLM execution snapshot. It is
retained only as historical release material and must not be combined with the v1.2.3 source-data
tables. It does not redistribute raw SNIRF files.

All dataset paths inside that archive were sanitized before packaging.
