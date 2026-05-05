---
title: "C_GetNodeSeabedFrictionTargetPositions"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetNodeSeabedFrictionTargetPositions(TOrcFxAPIHandle ObjectHandle, TVector *lpNodeTargetPositions, int *lpNodeCount, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNodeSeabedFrictionTargetPositions.htm"
source_hash: "b0346aa17282ac02dd41c1c629ada6b3e028c9b7.html"
topics: [c-api, line, seabed, friction, node]
related_functions: []
---
# C_GetNodeSeabedFrictionTargetPositions

## Signature
```c
void C_GetNodeSeabedFrictionTargetPositions(
    TOrcFxAPIHandle ObjectHandle,
    TVector *lpNodeTargetPositions,
    int *lpNodeCount,
    int *lpStatus
);
```

## Description
`C_GetNodeSeabedFrictionTargetPositions` returns an array containing the seabed friction target positions of an OrcaFlex line object. The model must have performed a calculation before this function can be called.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the line. |
| lpNodeTargetPositions | TVector* | OUT | Points to an array of length at least N, where N is the number of nodes in the line. The array is populated with the seabed friction target positions of each node. A value of `NULL` can be passed, in which case this argument is not used. |
| lpNodeCount | int* | OUT | Points to a variable in which the number of nodes in the line is returned. A value of `NULL` can be passed, in which case this argument is not used. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Target positions are returned via `lpNodeTargetPositions`, the count via `lpNodeCount`, and status via `lpStatus`. |

## Notes
This function typically needs to be called twice. The first time, pass `NULL` to `lpNodeTargetPositions` and read the node count from the `lpNodeCount` parameter. Then allocate an array large enough to hold the target positions, and pass the address of that array in the second call to the function.

## See Also
- [[TVector,TMatrix.md|TVector]] -- structure representing a 3D vector
