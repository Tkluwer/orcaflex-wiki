---
title: "C_GetNearestNodeArclength"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetNearestNodeArclength(TOrcFxAPIHandle ObjectHandle, const double TargetArclength, double *lpActualArclength, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNearestNodeArclength.htm"
source_hash: "b3f06aeb68e8aa8e8eb2d7fc70bc578f0cd386af.html"
topics: [c-api, line, node, arclength]
related_functions: ["C_GetNodeArclengths.md"]
---
# C_GetNearestNodeArclength

## Signature
```c
void C_GetNearestNodeArclength(
    TOrcFxAPIHandle ObjectHandle,
    const double TargetArclength,
    double *lpActualArclength,
    int *lpStatus
);
```

## Description
`C_GetNearestNodeArclength` returns the reference arc length of the nearest node to a specified arc length, on a line or turbine blade.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an OrcaFlex line or turbine object. |
| TargetArclength | const double | IN | The specified reference arc length. |
| lpActualArclength | double* | OUT | Points to a `double` in which the reference arc length of the nearest node to `TargetArclength` is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The nearest node arc length is returned via `lpActualArclength`, and status via `lpStatus`. |

## See Also
- [[C_GetNodeArclengths.md]] -- returns arc lengths of all nodes
