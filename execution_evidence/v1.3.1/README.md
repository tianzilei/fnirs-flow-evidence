# Execution and evaluation evidence for fnirs-flow v1.3.1

These records document the guided finger-tapping workflow, the whole-head
batch analysis and the evaluations of shared analysis records and method
recommendations. The analysis software is
[fnirs-flow v1.3.1](https://github.com/tianzilei/fnirs-flow/releases/tag/v1.3.1).
The packaged datasets are derived results. The two original datasets are
available from [Zenodo](https://doi.org/10.5281/zenodo.5529797) and
[OpenNeuro](https://doi.org/10.18112/openneuro.ds007738.v1.0.0).

## Downloads

| Evidence | Versioned download | Contents |
|---|---|---|
| Finger-tapping execution and numerical agreement | [Finger-tapping source data](https://github.com/tianzilei/fnirs-flow-evidence/releases/download/v2.3.0/fnirs-flow-v1.3.1-finger-tapping.zip) | Paired GUI, CLI and independent MNE-NIRS outputs, verified portable run exports, environment and re-execution scripts |
| Whole-head batch | [Initial batch](https://github.com/tianzilei/fnirs-flow-evidence/releases/download/v2.3.0/ds007738_batch_source_data.zip) | Inventory of 223 entries, data-quality decisions, 55 contrast exports and batch code |
| Whole-head quality-control adjustment | [Adjusted batch](https://github.com/tianzilei/fnirs-flow-evidence/releases/download/v2.3.0/ds007738_qc_rerun_source_data.zip) | Paired initial and adjusted outcomes, first-sample diagnostics, 183 contrast exports and batch code |
| Figures and controlled recovery trials | [Figure source data](https://github.com/tianzilei/fnirs-flow-evidence/releases/download/v2.3.0/fnirs-flow-v1.3.1-figure-source-data.zip) | Plot data and rendering scripts, recovery trial records, workflow screenshots and final figures |
| Verification and ranking | [Model-evaluation records](https://github.com/tianzilei/fnirs-flow-evidence/releases/download/v2.3.0/fnirs-flow-v1.3.1-model-evaluations.zip) | Cases, supplied evidence, recorded model judgments, field scores, ranking rules, availability checks and replay instructions |

## Group-analysis comparison

[Source counts](group_reference_comparison.csv) compare the same two frozen
ranking rules on the same 24 cases. Each reference is applied to both rules.
The raw reference uses the recorded model judgments. The evidence-checked
reference also requires participant linkage, specified covariates and a cited
fit that jointly documents the requested procedure.

| Reference | Outcome | Comparator | Joint-evidence rule |
|---|---|---|---|
| Raw model consensus | Acceptable recommendations | 6/10 | 4/10 |
| Raw model consensus | Appropriate abstention | 7/14 | 14/14 |
| Evidence-checked consensus | Acceptable recommendations | 4/4 | 4/4 |
| Evidence-checked consensus | Appropriate abstention | 11/20 | 20/20 |

The model-evaluation archive contains the group case-level judgments and both
reference tables. Its README explains how to replay the comparison offline
from saved responses. Human review records evidence and disagreements.
Scoring uses the recorded model judgments and the stated programmatic rules.
