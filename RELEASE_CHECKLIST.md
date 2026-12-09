# Release checklist

## Repository state

- [ ] `main` contains the intended v2.3.0 release commit.
- [ ] The worktree is clean after the release commit.
- [ ] `CITATION.cff`, `.zenodo.json`, `CHANGELOG.md`, `LICENSE`, and
  `THIRD_PARTY_NOTICES.md` identify release v2.3.0 consistently.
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

- [ ] Create annotated tag `v2.3.0` from the validated release commit.
- [ ] Push `main` and tag `v2.3.0`.
- [ ] Create a non-draft, non-prerelease GitHub Release from `v2.3.0`.
- [ ] Attach the five downloads listed in the v1.3.1 evidence index.
- [ ] Confirm that the connected Zenodo integration ingests the release.
- [ ] Confirm creator, title, version, license, related identifiers, and files
  on the Zenodo record before final publication.
- [ ] Record the version DOI in downstream citations and publications.
