---
title: "C_GetObjectType"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetObjectType(TOrcFxAPIHandle ModelHandle, LPCTSTR lpObjectTypeName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetObjectType.htm"
source_hash: "359ae5345f0fddd5250cd9eef713d0774a580b4a.html"
topics: [c-api, object-type, create-object]
related_functions: ["C_CreateObject.md", "C_GetObjectTypeName.md"]
---
# C_GetObjectType

## Signature
```c
int C_GetObjectType(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpObjectTypeName,
    int *lpStatus
);
```

## Description
Call `C_GetObjectType` to find the `ObjectType` parameter to be used in a call to `C_CreateObject`. This function is the inverse of `C_GetObjectTypeName`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpObjectTypeName | LPCTSTR | IN | Points to a null-terminated string containing the name of the object type. For example this could be `"Line"`, `"Line type"`, `"Winch"` etc. Alternatively if you want to create a variable data set then you should use the name of the variable data set category as displayed on the OrcaFlex variable data form. For example this could be `"Current speed"`, `"Kinematic viscosity"`, `"Bending stiffness"` etc. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The object type which is to be passed to `C_CreateObject`. |

## Notes
The Unicode function name is `C_GetObjectTypeW` and the ANSI function name is `C_GetObjectTypeA`.

## See Also
- [[C_CreateObject.md]] -- creates an object
- [[C_GetObjectTypeName.md]] -- gets the name from an object type (inverse function)
