---
title: "TComplex"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TComplex.htm"
source_hash: "aa1e4821beca37eb8867727549d49e23e30cdb7e.html"
topics: ["struct", "complex", "frequency-domain"]
related_functions: ["../c-api/C_GetFrequencyDomainResultsProcess.md", "../c-api/C_GetFrequencyDomainResultsFromProcess.md", "../c-api/C_GetFrequencyDomainSpectralDensityGraphFromProcess.md", "../c-api/C_GetFrequencyDomainSpectralResponseGraphFromProcess.md"]
---
# TComplex

## Purpose
This type is used to represent a complex scalar value.

## Members
| Name | Type | Description |
|------|------|-------------|
| Re | double | The real part of the complex number. |
| Im | double | The imaginary part of the complex number. |

## Used By
- [[../c-api/C_GetFrequencyDomainResultsProcess.md|C_GetFrequencyDomainResultsProcess]]
- [[../c-api/C_GetFrequencyDomainResultsFromProcess.md|C_GetFrequencyDomainResultsFromProcess]]
- [[../c-api/C_GetFrequencyDomainSpectralDensityGraphFromProcess.md|C_GetFrequencyDomainSpectralDensityGraphFromProcess]]
- [[../c-api/C_GetFrequencyDomainSpectralResponseGraphFromProcess.md|C_GetFrequencyDomainSpectralResponseGraphFromProcess]]

## Notes
- Used in frequency domain result calculations where complex-valued responses are generated.
