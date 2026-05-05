---
title: "C_GetLineResultPoints"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetLineResultPoints(TOrcFxAPIHandle ObjectHandle, int VarID, int *lpLineResultPoints, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetLineResultPoints.htm"
source_hash: "8264c92a312b0d5752b702f8eeaf03191932178b.html"
topics: [c-api, line, results, result-points]
related_functions: ["C_GetVarID.md", "C_GetObjectExtraFieldRequired.md", "C_GetRequiredObjectExtraFields.md"]
---
# C_GetLineResultPoints

## Signature
```c
void C_GetLineResultPoints(
    TOrcFxAPIHandle ObjectHandle,
    int VarID,
    int *lpLineResultPoints,
    int *lpStatus
);
```

## Description
Call `C_GetLineResultPoints` to find out at which points results are reported along a line, a turbine blade or a Morison element.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| VarID | int | IN | Specifies the OrcaFlex results variable. Call `C_GetVarID` to obtain a `VarID` from a variable name. |
| lpLineResultPoints | int* | OUT | Points to a variable in which the requested value will be returned. Can be one of the following: `lrpNone` (1), `lrpWholeLine` (2), `lrpNodes` (3), `lrpMidSegments` (4), `lrpMidSegmentsAndEnds` (5), `lrpEnds` (6). |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The result points value is returned via `lpLineResultPoints`, and status via `lpStatus`. |

## See Also
- [[C_GetVarID.md]] -- obtains a VarID from a variable name
- [[C_GetObjectExtraFieldRequired.md]] -- determines if an object extra field is required
- [[C_GetRequiredObjectExtraFields.md]] -- gets the required object extra fields
