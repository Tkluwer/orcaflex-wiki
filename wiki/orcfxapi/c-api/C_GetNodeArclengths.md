---
title: "C_GetNodeArclengths"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetNodeArclengths(TOrcFxAPIHandle ObjectHandle, double *lpNodeArclengths, int *lpNodeCount, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNodeArclengths.htm"
source_hash: "79a061738bb60ff2a3a74cf777e81eafe5391ca0.html"
topics: [c-api, line, node, arclength]
related_functions: ["C_GetNearestNodeArclength.md"]
---
# C_GetNodeArclengths

## Signature
```c
void C_GetNodeArclengths(
    TOrcFxAPIHandle ObjectHandle,
    double *lpNodeArclengths,
    int *lpNodeCount,
    int *lpStatus
);
```

## Description
`C_GetNodeArclengths` returns an array containing the reference arc length of each node on a line or turbine blade.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an OrcaFlex line or turbine object. |
| lpNodeArclengths | double* | OUT | Points to an array of length at least N, where N is the number of nodes in the line or turbine blade. The array is populated with the arclengths of each node. A value of `NULL` can be passed, in which case this argument is not used. |
| lpNodeCount | int* | OUT | Points to a variable in which the number of nodes in the line or turbine blade is returned. A value of `NULL` can be passed, in which case this argument is not used. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Arclengths are returned via `lpNodeArclengths`, the count via `lpNodeCount`, and status via `lpStatus`. |

## Notes
This function typically needs to be called twice. The first time, pass `NULL` to `lpNodeArclengths` and read the node count from the `lpNodeCount` parameter. Then allocate an array large enough to hold the arclengths, and pass the address of that array in the second call to the function.

## See Also
- [[C_GetNearestNodeArclength.md]] -- gets the arc length of the nearest node
