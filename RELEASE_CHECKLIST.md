# Release checklist

## Repository state

- [ ] `main` contains the intended v2.2.2 release commit.
- [ ] The worktree is clean after the release commit.
- [ ] `CITATION.cff`, `.zenodo.json`, `CHANGELOG.md`, `LICENSE`, and
  `THIRD_PARTY_NOTICES.md` identify release v2.2.2 consistently.
- [ ] Literature evidence-library v2.0.0, runtime snapshot v1.2.4, and
  fnirs-flow v1.2.4 are identified as included component versions.

## Validation

- [ ] `python validation/validate_evidence.py` passes.
- [ ] `python validation/validate_execution_evidence.py` passes.
- [ ] `python validation/validate_release_metadata.py` passes.
- [ ] `python validation/validate_v124_evidence.py` passes.
- [ ] GitHub Actions passes on the release commit.
- [ ] No private absolute paths or unresolved release markers are present.

## Publication

- [ ] Create annotated tag `v2.2.2` from the validated release commit.
- [ ] Push `main` and tag `v2.2.2`.
- [ ] Create a non-draft, non-prerelease GitHub Release from `v2.2.2`.
- [ ] Attach the v1.2.4 evidence archive assets; do not attach hash sidecars.
- [ ] Confirm that the connected Zenodo integration ingests the release.
- [ ] Confirm creator, title, version, license, related identifiers, and files
  on the Zenodo record before final publication.
- [ ] Record the version DOI in downstream citations and publications.
