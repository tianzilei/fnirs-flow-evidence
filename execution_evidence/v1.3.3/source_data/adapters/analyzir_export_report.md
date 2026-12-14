# AnalyzIR Export Report

**Total atoms:** 4
**Mapped:** 4
**Unmapped:** 0

## Mapped Steps

| Atom Type | AnalyzIR Function | Parameters |
|-----------|-------------------|------------|
| optical_density | `hmrR_Intensity2OD` | - |
| tddr_motion | `hmrR_MotionCorrectTD` | method=tddr |
| bandpass_filter | `hmrR_BandpassFilt` | h_freq=0.2, l_freq=0.01, filter_type=bandpass |
| beer_lambert_law | `hmrR_OD2Conc` | ppf=6 |
