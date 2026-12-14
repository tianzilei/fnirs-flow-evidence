# Third-party materials and related resources

The [CC BY 4.0 license](LICENSE) applies to original archive materials for which the archive creator holds the relevant rights. The sources below retain their respective terms.

## Software and reference resources

[fnirs-flow v1.3.3](https://github.com/tianzilei/fnirs-flow/releases/tag/v1.3.3) supplied the [runtime library and evidence scorer](execution_evidence/v1.3.3/registry/README.md). The copy includes the [MIT license](execution_evidence/v1.3.3/registry/LICENSE). The [inventory](execution_evidence/v1.3.3/registry/inventory.csv) documents the hashes of the original software tables and public copies.

The [analysis guide](execution_evidence/v1.3.3/REPRODUCE.md#optional-analysis-drivers) identifies external software environments and the NIRS-SPM reference grids used for selected comparisons. The earlier literature snapshot cites the NIRS-SPM v4 user guide under the external identifier `SRC_NIRS_SPM_USER_GUIDE_V4`. The [traceability guide](S3_methodatom_traceability/README.md) explains that reference.

## Original recordings

| Dataset | Original source | Derived material |
|---|---|---|
| BIDS-NIRS Finger Tapping | [Zenodo](https://doi.org/10.5281/zenodo.5529797) | [Input identities and hashes](execution_evidence/v1.3.3/source_data/tapping_inputs.csv), workflow settings and statistical estimates |
| Whole-Head Cocktail Party fNIRS v1.0.0 | [OpenNeuro ds007738](https://doi.org/10.18112/openneuro.ds007738.v1.0.0) | [Recording inventory](execution_evidence/v1.3.3/source_data/ds007738_inventory.csv), quality checks, channel estimates and reports |

Obtain the original recordings from their repositories, follow the stated terms and cite the datasets when using them.

## Bibliographic metadata and evidence summaries

The [literature source index](S3_methodatom_traceability/sources.csv) and [runtime source index](execution_evidence/v1.3.3/registry/sources.csv) preserve identifiers, bibliographic metadata and locators for their respective collections. Titles, source excerpts and summaries may be subject to the terms of their originating services and publications. Downloaded PDFs, publisher HTML and OCR full texts are excluded.

## Evaluation records

The [online evaluation records](execution_evidence/v1.3.3/online/) identify provider and model configurations for reproducibility. Recorded answers, bibliographic excerpts and software names remain subject to the rights of their respective holders. The archive excludes account credentials and live provider clients. Offline checks read prompts and responses as historical data.

The [local trial records](execution_evidence/v1.3.3/source_data/recovery/) describe scripted client behavior. The [server extract](execution_evidence/v1.3.3/source_data/recovery_http.csv) contains only the trial projects and their request metadata. See the [selection notes](OUTPUTS_SELECTION.md) for details.
