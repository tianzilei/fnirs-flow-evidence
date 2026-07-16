# Selection of materials from the development outputs

This public repository includes only output artifacts that add independent provenance or validation value without redistributing article full text, raw research data, private paths, or transient caches.

## Included

The following materials were incorporated into the public snapshot:

- PubMed search definitions, module counts, search URLs, and query text from `outputs/precision_pubmed_searches/`.
- The 151-record screening decision summary from the same search workflow.
- A sanitized download audit derived from `outputs/organized/summary.json`, `live_status.json`, CSV manifests, and the physical HTML-file count.
- A record-level count audit for the 10 core extraction tables.
- The curated MethodAtom runtime library, evidence links, candidate risks, reporting requirements, and QA outputs from `outputs/methodatom_library/`.
- A sanitized task-GLM execution snapshot archive in `release_assets/`. This archive preserves the selected five-run execution evidence without raw SNIRF files or machine-local paths.

## Excluded

| Development output | Reason for exclusion |
|---|---|
| `outputs/organized/html/` | Downloaded PMC full text is not needed in the evidence repository and would substantially increase repository size. |
| `outputs/PDF2MD0708/`, `outputs/PDF2MD0709/` | OCR-derived or converted article text may contain copyrighted full text. |
| `outputs/NeuroImage_toolbox_software_studies/` | Contains OCR-derived article content; only the bibliographic comparator CSV is retained. |
| Full `outputs/literature_extraction/` tables | The source and evidence tables contain development paths and longer excerpts that require a separate public-release transformation. The verified row-count audit is included instead. |
| `outputs/evidence_run/` | This execution snapshot differs from the numerical snapshot currently cited by the manuscript in GLM degrees of freedom and condition/contrast definitions. It should be archived only after the manuscript and execution snapshot are reconciled. |
| `outputs/demo_*`, `outputs/compiled_flow/`, `outputs/acceptance/` | Intermediate or overlapping compilation snapshots that do not add evidence beyond a selected, versioned execution package. |
| `outputs/local_tapping_analysis/` | Exploratory analysis outputs are not part of the manuscript's currently defined evidence snapshot. |
| `outputs/skills/` | Tooling archives are development artifacts, not manuscript evidence. |

## Release rule

When execution evidence is added, it should come from one immutable run and include the exact flow, software version, data hashes, sanitized run table, execution summary, artifact manifest, provenance log, and source data used for every manuscript table and figure. All manuscript numbers must be generated from that same run. The `release_assets/fnirs-flow-task-glm-execution-snapshot-v1.2.0-20260716.zip` archive is prepared for attachment to the current GitHub Release without creating a new tag.
