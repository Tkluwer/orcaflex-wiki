---
title: "C_GetFrequencyDomainSpectralResponseGraphFromProcess"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainSpectralResponseGraphFromProcess(TOrcFxAPIHandle ModelHandle, int ComponentCount, const TComplex *lpProcess, int *lpNumOfGraphPoints, TGraphCurve *lpGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainSpectralResponseGraphFromProcess.htm"
source_hash: "fd30dbcc7fefd306578ced2f8124b3874747422d.html"
topics: [c-api, frequency-domain, spectral-response, graph, process]
related_functions: ["C_GetFrequencyDomainResultsProcess.md", "C_GetFrequencyDomainResultsFromProcess.md", "C_GetFrequencyDomainSpectralDensityGraphFromProcess.md"]
---
# C_GetFrequencyDomainSpectralResponseGraphFromProcess

## Signature
```c
void C_GetFrequencyDomainSpectralResponseGraphFromProcess(
    TOrcFxAPIHandle ModelHandle,
    int ComponentCount,
    const TComplex *lpProcess,
    int *lpNumOfGraphPoints,
    TGraphCurve *lpGraph,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainSpectralResponseGraphFromProcess` to extract spectral response results from a process. The model must use the frequency domain dynamics solution method and be in the simulation complete state.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| ComponentCount | int | IN | The number of components. |
| lpProcess | const TComplex* | IN | The process, an array of complex numbers of length `ComponentCount`. |
| lpNumOfGraphPoints | int* | OUT | Points to a variable in which the total number of graph points is returned. |
| lpGraph | TGraphCurve* | OUT | Points to a structure in which the spectral response graph will be returned. The X values are returned in `lpX` and the Y values in `lpY`. The caller allocates and deallocates this memory. Pass `NULL` to query the required array length via `lpNumOfGraphPoints`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpNumOfGraphPoints` and `lpGraph`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainResultsProcess.md]] -- obtains the raw process data
- [[C_GetFrequencyDomainResultsFromProcess.md]] -- obtains results from a process
- [[C_GetFrequencyDomainSpectralDensityGraphFromProcess.md]] -- extracts spectral density from a process
