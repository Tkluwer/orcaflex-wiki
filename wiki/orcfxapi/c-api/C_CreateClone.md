---
title: "C_CreateClone"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateClone(TOrcFxAPIHandle SourceObjectHandle, TOrcFxAPIHandle *lpClonedObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateClone.htm"
source_hash: "51fd6c7969a3549fd083f9819185e561da3f39e0.html"
topics: ["general", "clone", "object"]
related_functions: ["C_CreateClone2.md", "C_CreateClone3.md", "C_CreateObject.md", "C_DestroyObject.md"]
---
# C_CreateClone

## Signature
```c
void C_CreateClone(
    TOrcFxAPIHandle SourceObjectHandle,
    TOrcFxAPIHandle *lpClonedObjectHandle,
    int *lpStatus
);
```

## Description
Call `C_CreateClone` to create a new object that is a clone of another source object. The newly created cloned object will have identical data to the source object.

The newly created object is created in the same model as the source object. If you wish to create the new object in a different model, use `C_CreateClone2` instead.

If you need to clone multiple objects, or browser groups, use `C_CreateClone3` which also clones any dependencies such as type objects.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| SourceObjectHandle | TOrcFxAPIHandle | IN | The handle to the object to be cloned. |
| lpClonedObjectHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the new cloned object's handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
If you are maintaining a list of objects associated with this model handle, you must update it to include the new object created by this procedure.

## See Also
- [[C_CreateClone2.md]] -- creates a clone in a specified destination model
- [[C_CreateClone3.md]] -- creates multiple clones with dependency handling
- [[C_CreateObject.md]] -- creates a new object
- [[C_DestroyObject.md]] -- destroys an object
