---
title: "C_GetSpectralResponseGraph"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetSpectralResponseGraph(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, int VarID, int *lpNumOfGraphPoints, TGraphCurve *lpGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSpectralResponseGraph.htm"
source_hash: "7245e5b2c7f30ccf8b5b892fe648ceeccdf6c22f.html"
topics: [c-api, results, spectral-response]
related_functions: ["C_GetVarID.md", "TGraphCurve.md", "TObjectExtra2.md"]
---
# C_GetSpectralResponseGraph

## Signature
```c
void C_GetSpectralResponseGraph(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    int VarID,
    int *lpNumOfGraphPoints,
    TGraphCurve *lpGraph,
    int *lpStatus
);
```

## Description
Call `C_GetSpectralResponseGraph` to extract spectral response results.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want spectral response results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. Call [[C_GetVarID.md]] to obtain a `VarID` from a variable name. |
| lpNumOfGraphPoints | int* | OUT | Points to a variable in which the total number of graph points is returned. |
| lpGraph | TGraphCurve* | OUT | Points to a structure in which the spectral response graph will be returned. The X values for the curve are returned in the block of memory pointed to by the `lpX` member. Similarly the Y values for the curve are returned in `lpY`. It is the caller's responsibility to allocate (and deallocate) the memory pointed to by `lpX` and `lpY`. To find out how much memory to allocate call `C_GetSpectralResponseGraph` passing `NULL` as the `lpGraph` parameter and use the value returned in `lpNumOfGraphPoints` to determine how much memory to allocate. Both `lpX` and `lpY` must point to arrays of length `*lpNumOfGraphPoints`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The spectral response graph is returned via `lpGraph`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetSpectralResponseGraphW` and the ANSI function name is `C_GetSpectralResponseGraphA`.
- This function uses a two-call pattern: call first with `lpGraph = NULL` to get `lpNumOfGraphPoints`, then allocate memory and call again with the allocated `TGraphCurve` structure.

## See Also
- [[TObjectExtra2.md]] -- structure specifying additional object information
- [[TGraphCurve.md]] -- graph curve structure
- [[C_GetVarID.md]] -- gets a variable ID from a name
