---
title: "C_GetRequiredObjectExtraFields"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRequiredObjectExtraFields(TOrcFxAPIHandle ObjectHandle, int VarID, int *lpFields, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRequiredObjectExtraFields.htm"
source_hash: "503c3dd0709edbd0ab4ec74994b5a8232bb624b8.html"
topics: [c-api, results, object-extra]
related_functions: ["C_GetObjectExtraFieldRequired.md", "C_GetLineResultPoints.md", "C_GetVarID.md"]
---
# C_GetRequiredObjectExtraFields

## Signature
```c
void C_GetRequiredObjectExtraFields(
    TOrcFxAPIHandle ObjectHandle,
    int VarID,
    int *lpFields,
    int *lpStatus
);
```

## Description
Call `C_GetRequiredObjectExtraFields` to determine which object extra fields are required for a specified results variable.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| VarID | int | IN | Specifies the OrcaFlex results variable. Call [[C_GetVarID.md]] to obtain a `VarID` from a variable name. |
| lpFields | int* | OUT | Points to a variable in which the function's result is stored. This value is a bitset of the object extra field identifiers used by the `Field` parameter of [[C_GetObjectExtraFieldRequired.md]]. Use bitwise operators to test for membership of the set. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The required fields bitset is returned via `lpFields`, and status via `lpStatus`. |

## Remarks
The `lpFields` value is a bitset of the object extra field identifiers. Use bitwise operators to test for membership. For example:

```c
int Fields;
C_GetRequiredObjectExtraFields(Handle, VarID, &Fields, &Status);
if (Status != stOK)
    /* handle error */
if (Fields & 1 << oefRigidBodyPos)
    /* rigid body position field is required */
```

## Notes
The Unicode function name is `C_GetRequiredObjectExtraFieldsW` and the ANSI function name is `C_GetRequiredObjectExtraFieldsA`.

## See Also
- [[C_GetLineResultPoints.md]] -- gets result points configuration for a line
- [[C_GetObjectExtraFieldRequired.md]] -- queries whether a specific object extra field is needed
