---
title: "C_GetFrequencyDomainSpectralDensityGraphFromProcess"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainSpectralDensityGraphFromProcess(TOrcFxAPIHandle ModelHandle, int ComponentCount, const TComplex *lpProcess, int *lpNumOfGraphPoints, TGraphCurve *lpGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainSpectralDensityGraphFromProcess.htm"
source_hash: "ae9d63ef90297d44a09d0d6ef9f03ee5651d80e0.html"
topics: [c-api, frequency-domain, spectral-density, graph, process]
related_functions: ["C_GetFrequencyDomainSpectralDensityGraph.md", "C_GetFrequencyDomainResultsProcess.md", "C_GetFrequencyDomainResultsFromProcess.md", "C_GetFrequencyDomainSpectralResponseGraphFromProcess.md"]
---
# C_GetFrequencyDomainSpectralDensityGraphFromProcess

## Signature
```c
void C_GetFrequencyDomainSpectralDensityGraphFromProcess(
    TOrcFxAPIHandle ModelHandle,
    int ComponentCount,
    const TComplex *lpProcess,
    int *lpNumOfGraphPoints,
    TGraphCurve *lpGraph,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainSpectralDensityGraphFromProcess` to extract spectral density results from a process. The model must use the frequency domain dynamics solution method and be in the simulation complete state.

Following a solve at low-frequency, combined linearisation solution frequencies, the component count is used to determine if the prevailing solve type is wave frequency or low frequency.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| ComponentCount | int | IN | The number of components. |
| lpProcess | const TComplex* | IN | The process, an array of complex numbers of length `ComponentCount`. |
| lpNumOfGraphPoints | int* | OUT | Points to a variable in which the total number of graph points is returned. |
| lpGraph | TGraphCurve* | OUT | Points to a structure in which the spectral density graph will be returned. The X values are returned in `lpX` and the Y values in `lpY`. The caller allocates and deallocates this memory. Pass `NULL` to query the required array length via `lpNumOfGraphPoints`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpNumOfGraphPoints` and `lpGraph`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainSpectralDensityGraph.md]] -- extracts spectral density directly
- [[C_GetFrequencyDomainResultsProcess.md]] -- obtains the raw process data
- [[C_GetFrequencyDomainResultsFromProcess.md]] -- obtains results from a process
- [[C_GetFrequencyDomainSpectralResponseGraphFromProcess.md]] -- extracts spectral response from a process
