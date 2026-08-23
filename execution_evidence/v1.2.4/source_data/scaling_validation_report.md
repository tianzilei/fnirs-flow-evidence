## Material Passport

- Origin Skill: experiment-agent
- Origin Mode: validate
- Origin Date: 2026-08-22
- Verification Status: VERIFIED
- Version Label: validation_v1

## Validation Report

- **Source**: ds007738 post-fix MNE FIR scaling benchmark
- **Overall Confidence**: CAUTION

The timing matrix completed all 80 prespecified cells: four real-data workload sizes, four worker counts, and five randomized repetitions. All 80 records have unique design keys and `completed` status. The `CAUTION` rating reflects the uncontrolled operating-system file cache, execution on one machine, and byte-level differences between serial and process-pool outputs; it does not indicate a failed timing run.

### Statistical findings

| Metric | Design | Value | Interpretation | Confidence |
|---|---|---:|---|---|
| 55-run median elapsed time | 1 worker, five repetitions | 258.434 s (IQR 2.647 s) | Serial reference | SOLID |
| 55-run median elapsed time | 8 workers, five repetitions | 44.954 s (IQR 1.070 s) | Shorter elapsed time for this workload and machine | SOLID |
| 55-run throughput | 8 workers | 1.223 runs/s | Descriptive workload throughput | SOLID |
| 55-run speedup | 8 versus 1 worker | 5.749× | Workload-dependent parallel speedup | SOLID |
| 55-run parallel efficiency | 8 workers | 0.719 | Sublinear scaling | SOLID |
| 55-run median peak RSS | 8 workers | 4.07 GiB | Higher memory cost than the 0.75-GiB serial median | SOLID |
| 1-run speedup | 8 versus 1 worker | 0.676× | Process-pool overhead outweighs parallel benefit | SOLID |

No p-values, confidence intervals, or population-effect estimates were calculated. The five repetitions estimate same-machine timing variability for a workload configuration; they are not independent subjects or scientific replicates.

### Warnings

| Type | Detail | Affected evidence |
|---|---|---|
| Cache control | The operating-system file cache was not cleared or controlled. | Absolute timing and external generalization |
| Hardware scope | All timings were obtained on one physical machine. | Cross-machine performance claims |
| Hash boundary | For each workload, hashes were stable across five serial repetitions and across 15 process-pool repetitions, but serial and process-pool hashes differed. | Byte-identical cross-mode reproducibility |
| Comparator boundary | Direct MNE timing was evaluated separately on an eight-run paired workload; Cedalion did not receive a complete runtime benchmark. | Cross-software speed claims |
| Contaminated preliminary run | A preliminary 45-cell checkpoint overlapped a long-running pytest process and is archived under `scaling_benchmark_fir_postfix_v2_contaminated_20260822`; it was excluded from reported values. | Timing provenance |

### Fallacy scan

- **Coverage**: 11/11 fallacy types checked

| Fallacy | Severity | Finding |
|---|---|---|
| Simpson's paradox | NOTE | Worker effects are reported separately for each workload; no aggregate worker effect is used. |
| Ecological fallacy | NOTE | Results are workload-level engineering measurements and are not generalized to participant-level effects. |
| Berkson's paradox | NOTE | Completed GLM runs define the engineering workload; no association analysis is performed on the selected subset. |
| Collider bias | NOTE | No covariate-adjusted association or causal model is fitted. |
| Base-rate neglect | NOTE | Defect sensitivity/specificity is explicitly restricted to the curated 26-case library; no population predictive value is claimed. |
| Regression to the mean | NOTE | No extreme-score pre/post comparison is used. |
| Survivorship bias | CAUTION | Scaling uses the 55 completed Task-GLM runs; terminal-state accounting for all 223 source runs is reported separately, so scaling cannot be generalized to rejected or invalid runs. |
| Look-elsewhere effect | NOTE | All 16 prespecified workload/worker cells are reported; no cell was selected by significance. |
| Garden of forking paths | CAUTION | The design was fixed in the benchmark script and JSON, but the run was not externally preregistered; the contaminated preliminary run and replacement are disclosed. |
| Correlation does not imply causation | NOTE | Claims are limited to measured runtime under assigned worker configurations, not scientific or clinical causation. |
| Reverse causality | NOTE | Not applicable to the controlled worker-count benchmark. |

### Reproducibility

- **Method**: one complete post-fix run with five repeated executions per cell; separate same-machine clean-environment scientific-output check
- **Verdict**: PARTIALLY_REPRODUCIBLE

| Metric | Repetitions | Result | Status |
|---|---:|---|---|
| Design completion | 80 | 80 unique completed cells | MATCH |
| Timing structure | 5 per cell | All 16 cells have five observations and reported medians/IQRs | MATCH |
| Serial output hash | 5 per workload | One hash within each workload | MATCH |
| Process-pool output hash | 15 per workload | One hash within each workload across 2/4/8 workers | MATCH |
| Serial versus process-pool hash | 20 per workload | Two hashes per workload | MISMATCH |
| Operation-level numerical agreement | All 55 completed Task-GLM runs (495 run-operation comparisons) | All selected MNE/MNE-NIRS comparisons within `rtol=1e-10`, `atol=1e-12` | WITHIN_TOLERANCE |

The timing evidence is verified as a complete same-machine execution. Byte-identical cross-mode reproducibility is not established; scientific equivalence relies on the separately archived tolerance-defined numerical comparisons.
