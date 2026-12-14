# Homer3 Mapping Report

**Total atoms:** 4
**Mapped:** 4
**Unmapped atoms:** 0

## Mapped Steps

| Atom Type | Homer3 Function | Homer3 Parameters |
|-----------|----------------|-------------------|
| optical_density | `hmrR_Intensity2OD` | - |
| tddr_motion | `hmrR_MotionCorrectTD` | - |
| bandpass_filter | `hmrR_BandpassFilt` | lpf=0.2, hpf=0.01, Order=2 |
| beer_lambert_law | `hmrR_OD2Conc` | DPF=[6.0, 6.0] |

## Unmapped Parameters

These fnirs-flow parameters have no canonical Homer3 equivalent and were not exported:

- `bandpass_filter`: `filter_type`

## Warnings

- UNMAPPED_PARAMETERS: bandpass_filter: filter_type (no Homer3 equivalent; values were not exported)
- beer_lambert_law: LOSSY_PARAMETER_MAPPING: scalar ppf expanded to both DPF wavelengths
