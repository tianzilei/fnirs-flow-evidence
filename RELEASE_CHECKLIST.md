# Evidence release checklist

Use this list when preparing a public copy. The [change history](CHANGELOG.md) identifies older releases and the [selection notes](OUTPUTS_SELECTION.md) describe the current contents.

## Versions and attribution

- [ ] Match the [software environment](execution_evidence/v1.3.3/versions.json) to fnirs-flow v1.3.3 at commit `e1afb32821297166791c5efde98b3cef6d0b09df`.
- [ ] Check the [literature manifest](S5_validation_and_qa/library_manifest.json) and [runtime inventory](execution_evidence/v1.3.3/registry/inventory.csv) separately. The former records 114 methods and the latter 141.
- [ ] Compare [citation metadata](CITATION.cff) and [Zenodo metadata](.zenodo.json) with the [dataset and software notices](THIRD_PARTY_NOTICES.md). Keep the software, collection and repository release identifiers distinct.

## Records and privacy

- [ ] Check the [result index](execution_evidence/v1.3.3/README.md) against the files intended for distribution. Review changes before updating [SHA256SUMS](execution_evidence/v1.3.3/SHA256SUMS). Paths in that file are relative to the execution directory.
- [ ] Verify that the [local trial scores](execution_evidence/v1.3.3/tables/S5_trial_scores.csv) match the 12 receipts under the [documented criteria](execution_evidence/v1.3.3/REPRODUCE.md#local-trial-scores). Check the 48 recorded local matches separately from the 396 online table comparisons.
- [ ] Review files and nested archives for private paths, credentials, raw recordings, full texts, drafts and unrelated project identifiers. Preserve the original trial receipts and the contents of the reader test packages.

## Validation

- [ ] Run the [three repository checks](README.md#verification) on the files that a clean checkout will contain. Confirm that all 12 figure plates and 45 source inputs pass validation.
- [ ] Run the [offline examples](execution_evidence/v1.3.3/REPRODUCE.md#offline-verification) with a fresh output directory. Check that no source files change.
- [ ] After publication, confirm that the [validation workflow](.github/workflows/validate.yml) passed for the published commit.
