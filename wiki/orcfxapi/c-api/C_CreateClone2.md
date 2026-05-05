---
title: "C_CreateClone2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateClone2(TOrcFxAPIHandle SourceObjectHandle, TOrcFxAPIHandle DestModelHandle, TOrcFxAPIHandle *lpClonedObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateClone2.htm"
source_hash: "259dd7558fa95e33661d02ae438f1345f96e73e0.html"
topics: ["general", "clone", "object"]
related_functions: ["C_CreateClone.md", "C_CreateClone3.md", "C_CreateObject.md", "C_DestroyObject.md"]
---
# C_CreateClone2

## Signature
```c
void C_CreateClone2(
    TOrcFxAPIHandle SourceObjectHandle,
    TOrcFxAPIHandle DestModelHandle,
    TOrcFxAPIHandle *lpClonedObjectHandle,
    int *lpStatus
);
```

## Description
Call `C_CreateClone2` to create a new object that is a clone of another source object. The newly created cloned object will have identical data to the source object.

If you need to clone multiple objects, or browser groups, use `C_CreateClone3` which also clones any dependencies such as type objects.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| SourceObjectHandle | TOrcFxAPIHandle | IN | The handle to the object to be cloned. |
| DestModelHandle | TOrcFxAPIHandle | IN | The handle to the model in which the newly cloned object is created. If `NULL` is passed then the new object will be created in the same model as the source object. |
| lpClonedObjectHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the new cloned object's handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
If you are maintaining a list of objects associated with this model handle, you must update it to include the new object created by this procedure.

## See Also
- [[C_CreateClone.md]] -- creates a clone in the same model as the source
- [[C_CreateClone3.md]] -- creates multiple clones with dependency handling
- [[C_CreateObject.md]] -- creates a new object
- [[C_DestroyObject.md]] -- destroys an object
