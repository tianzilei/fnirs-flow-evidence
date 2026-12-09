# Public evidence checklist

## Repository state

- [ ] `main` contains the intended public evidence snapshot.
- [ ] The worktree is clean after the update.
- [ ] `CITATION.cff`, `.zenodo.json`, `CHANGELOG.md`, `LICENSE`, and
  `THIRD_PARTY_NOTICES.md` identify the v2.2.2 evidence snapshot consistently.
- [ ] Literature evidence-library v2.0.0, runtime snapshot v1.2.4, and
  fnirs-flow v1.2.4 are identified as included component versions.

## Validation

- [ ] `python validation/validate_evidence.py` passes.
- [ ] `python validation/validate_execution_evidence.py` passes.
- [ ] `python validation/validate_release_metadata.py` passes.
- [ ] `python validation/validate_v124_evidence.py` passes.
- [ ] GitHub Actions passes on `main`.
- [ ] No private absolute paths or unresolved release markers are present.

## Public access

- [ ] The archive index links to files available in the repository.
- [ ] Drafts, unpublished results, and their verification files stay in the
  local project.
