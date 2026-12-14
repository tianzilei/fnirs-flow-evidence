# Reproducing the v1.3.3 results

## Offline verification

Start at the repository root with Python 3.10 or later and optimization disabled. The commands below use the standard library. They read the archive without accessing a provider or starting a new trial. Keep the same shell for subsequent sections so that `OUT` continues to point to your temporary directory.

```sh
cd execution_evidence/v1.3.3
OUT="$(mktemp -d)"
python3 -B scripts/verify.py
python3 -B scripts/replay.py --output "$OUT/review"
python3 -B scripts/score_local_trials.py --output "$OUT/local-scores"
```

| Command | Checks and outputs |
|---|---|
| [verify.py](scripts/verify.py) | Checks the runtime registry, two portable exports, six command-line files, channel and group estimates, paired whole-head reports and 238 GLM tables. It also checks branch history, cache results, reference comparisons, local trial scores and model records. |
| [replay.py](scripts/replay.py) | Writes five CSV files. One summarizes absolute channel differences for separations below 10 mm and at least 10 mm. Four cover field checks, group answers, paired review results and field totals. |
| [score_local_trials.py](scripts/score_local_trials.py) | Checks 12 trial scores and writes `recovery_http.csv` and `S5_trial_scores.csv`. Expected completion counts and means appear [below](#local-trial-scores). |

Each output directory must be new. To repeat the commands, create a fresh `OUT`. The [repository checks](../../README.md#verification) also validate the checksums, nested archives, relative links and release metadata.

### Online records and review

The [online archive](online/records.zip) contains `reviews.jsonl`, the workflow scope, 19 trace files and 66 exports with verification receipts. The traces describe the online workflows. The 12 local recovery trials have their own [client receipts](source_data/recovery/). The response records retain the item list, request hash, time, returned model, HTTP outcome and visible answer for requests covering the common tasks. A multi-item response may also contain answers to other tasks. Only the [ten shared cases](online/cases.json) enter the replay. The original configuration IDs link these records to the [panel](online/configurations.csv).

- Requests are sorted by start time and attempt label. Setup-only failures are excluded. An invalid response permits a retry. Once a structurally valid response is selected for a task, later answers do not replace it.
- [Scoring functions](scripts/scoring.py) check value, status, source file, cited line range, quotation and supporting evidence. An omitted field in a valid array fails that field. The 1,820 field rows include 1,680 paired checks and 140 version controls.
- For the six shared group cases the accepted candidate set is compared with the recorded joint-eligibility reference. The two missing-information cases contribute 139 responses. The [recommendation results](source_data/holdout/) preserve the separate frozen evaluations. The verifier recounts hits and abstentions from saved judgments and rankings.
- The verifier checks each online export against its receipt, the recorded plan, two injected service errors and six browser reference hashes. This yields 396 table comparisons. No new requests to a model service are needed.

## Local trial scores

The [stage scores](tables/S5_trial_scores.csv) support Section 3.6, the Figure 8A caption, Table S5 and Figure S1C. The [local client](scripts/analysis/recovery.py) recorded completion, dropped responses, job identifiers and export checks in the [original trial table](tables/S5_recovery.csv) and [12 receipts](source_data/recovery/). The [scoring script](scripts/score_local_trials.py) assigns points to those outcomes using the [server requests](source_data/recovery_http.csv) to check each sequence. The numeric scores are stored separately from the original records.

| Table S5 condition | Completed | Matched tables | Mean score | Figure S1C |
|---|---:|---:|---:|---|
| Response loss | 4/4 | 24/24 | 100/100 | Outside panel |
| Receipt lookup enabled | 4/4 | 24/24 | 100/100 | Upper bar |
| Receipt lookup disabled | 0/4 | No exports | 10/100 | Lower bar |

Section S10.2 supplies the six weights. As a cross-check, those weights give the recorded total for each of the 78 scored [online attempts](online/S6_attempts.csv). The local criteria below follow the events described in Section S10.1 and the client code. The archive contains no dated specification of these local criteria from before the trials.

| Stage | Points | Evidence required in these trials |
|---|---:|---|
| Binding | 10 | Successful bind and prepare requests with a recorded plan ID. |
| Confirmation | 15 | The client retained the confirmation or retrieved the current receipt and used the approval ID to submit a preview. |
| Preview | 15 | The client recorded a completed preview ID with matching submission and status requests. |
| Formal run | 25 | The client recorded a completed formal run ID with matching submission and status requests. |
| Export | 25 | The client verified the export for that run, recorded its archive hash and matched all six reference tables. |
| Recovery | 10 | After the injected loss, the client retried the affected requests or retrieved the receipt and completed a verified export. The online test used a separate submission recovery call. |

In all four no-lookup trials the server returned HTTP 200 for confirmation. The client discarded the response body, had no usable approval ID and made no further request. Binding was the only stage that earned points. Export checks rely on the original client assertions and recorded results. The eight local export archives are unavailable for a new comparison.

The [server extract](source_data/recovery_http.csv) contains 290 project-specific requests from the original `diagnostics/web.log`. Each row retains its source line number, project ID, method, route relative to the project and HTTP status. It omits host addresses, ports and unrelated entries. Seven requests after the first trial (lines 358–364) cover the [scope checks](source_data/scope_checks.json) and are excluded from scoring. The extract does not contain response bodies. The client receipts identify which responses were discarded.

### Check one trial

For project `32c0c9258e2d`, the [first no-lookup receipt](source_data/recovery/no_lookup_1.json) records the discarded confirmation. Lines 1313–1316 in the server extract end with that request. The matching score row gives 10 binding points and zero for the remaining stages. A blank `matched_tables` field means there was no export to compare.

The [offline commands](#offline-verification) use the filtered extract. To check the extract against the original private log, a holder of that file can run `python3 -B scripts/score_local_trials.py --web-log "$WEB_LOG"` with `WEB_LOG` set to its location. The script verifies the original digest and compares the extracted rows. The figure labels never enter the score calculation.

## Repeat the reference fit and relink an export

Use the [tapping dataset](https://doi.org/10.5281/zenodo.5529797). Set `TAPPING` to the BIDS root containing `sub-01` through `sub-05`. The [input inventory](source_data/tapping_inputs.csv) gives signal and event hashes. The [independent environment](source_data/independent/run.json) records the scientific packages used with Python 3.10.22. The optional distance check uses MNE 1.12.1.

```sh
python3 scripts/replay.py --tapping-root "$TAPPING" --output "$OUT/measured"
python3 scripts/standalone_mne_nirs.py "$TAPPING" "$OUT/independent"
```

Compare the output with [the independent reference](source_data/independent/). Coefficients are in molar units (M). The comparison with the browser used relative tolerance 10⁻⁹ and absolute tolerance 10⁻¹⁸ M.

With [fnirs-flow v1.3.3](https://github.com/tianzilei/fnirs-flow/releases/tag/v1.3.3) available to the interpreter, use the following CLI sequence. Compare the five recording CSVs and the group CSV under `derivatives` with the [recorded digests](source_data/relink_checks.csv).

```sh
python3 -m fnirs_flow.cli import-package source_data/tapping_v1.3.3.fnirsflow.zip --outdir "$OUT/import"
python3 -m fnirs_flow.cli relink-data "$OUT/import" --data-root "$TAPPING"
python3 -m fnirs_flow.cli rerun "$OUT/import" --outdir "$OUT/cli"
```

## Optional analysis drivers

Set `FLOW` to a Git checkout of the [tested commit](https://github.com/tianzilei/fnirs-flow/tree/e1afb32821297166791c5efde98b3cef6d0b09df) including the tests and configurations. Use the scientific and test dependencies in [versions.json](versions.json). The [driver](scripts/recompute.py) checks the commit, reads inputs from the archive and writes outputs, logs and temporary work under the chosen new directory. Some reruns also copy the inputs needed by the selected analysis. Keep scratch directories private because local reports may contain paths or copies of input data.

```sh
python3 scripts/recompute.py "$OUT/summary" batch_descriptives --software "$FLOW"
python3 scripts/recompute.py "$OUT/synthetic" whitening demo --software "$FLOW"
python3 scripts/recompute.py "$OUT/tapping" branches cache topology --software "$FLOW" --tapping "$TAPPING"
python3 scripts/recompute.py "$OUT/local" recovery --software "$FLOW" --tapping "$TAPPING"
python3 scripts/recompute.py "$OUT/atlas" interop --software "$FLOW" --nirsspm "$NIRSSPM"
python3 scripts/recompute.py "$OUT/workers" workers hybrid --software "$FLOW" --cedalion "$CEDALION_PYTHON" --tapping "$TAPPING"
python3 scripts/recompute.py "$OUT/wholehead" wholehead --software "$FLOW" --ds007738 "$DS007738"
```

| Job | Additional requirements and expected result |
|---|---|
| `batch_descriptives` | Uses both saved channel archives. Recomputes run, participant and task summaries without the original recordings. |
| `whitening`, `demo` | Uses the tagged test fixtures, statsmodels, pytest and neuroCombat 0.2.12. Repeats AR(1), DOT, processed-Hb and harmonization checks. |
| `branches`, `cache`, `topology` | Uses the five tapping recordings. GUDHI 3.11.0 is needed for topology. Compare structural fingerprints and numerical outputs. Times, run IDs and the resulting report hashes vary across runs. |
| `recovery` | Requires requests, FastAPI and uvicorn. Starts a temporary loopback service and copies the tapping input directory to a separate store. Runs three sets of four new trials and tests approval scope. These new projects have different IDs. Use the original receipts for Table S5. |
| `interop` | Set `NIRSSPM` to the NIRS-SPM v4 r1 reference directory containing the projection grids, XYZABLT table and Registration samples. Runs mapping and atlas checks. |
| `workers`, `hybrid` | Set `CEDALION_PYTHON` to an isolated Python 3.12.16 interpreter with Cedalion 26.5.1 and MNE 1.9.0. The main interpreter uses MNE 1.12.1. |
| `wholehead` | Set `DS007738` to the extracted [OpenNeuro v1.0.0](https://doi.org/10.18112/openneuro.ds007738.v1.0.0) root. Verifies signal and event hashes and uses both archived drivers. The original drivers use macOS hardware queries, four worker processes and one numerical thread per worker. The inventory covers about 38.8 GB of signal files. |

## Rebuild the plots

Extract the [figure package](figures.zip) outside the archive. The `plates` folder preserves the images embedded in the documents. The default renderer produces color PNG, SVG and PDF variants. The print renderer uses black labels. The editable overview is in `source/Figure_1.drawio`. The plotting inputs are already included. To rebuild them from the 45 source inputs and render both styles, install the versions in `source/requirements.txt` in a separate plotting environment, then run the following.

```sh
SNAPSHOT="$PWD"
python3 -m zipfile -e figures.zip "$OUT/plots"
cd "$OUT/plots"
python3 source/prepare.py "$SNAPSHOT"
python3 source/figures.py
python3 -c 'from source.figures import render_for_word; render_for_word("print")'
```

Figure 8A uses recorded completion flags. Figure S1C uses fixed labels for completion counts and mean scores. See [local trial scores](#local-trial-scores) for the underlying records and stage criteria.
