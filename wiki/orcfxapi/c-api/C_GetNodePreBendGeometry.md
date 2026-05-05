---
title: "C_GetNodePreBendGeometry"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetNodePreBendGeometry(TOrcFxAPIHandle ObjectHandle, TNodePreBendGeometry *lpNodePreBendGeometry, int *lpNodeCount, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNodePreBendGeometry.htm"
source_hash: "113b1500711094ce1a15a7c9d1c862332970660b.html"
topics: [c-api, line, pre-bend, geometry, node]
related_functions: []
---
# C_GetNodePreBendGeometry

## Signature
```c
void C_GetNodePreBendGeometry(
    TOrcFxAPIHandle ObjectHandle,
    TNodePreBendGeometry *lpNodePreBendGeometry,
    int *lpNodeCount,
    int *lpStatus
);
```

## Description
`C_GetNodePreBendGeometry` returns an array containing the node positions and orientations of the line, assuming that it adopts its unstressed position as determined by the pre-bend data.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an OrcaFlex line. |
| lpNodePreBendGeometry | TNodePreBendGeometry* | OUT | Points to an array of length at least N, where N is the number of nodes in the line. The array is populated with `TNodePreBendGeometry` describing the geometry of each node. A value of `NULL` can be passed. |
| lpNodeCount | int* | OUT | Points to an integer in which the number of nodes in the line is returned. A value of `NULL` can be passed. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Geometry is returned via `lpNodePreBendGeometry`, the count via `lpNodeCount`, and status via `lpStatus`. |

## Notes
This function typically needs to be called twice. The first time, pass `NULL` to `lpNodePreBendGeometry` and read the node count from the `lpNodeCount` parameter. Then allocate an array large enough to hold the node pre-bend geometry, and pass the address of that array in the second call to the function.

## See Also
- [[TNodePreBendGeometry.md]] -- structure describing pre-bend geometry of a node
