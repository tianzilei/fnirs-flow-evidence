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
- A fresh v1.2.3 five-run task-GLM execution archive with run outputs,
  provenance, verified package profiles, input inventory, and exact public
  wheel/release identity.
- A v1.2.3 reproducibility-profile `.fnirsflow.zip` for OpenNeuro ds007738.
  It records 1,024 discovered files and 223 BIDS runs through portable
  `external-data://ds007738/` URIs without redistributing the 40 GB dataset.
- Versioned execution source-data tables derived from the v1.2.3
  execution archive, including run-level QC, GLM, pipeline, and explicit
  artifact-record counts.

## Excluded

| Development output | Reason for exclusion |
|---|---|
| `outputs/organized/html/` | Downloaded PMC full text is not needed in the evidence repository and would substantially increase repository size. |
| `outputs/PDF2MD0708/`, `outputs/PDF2MD0709/` | OCR-derived or converted article text may contain copyrighted full text. |
| `outputs/NeuroImage_toolbox_software_studies/` | Contains OCR-derived article content; only the bibliographic comparator CSV is retained. |
| Full `outputs/literature_extraction/` tables | The source and evidence tables contain development paths and longer excerpts that require a separate public-release transformation. The verified row-count audit is included instead. |
| `outputs/evidence_run/` | Superseded execution snapshot with different GLM degrees of freedom and condition/contrast definitions; excluded in favor of the canonical v1.2.3 archive. |
| `outputs/demo_*`, `outputs/compiled_flow/`, `outputs/acceptance/` | Intermediate or overlapping compilation snapshots that do not add evidence beyond a selected, versioned execution package. |
| `outputs/local_tapping_analysis/` | Exploratory analysis outputs are outside the defined evidence-release scope. |
| `outputs/skills/` | Tooling archives are development artifacts, not evidence records. |

## Release rule

Canonical execution evidence must come from one immutable execution
archive and include the exact flow, software version, portable input inventory,
run table, execution summary, artifact manifest, provenance log, and source
data used for reported metrics and visualizations. The v1.2.3 five-run snapshot is the
current canonical execution evidence. Its source data distinguish manifest
records, file-backed records, and in-memory records. The v1.2.0 snapshot is
historical release material and must not be mixed with v1.2.3 numerical claims.
