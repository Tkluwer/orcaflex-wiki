---
title: "C_GetObjectExtraFieldRequired"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetObjectExtraFieldRequired(TOrcFxAPIHandle ObjectHandle, int VarID, int Field, BOOL *lpRequired, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetObjectExtraFieldRequired.htm"
source_hash: "33d96809cb4830121419737ae9278ba611e14231.html"
topics: [c-api, results, object-extra]
related_functions: ["C_GetLineResultPoints.md", "C_GetRequiredObjectExtraFields.md", "C_GetVarID.md"]
---
# C_GetObjectExtraFieldRequired

## Signature
```c
void C_GetObjectExtraFieldRequired(
    TOrcFxAPIHandle ObjectHandle,
    int VarID,
    int Field,
    BOOL *lpRequired,
    int *lpStatus
);
```

## Description
Call `C_GetObjectExtraFieldRequired` to determine whether a specified results variable requires a particular object extra field.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| VarID | int | IN | Specifies the OrcaFlex results variable. Call `C_GetVarID` to obtain a `VarID` from a variable name. |
| Field | int | IN | Specifies the object extra field. Can be one of: `oefEnvironmentPos` (1), `oefLinePoint` (2), `oefRadialPos` (3), `oefTheta` (4), `oefWingName` (5), `oefClearanceLineName` (6), `oefWinchConnectionPoint` (7), `oefRigidBodyPos` (8), `oefExternalResultText` (9), `oefDisturbanceVesselName` (10), `oefSupportIndex` (11), `oefSupportedLineName` (12), `oefBladeIndex` (13), `oefElementIndex` (14), `oefSeaSurfaceScalingFactor` (15). |
| lpRequired | BOOL* | OUT | Points to a boolean variable in which the function's result is stored. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Whether the field is required is returned via `lpRequired`, and status via `lpStatus`. |

## See Also
- [[C_GetLineResultPoints.md]] -- gets how results are reported along a line
- [[C_GetRequiredObjectExtraFields.md]] -- gets all required object extra fields
- [[C_GetVarID.md]] -- obtains a VarID from a variable name
