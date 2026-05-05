---
title: "C_CreateObject"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateObject(TOrcFxAPIHandle ModelHandle, int ObjectType, TOrcFxAPIHandle *lpObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateObject.htm"
source_hash: "52f7bc0841545da37d7a41f371f61d8e1bea3a80.html"
topics: ["general", "object", "create"]
related_functions: ["C_CreateClone.md", "C_CreateClone2.md", "C_CreateClone3.md", "C_DestroyObject.md", "C_GetObjectType.md"]
---
# C_CreateObject

## Signature
```c
void C_CreateObject(
    TOrcFxAPIHandle ModelHandle,
    int ObjectType,
    TOrcFxAPIHandle *lpObjectHandle,
    int *lpStatus
);
```

## Description
Call `C_CreateObject` to create a new object of the specified type in the specified model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| ObjectType | int | IN | Specifies what type of object to create. This can be one of the object type constants defined in `OrcFxAPI.h`. For example, to create a vessel pass `otVessel` for this parameter. Alternatively the parameter can be the return value of a call to `C_GetObjectType`. |
| lpObjectHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the new object's handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
If you are maintaining a list of objects associated with this model handle, you must update it to include the new object created by this procedure.

## See Also
- [[C_CreateClone.md]] -- creates a clone of an existing object
- [[C_CreateClone2.md]] -- creates a clone in a different model
- [[C_CreateClone3.md]] -- creates multiple clones with dependencies
- [[C_DestroyObject.md]] -- destroys an object
