# PubMed search log for the v2.0.0 literature snapshot

The nine modules below record the searches run on 6 July 2026 without the methods-only filter. They returned 11,694 records before deduplication. The [screening summary](search_and_screening_summary.md) explains how this total relates to the literature library. The saved query text and counts correspond to the search date.

| Topic | Retrieved |
|---|---:|
| Preprocessing pipeline | 539 |
| Motion artifacts and correction | 404 |
| Short channels and systemic physiology | 165 |
| Quality control and signal quality | 2,693 |
| Statistical modeling and multiple comparisons | 602 |
| Resting-state connectivity | 3,113 |
| Machine learning and validation design | 880 |
| Acquisition, probe design, and registration | 2,833 |
| Reporting and reproducibility | 465 |
| **Total across modules** | **11,694** |

Use the [JSON definitions](search_queries.json) or [CSV index](query_index.csv) for programmatic access. The [counts by module](search_summary.csv) preserve both the PubMed count and the number retrieved.

## 01_preprocessing_pipeline - Preprocessing pipeline

- PubMed count: 539
- Retrieved: 539
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0Apreprocess%2A%5Btiab%5D%0AOR%20pre-process%2A%5Btiab%5D%0AOR%20pipeline%2A%5Btiab%5D%0AOR%20%22signal%20processing%22%5Btiab%5D%0AOR%20%22data%20processing%22%5Btiab%5D%0AOR%20%22optical%20density%22%5Btiab%5D%0AOR%20%22modified%20Beer-Lambert%22%5Btiab%5D%0AOR%20%22modified%20Beer%20Lambert%22%5Btiab%5D%0AOR%20MBLL%5Btiab%5D%0AOR%20DPF%5Btiab%5D%0AOR%20%22differential%20pathlength%22%5Btiab%5D%0AOR%20filter%2A%5Btiab%5D%0AOR%20bandpass%5Btiab%5D%0AOR%20%22band-pass%22%5Btiab%5D%0AOR%20detrend%2A%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
preprocess*[tiab]
OR pre-process*[tiab]
OR pipeline*[tiab]
OR "signal processing"[tiab]
OR "data processing"[tiab]
OR "optical density"[tiab]
OR "modified Beer-Lambert"[tiab]
OR "modified Beer Lambert"[tiab]
OR MBLL[tiab]
OR DPF[tiab]
OR "differential pathlength"[tiab]
OR filter*[tiab]
OR bandpass[tiab]
OR "band-pass"[tiab]
OR detrend*[tiab]
))
```

## 02_motion_artifacts - Motion artifacts and correction

- PubMed count: 404
- Retrieved: 404
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0A%22motion%20artifact%22%5Btiab%5D%0AOR%20%22motion%20artifacts%22%5Btiab%5D%0AOR%20%22motion%20artefact%22%5Btiab%5D%0AOR%20%22motion%20artefacts%22%5Btiab%5D%0AOR%20%22motion%20correction%22%5Btiab%5D%0AOR%20TDDR%5Btiab%5D%0AOR%20%22temporal%20derivative%20distribution%20repair%22%5Btiab%5D%0AOR%20wavelet%5Btiab%5D%0AOR%20spline%5Btiab%5D%0AOR%20PCA%5Btiab%5D%0AOR%20%22principal%20component%20analysis%22%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
"motion artifact"[tiab]
OR "motion artifacts"[tiab]
OR "motion artefact"[tiab]
OR "motion artefacts"[tiab]
OR "motion correction"[tiab]
OR TDDR[tiab]
OR "temporal derivative distribution repair"[tiab]
OR wavelet[tiab]
OR spline[tiab]
OR PCA[tiab]
OR "principal component analysis"[tiab]
))
```

## 03_short_channels_physiology - Short channels and systemic physiology

- PubMed count: 165
- Retrieved: 165
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0A%22short%20channel%22%5Btiab%5D%0AOR%20%22short-channel%22%5Btiab%5D%0AOR%20%22short%20channels%22%5Btiab%5D%0AOR%20%22short-channels%22%5Btiab%5D%0AOR%20%22short%20separation%22%5Btiab%5D%0AOR%20%22short-separation%22%5Btiab%5D%0AOR%20%22superficial%20signal%22%5Btiab%5D%0AOR%20%22superficial%20signals%22%5Btiab%5D%0AOR%20%22systemic%20physiology%22%5Btiab%5D%0AOR%20%22physiological%20noise%22%5Btiab%5D%0AOR%20%22physiological%20interference%22%5Btiab%5D%0AOR%20%22global%20signal%22%5Btiab%5D%0AOR%20%22scalp%20blood%20flow%22%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
"short channel"[tiab]
OR "short-channel"[tiab]
OR "short channels"[tiab]
OR "short-channels"[tiab]
OR "short separation"[tiab]
OR "short-separation"[tiab]
OR "superficial signal"[tiab]
OR "superficial signals"[tiab]
OR "systemic physiology"[tiab]
OR "physiological noise"[tiab]
OR "physiological interference"[tiab]
OR "global signal"[tiab]
OR "scalp blood flow"[tiab]
))
```

## 04_quality_control_signal_quality - Quality control and signal quality

- PubMed count: 2693
- Retrieved: 2693
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0A%22quality%20control%22%5Btiab%5D%0AOR%20%22quality%20assessment%22%5Btiab%5D%0AOR%20%22signal%20quality%22%5Btiab%5D%0AOR%20%22scalp%20coupling%22%5Btiab%5D%0AOR%20%22optode%20coupling%22%5Btiab%5D%0AOR%20saturation%5Btiab%5D%0AOR%20%22signal-to-noise%22%5Btiab%5D%0AOR%20%22signal%20to%20noise%22%5Btiab%5D%0AOR%20SNR%5Btiab%5D%0AOR%20%22scalp%20coupling%20index%22%5Btiab%5D%0AOR%20SCI%5Btiab%5D%0AOR%20%22coefficient%20of%20variation%22%5Btiab%5D%0AOR%20%22bad%20channel%22%5Btiab%5D%0AOR%20%22bad%20channels%22%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
"quality control"[tiab]
OR "quality assessment"[tiab]
OR "signal quality"[tiab]
OR "scalp coupling"[tiab]
OR "optode coupling"[tiab]
OR saturation[tiab]
OR "signal-to-noise"[tiab]
OR "signal to noise"[tiab]
OR SNR[tiab]
OR "scalp coupling index"[tiab]
OR SCI[tiab]
OR "coefficient of variation"[tiab]
OR "bad channel"[tiab]
OR "bad channels"[tiab]
))
```

## 05_statistical_modeling - Statistical modeling and multiple comparisons

- PubMed count: 602
- Retrieved: 602
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0A%22general%20linear%20model%22%5Btiab%5D%0AOR%20GLM%5Btiab%5D%0AOR%20%22linear%20mixed%20model%22%5Btiab%5D%0AOR%20%22mixed%20effects%22%5Btiab%5D%0AOR%20%22mixed-effects%22%5Btiab%5D%0AOR%20%22hierarchical%20model%22%5Btiab%5D%0AOR%20%22random%20effects%22%5Btiab%5D%0AOR%20%22multiple%20comparison%22%5Btiab%5D%0AOR%20%22multiple%20comparisons%22%5Btiab%5D%0AOR%20FDR%5Btiab%5D%0AOR%20%22false%20discovery%20rate%22%5Btiab%5D%0AOR%20%22family-wise%22%5Btiab%5D%0AOR%20%22family%20wise%22%5Btiab%5D%0AOR%20permutation%5Btiab%5D%0AOR%20bootstrap%5Btiab%5D%0AOR%20%22effect%20size%22%5Btiab%5D%0AOR%20%22power%20analysis%22%5Btiab%5D%0AOR%20%22sample%20size%22%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
"general linear model"[tiab]
OR GLM[tiab]
OR "linear mixed model"[tiab]
OR "mixed effects"[tiab]
OR "mixed-effects"[tiab]
OR "hierarchical model"[tiab]
OR "random effects"[tiab]
OR "multiple comparison"[tiab]
OR "multiple comparisons"[tiab]
OR FDR[tiab]
OR "false discovery rate"[tiab]
OR "family-wise"[tiab]
OR "family wise"[tiab]
OR permutation[tiab]
OR bootstrap[tiab]
OR "effect size"[tiab]
OR "power analysis"[tiab]
OR "sample size"[tiab]
))
```

## 06_resting_state_connectivity - Resting-state connectivity

- PubMed count: 3113
- Retrieved: 3113
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0A%22resting%20state%22%5Btiab%5D%0AOR%20%22resting-state%22%5Btiab%5D%0AOR%20%22functional%20connectivity%22%5Btiab%5D%0AOR%20connectivity%5Btiab%5D%0AOR%20coherence%5Btiab%5D%0AOR%20correlation%5Btiab%5D%0AOR%20%22Fisher%20z%22%5Btiab%5D%0AOR%20%22graph%20theory%22%5Btiab%5D%0AOR%20%22graph%20metric%22%5Btiab%5D%0AOR%20%22graph%20metrics%22%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
"resting state"[tiab]
OR "resting-state"[tiab]
OR "functional connectivity"[tiab]
OR connectivity[tiab]
OR coherence[tiab]
OR correlation[tiab]
OR "Fisher z"[tiab]
OR "graph theory"[tiab]
OR "graph metric"[tiab]
OR "graph metrics"[tiab]
))
```

## 07_machine_learning_validation - Machine learning and validation design

- PubMed count: 880
- Retrieved: 880
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0A%22machine%20learning%22%5Btiab%5D%0AOR%20classification%5Btiab%5D%0AOR%20classifier%5Btiab%5D%0AOR%20%22support%20vector%22%5Btiab%5D%0AOR%20SVM%5Btiab%5D%0AOR%20%22random%20forest%22%5Btiab%5D%0AOR%20%22deep%20learning%22%5Btiab%5D%0AOR%20%22neural%20network%22%5Btiab%5D%0AOR%20%22cross-validation%22%5Btiab%5D%0AOR%20%22cross%20validation%22%5Btiab%5D%0AOR%20%22external%20validation%22%5Btiab%5D%0AOR%20leakage%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
"machine learning"[tiab]
OR classification[tiab]
OR classifier[tiab]
OR "support vector"[tiab]
OR SVM[tiab]
OR "random forest"[tiab]
OR "deep learning"[tiab]
OR "neural network"[tiab]
OR "cross-validation"[tiab]
OR "cross validation"[tiab]
OR "external validation"[tiab]
OR leakage[tiab]
))
```

## 08_acquisition_probe_design - Acquisition, probe design, and registration

- PubMed count: 2833
- Retrieved: 2833
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0Aacquisition%5Btiab%5D%0AOR%20%22probe%20design%22%5Btiab%5D%0AOR%20montage%5Btiab%5D%0AOR%20optode%2A%5Btiab%5D%0AOR%20channel%2A%5Btiab%5D%0AOR%20wavelength%2A%5Btiab%5D%0AOR%20%22sampling%20rate%22%5Btiab%5D%0AOR%20%22source-detector%22%5Btiab%5D%0AOR%20%22source%20detector%22%5Btiab%5D%0AOR%20%22source-detector%20distance%22%5Btiab%5D%0AOR%20%2210-20%22%5Btiab%5D%0AOR%20%2210-10%22%5Btiab%5D%0AOR%20%22digitized%20optodes%22%5Btiab%5D%0AOR%20registration%5Btiab%5D%0AOR%20localization%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
acquisition[tiab]
OR "probe design"[tiab]
OR montage[tiab]
OR optode*[tiab]
OR channel*[tiab]
OR wavelength*[tiab]
OR "sampling rate"[tiab]
OR "source-detector"[tiab]
OR "source detector"[tiab]
OR "source-detector distance"[tiab]
OR "10-20"[tiab]
OR "10-10"[tiab]
OR "digitized optodes"[tiab]
OR registration[tiab]
OR localization[tiab]
))
```

## 09_reporting_reproducibility - Reporting and reproducibility

- PubMed count: 465
- Retrieved: 465
- [Open this query in PubMed](https://pubmed.ncbi.nlm.nih.gov/?term=%28%28%0A%22Spectroscopy%2C%20Near-Infrared%22%5BMesh%5D%0AOR%20%22functional%20near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22functional%20near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20fNIRS%5Btiab%5D%0AOR%20fNIRI%5Btiab%5D%0AOR%20%22near-infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22near%20infrared%20spectroscopy%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20imaging%22%5Btiab%5D%0AOR%20%22diffuse%20optical%20tomography%22%5Btiab%5D%0A%29%29%20AND%20%28%28%0Abrain%5Btiab%5D%0AOR%20cerebral%5Btiab%5D%0AOR%20cortical%5Btiab%5D%0AOR%20cortex%5Btiab%5D%0AOR%20neuroimaging%5Btiab%5D%0AOR%20hemodynamic%2A%5Btiab%5D%0AOR%20haemodynamic%2A%5Btiab%5D%0A%29%29%20AND%20%28%28%0Areporting%5Btiab%5D%0AOR%20reproducib%2A%5Btiab%5D%0AOR%20preregistration%5Btiab%5D%0AOR%20pre-registration%5Btiab%5D%0AOR%20%22open%20data%22%5Btiab%5D%0AOR%20%22data%20sharing%22%5Btiab%5D%0AOR%20%22code%20availability%22%5Btiab%5D%0AOR%20software%5Btiab%5D%0AOR%20%22HOMER%22%5Btiab%5D%0AOR%20%22Homer2%22%5Btiab%5D%0AOR%20%22Homer3%22%5Btiab%5D%0AOR%20%22NIRS-SPM%22%5Btiab%5D%0AOR%20%22NIRS%20SPM%22%5Btiab%5D%0AOR%20%22Brain%20AnalyzIR%22%5Btiab%5D%0AOR%20%22MNE-NIRS%22%5Btiab%5D%0A%29%29)

```text
((
"Spectroscopy, Near-Infrared"[Mesh]
OR "functional near-infrared spectroscopy"[tiab]
OR "functional near infrared spectroscopy"[tiab]
OR fNIRS[tiab]
OR fNIRI[tiab]
OR "near-infrared spectroscopy"[tiab]
OR "near infrared spectroscopy"[tiab]
OR "diffuse optical imaging"[tiab]
OR "diffuse optical tomography"[tiab]
)) AND ((
brain[tiab]
OR cerebral[tiab]
OR cortical[tiab]
OR cortex[tiab]
OR neuroimaging[tiab]
OR hemodynamic*[tiab]
OR haemodynamic*[tiab]
)) AND ((
reporting[tiab]
OR reproducib*[tiab]
OR preregistration[tiab]
OR pre-registration[tiab]
OR "open data"[tiab]
OR "data sharing"[tiab]
OR "code availability"[tiab]
OR software[tiab]
OR "HOMER"[tiab]
OR "Homer2"[tiab]
OR "Homer3"[tiab]
OR "NIRS-SPM"[tiab]
OR "NIRS SPM"[tiab]
OR "Brain AnalyzIR"[tiab]
OR "MNE-NIRS"[tiab]
))
```

