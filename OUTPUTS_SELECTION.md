# What the archive contains

The [execution index](execution_evidence/v1.3.3/README.md) maps the results from fnirs-flow v1.3.3 to individual files. The earlier [literature snapshot](S6_evidence_report/evidence_snapshot_report.md) keeps its own search dates, identifiers and review status.

## Measurements and derived results

| Material | Included | Scope of verification |
|---|---|---|
| Tapping | [Two portable exports and analysis records](execution_evidence/v1.3.3/source_data/), browser and command-line estimates, independent fits and branch histories | Compare archived tables and digests offline. Relinking and refitting require the five public recordings. |
| Whole-head recordings | [Inventory](execution_evidence/v1.3.3/source_data/ds007738_inventory.csv), [paired runs, channel exports and reports](execution_evidence/v1.3.3/source_data/ds007738/) | The original and adjusted analyses share 223 entries. The archive supports matched comparisons and summaries for 55 initial and 183 adjusted exports. |
| Software comparisons | [Mapping and numerical results](execution_evidence/v1.3.3/tables/) and [analysis drivers](execution_evidence/v1.3.3/scripts/analysis/) | Mapping checks cover syntax and settings. Numerical comparisons are specific to the tested arrays and reference calculations. |
| Figures | [Rendered plates, plotting inputs and source](execution_evidence/v1.3.3/figures.zip) | The 12 plates preserve the displayed results. The [plotting notes](execution_evidence/v1.3.3/REPRODUCE.md#rebuild-the-plots) identify fixed labels and the records used to check them. |

## Local recovery trials

The [original trial table](execution_evidence/v1.3.3/tables/S5_recovery.csv) and [12 client receipts](execution_evidence/v1.3.3/source_data/recovery/) record the outcomes. The [server extract](execution_evidence/v1.3.3/source_data/recovery_http.csv) retains 290 requests for those projects, with source line numbers and no host addresses or ports. Seven requests relate to [approval scope checks](execution_evidence/v1.3.3/source_data/scope_checks.json) after the first trial.

The [scoring script](execution_evidence/v1.3.3/scripts/score_local_trials.py) joins records by project ID and checks the sequence of requests, discarded responses and job identifiers. It assigns [stage points](execution_evidence/v1.3.3/tables/S5_trial_scores.csv) using the [local scoring rules](execution_evidence/v1.3.3/REPRODUCE.md#local-trial-scores). The eight successful receipts record 48 table matches and eight archive hashes. The original local export packages are unavailable for a fresh file comparison.

## Other evaluations

- The [workflow panel](execution_evidence/v1.3.3/online/configurations.csv) includes 73 configurations with 86 attempts, including failures and retries. Four catalog entries with no workflow attempt are outside this panel. The [record package](execution_evidence/v1.3.3/online/records.zip) includes the 66 verified online exports, responses, request metadata and local traces from the online evaluation.
- The [paired review](execution_evidence/v1.3.3/online/S7D_panel_reviews.csv) covers 70 configurations. The [ten common cases](execution_evidence/v1.3.3/online/cases.json) include six group cases. Bundled replies may contain additional answers outside this selection.
- The [recommendation evaluations](execution_evidence/v1.3.3/source_data/holdout/) retain the cases, source registers, judgments, rankings and audit receipts used for calibration and holdouts. The receipts identify frozen inputs by hash.

## Public copies and omissions

The [registry inventory](execution_evidence/v1.3.3/registry/inventory.csv) records software and public hashes. Seven background descriptions were clarified without changing target identifiers. The [registry notes](execution_evidence/v1.3.3/registry/README.md) identify the affected rows.

Adapter reports, processed-Hb manifests and whole-head reports omit workstation prefixes. The retained relative paths identify artifacts, synthetic inputs or public recordings. The archive excludes raw human recordings, article full texts, private server logs, credentials, live provider clients, unrelated pilots, drafts and correspondence. See [resource notices](THIRD_PARTY_NOTICES.md) for the original data and software.
