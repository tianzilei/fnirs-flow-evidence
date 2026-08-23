# fnirs-flow v1.2.4 execution source data

These files record bounded validation associated with public fnirs-flow
v1.2.4 (`aae97c79bcdea3d6668c71e674f1b216898b8459`).

- `selected_runs.csv`, `equivalence_results.csv`, and
  `equivalence_summary.json` were regenerated with the public v1.2.4 source.
  They cover all 55 completed ds007738 Task-GLM runs and 495 run-operation
  comparisons at `rtol=1e-10`, `atol=1e-12`.
- `scaling_*` records the post-fix 80-cell benchmark from the implementation
  lineage released as v1.2.4. The benchmark source commit was development
  commit `3c5f079f4516ee6475cfeb2423835ab99b985510`; it is not relabeled as a
  fresh wheel benchmark.
- `defect_case_results.csv` and `defect_truth_summary.json` record the curated
  26-case regression library. Messages and local paths were excluded from the
  public table.
- `baseline_summary.json` and `run_level_summary.csv` record terminal-state
  accounting for all 223 ds007738 SNIRF runs: 55 completed, 156 failed the SCI
  gate, 11 were preprocessed without usable task events, and one had invalid
  SNIRF structure.

The 55 completed runs are the subset that passed the execution and QC gates.
These tables do not establish equivalence for the 168 source runs that did not
yield a usable GLM, general cross-software equivalence, independent-site
reproducibility, or speed superiority.

Together, these files support the terminal-state, scaling, all-completed
operation-comparison, and curated defect/control evidence blocks. The
operation comparison expands the earlier nine-run stratified audit to all 55
completed Task-GLM runs.
