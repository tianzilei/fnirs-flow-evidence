# Release assets

This directory contains release-ready archive assets that can be attached to the current GitHub Release without creating a new tag.

## Task-GLM execution snapshot

- Asset: `fnirs-flow-task-glm-execution-snapshot-v1.2.0-20260716.zip`
- Checksum: `fnirs-flow-task-glm-execution-snapshot-v1.2.0-20260716.zip.sha256`
- Software release: `tianzilei/fnirs-flow` tag `v1.2.0`
- Software commit: `8180d124c3f0e6ed69829a6c6104ac22c51e4354`
- Public dataset: BIDS-NIRS-Tapping, DOI `10.5281/zenodo.5529797`

The archive freezes the five-run task-GLM execution snapshot used by the manuscript-facing execution-evidence package. It includes compile artifacts, execution summaries, source-data CSV files, and generated reviewer/reproducibility/submission packages. It does not redistribute raw SNIRF files.

All dataset paths inside `compiled/data_manifest.json` and `compiled/run_table.csv` were sanitized before packaging. Machine-local paths were replaced with `dataset://bids-nirs-tapping/...` URIs and dataset-relative paths. The archive also contains `SANITIZED_RELEASE_MANIFEST.sha256` for the files inside the payload.
