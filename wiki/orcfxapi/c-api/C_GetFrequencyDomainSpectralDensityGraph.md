---
title: "C_GetFrequencyDomainSpectralDensityGraph"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainSpectralDensityGraph(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, int VarID, int *lpNumOfGraphPoints, TGraphCurve *lpGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainSpectralDensityGraph.htm"
source_hash: "77260500ac71ba7ddd235353e9c2744435acdd83.html"
topics: [c-api, frequency-domain, spectral-density, graph]
related_functions: ["C_GetFrequencyDomainSpectralDensityGraphFromProcess.md", "C_GetVarID.md"]
---
# C_GetFrequencyDomainSpectralDensityGraph

## Signature
```c
void C_GetFrequencyDomainSpectralDensityGraph(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    int VarID,
    int *lpNumOfGraphPoints,
    TGraphCurve *lpGraph,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainSpectralDensityGraph` to extract spectral density results.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want spectral density results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. Call `C_GetVarID` to obtain a `VarID` from a variable name. |
| lpNumOfGraphPoints | int* | OUT | Points to a variable in which the total number of graph points is returned. |
| lpGraph | TGraphCurve* | OUT | Points to a structure in which the spectral density graph will be returned. The X values for the curve are returned in the block of memory pointed to by the `lpX` member and the Y values in `lpY`. It is the caller's responsibility to allocate (and deallocate) the memory pointed to by `lpX` and `lpY`. To find out how much memory to allocate call `C_GetFrequencyDomainSpectralDensityGraph` passing `NULL` as the `lpGraph` parameter and use the value returned in `lpNumOfGraphPoints` to determine how much memory to allocate. Both `lpX` and `lpY` must point to arrays of length `*lpNumOfGraphPoints`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpNumOfGraphPoints` and `lpGraph`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetFrequencyDomainSpectralDensityGraphW` and the ANSI function name is `C_GetFrequencyDomainSpectralDensityGraphA`.

## See Also
- [[C_GetFrequencyDomainSpectralDensityGraphFromProcess.md]] -- extracts spectral density from a process
- [[C_GetVarID.md]] -- obtains a VarID from a variable name
- [[TGraphCurve.md]] -- structure containing graph curve data
- [[TObjectExtra2.md]] -- structure specifying additional object information
