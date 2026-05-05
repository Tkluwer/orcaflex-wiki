---
title: "C_GetObjectTypeFromHandle"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetObjectTypeFromHandle(TOrcFxAPIHandle ObjectHandle, int *lpObjectType, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetObjectTypeFromHandle.htm"
source_hash: "db463b8e6ce8078d3b19e24eb1648529fd1afebc.html"
topics: [c-api, object-type, handle]
related_functions: ["C_GetObjectType.md", "C_GetObjectTypeName.md"]
---
# C_GetObjectTypeFromHandle

## Signature
```c
int C_GetObjectTypeFromHandle(
    TOrcFxAPIHandle ObjectHandle,
    int *lpObjectType,
    int *lpStatus
);
```

## Description
Call `C_GetObjectTypeFromHandle` to find the object type of an existing object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpObjectType | int* | OUT | Points to an integer variable in which the object type is returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | Returns the function status. The object type is returned via the `lpObjectType` parameter. |

## See Also
- [[C_GetObjectType.md]] -- finds object type from a name string
- [[C_GetObjectTypeName.md]] -- gets the name from an object type
