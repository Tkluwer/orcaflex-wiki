---
title: "TFrequencyDomainResults"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFrequencyDomainResults.htm"
source_hash: "c6348d7f93f66fc6af37aeb14ca221232d607569.html"
topics: ["struct", "frequency-domain", "results", "spectral"]
related_functions: ["../c-api/C_GetFrequencyDomainResults.md", "../c-api/C_GetFrequencyDomainResultsFromProcess.md"]
---
# TFrequencyDomainResults

## Purpose
The `TFrequencyDomainResults` structure is used to store results associated with a frequency domain calculation. This information is returned from `C_GetFrequencyDomainResults` and `C_GetFrequencyDomainResultsFromProcess`. When a value is not available, `OrcinaNullReal()` is returned.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TFrequencyDomainResults)` before calling the retrieval functions. |
| StaticValue | double | The value of the variable after the static calculation. |
| StdDev | double | The standard deviation of the dynamic process. |
| Amplitude | double | The amplitude of the dynamic process. Only available for deterministic analyses. |
| PhaseLag | double | The phase lag of the dynamic process, measured from the wave elevation at the model's global origin, reported in radians. Only available for deterministic analyses. |
| m0 | double | Spectral moment m0. Only available for stochastic analyses. |
| m1 | double | Spectral moment m1. Only available for stochastic analyses. |
| m2 | double | Spectral moment m2. Only available for stochastic analyses. |
| m3 | double | Spectral moment m3. Only available for stochastic analyses. |
| m4 | double | Spectral moment m4. Only available for stochastic analyses. |
| Tz | double | The mean up-crossing period. Equal to sqrt(m0/m2). Only available for stochastic analyses. |
| Tc | double | The mean crest period. Equal to sqrt(m2/m4). Only available for stochastic analyses. |
| Bandwidth | double | The spectral bandwidth parameter epsilon, calculated as epsilon = sqrt(1 - Tc^2/Tz^2). Only available for stochastic analyses. |

## Used By
- [[../c-api/C_GetFrequencyDomainResults.md|C_GetFrequencyDomainResults]]
- [[../c-api/C_GetFrequencyDomainResultsFromProcess.md|C_GetFrequencyDomainResultsFromProcess]]

## Notes
- Values that are not available (e.g. deterministic-only values in a stochastic analysis) are returned as `OrcinaNullReal()`.
- `Amplitude` and `PhaseLag` are only available for deterministic analyses.
- `m0`-`m4`, `Tz`, `Tc`, and `Bandwidth` are only available for stochastic analyses.
