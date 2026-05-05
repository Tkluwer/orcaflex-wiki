---
title: "C_GetObjectTypeName"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetObjectTypeName(TOrcFxAPIHandle ModelHandle, int ObjectType, LPTSTR lpObjectTypeName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetObjectTypeName.htm"
source_hash: "31ccf3ac37666d175efc13328a132d4e65940fab.html"
topics: [c-api, object-type, name]
related_functions: ["C_GetObjectType.md"]
---
# C_GetObjectTypeName

## Signature
```c
int C_GetObjectTypeName(
    TOrcFxAPIHandle ModelHandle,
    int ObjectType,
    LPTSTR lpObjectTypeName,
    int *lpStatus
);
```

## Description
Call `C_GetObjectTypeName` to obtain a textual description of the object type specified by the `ObjectType` parameter. This function is the inverse of `C_GetObjectType`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| ObjectType | int | IN | One of the object type constants defined in `OrcFxAPI.h` (e.g. `otVessel`) or the `ObjectType` member of the `TObjectInfo` structure. |
| lpObjectTypeName | LPTSTR | OUT | Points to a block of memory to receive the object type name string. The block of memory must be large enough for the object type name string. To find out how much memory to allocate call `C_GetObjectTypeName` passing `NULL` as the `lpObjectTypeName` parameter and use the return value to determine how much memory to allocate. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The length of the object type name string. If `lpObjectTypeName` is `NULL`, this value can be used to allocate a properly sized buffer. |

## Notes
The Unicode function name is `C_GetObjectTypeNameW` and the ANSI function name is `C_GetObjectTypeNameA`.

## See Also
- [[C_GetObjectType.md]] -- finds object type from a name string (inverse function)
- [[TObjectInfo.md]] -- structure containing object information
