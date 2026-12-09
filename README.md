# fnirs-flow-evidence

This repository provides the evidence library and execution records for the
study *fnirs-flow: A shared workflow for interactive and scripted analysis of
functional near-infrared spectroscopy data*. The study used
[fnirs-flow v1.3.1](https://github.com/tianzilei/fnirs-flow/releases/tag/v1.3.1).

## Materials

| Material | Contents |
|---|---|
| [Execution and evaluation evidence](execution_evidence/v1.3.1/README.md) | GUI, CLI and independent finger-tapping results, whole-head batch and quality-control results, figure source files and scoring records |
| [MethodAtom evidence library](S3_methodatom_traceability/) | Literature source identifiers, MethodAtoms, evidence links, candidate parameters, workflow contracts and templates |
| [Literature evidence report](S6_evidence_report/evidence_snapshot_report.md) | Search scope, extraction methods, evidence interpretation and library validation |
| [Runtime MethodAtom library](https://github.com/tianzilei/fnirs-flow/tree/v1.3.1/fnirs_flow/registry/methodatom_lib) | Registry used by fnirs-flow v1.3.1, maintained with the software |

The literature evidence library is snapshot v2.0.0. Its MethodAtoms and source
records document the origins of the software's workflow methods. To examine a
MethodAtom, find its identifier in the method table, follow its evidence links
to the source index, and use the DOI, PMID or PMCID to check the source.

The [execution evidence index](execution_evidence/v1.3.1/README.md) explains how to download the
study outputs and replay the evaluations. Original recordings are available
from [Zenodo](https://doi.org/10.5281/zenodo.5529797) and
[OpenNeuro](https://doi.org/10.18112/openneuro.ds007738.v1.0.0).
The archive includes derived results and portable settings.

## Validation

From the repository root:

```sh
python3 validation/validate_evidence.py
python3 validation/validate_execution_evidence.py
python3 validation/validate_release_metadata.py
```

## Citation and licensing

Use [CITATION.cff](CITATION.cff) for the evidence archive citation. Report
fnirs-flow v1.3.1 when using the execution records. Cite the two datasets
separately when using their recordings.

Except where otherwise noted, original evidence tables, schemas, documentation, summaries, and validation materials are licensed under [Creative Commons Attribution 4.0 International](LICENSE). The license applies only to rights held by the repository contributors. It does not relicense source articles, third-party software, downloaded full text, trademarks, or third-party database content.
