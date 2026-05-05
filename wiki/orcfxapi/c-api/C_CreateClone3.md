---
title: "C_CreateClone3"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateClone3(TOrcFxAPIHandle SourceModelHandle, int SourceObjectCount, TOrcFxAPIHandle *lpSourceObjectHandles, TOrcFxAPIHandle DestModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateClone3.htm"
source_hash: "f49ce06856981561d1fb48b74a68c44220522054.html"
topics: ["general", "clone", "object"]
related_functions: ["C_CreateClone.md", "C_CreateClone2.md", "C_CreateObject.md", "C_DestroyObject.md"]
---
# C_CreateClone3

## Signature
```c
void C_CreateClone3(
    TOrcFxAPIHandle SourceModelHandle,
    int SourceObjectCount,
    TOrcFxAPIHandle *lpSourceObjectHandles,
    TOrcFxAPIHandle DestModelHandle,
    int *lpStatus
);
```

## Description
Call `C_CreateClone3` to create new objects that are clones of an existing collection of objects. The newly created cloned objects will have identical data to the source objects. Any dependencies, such as type objects, which are not present in the destination model, will also be cloned.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| SourceModelHandle | TOrcFxAPIHandle | IN | The handle to the model which contains the objects to be cloned. |
| SourceObjectCount | int | IN | The number of objects to be cloned. |
| lpSourceObjectHandles | TOrcFxAPIHandle* | IN | A pointer to an array of length `SourceObjectCount` which contains the handles of the objects to be cloned. |
| DestModelHandle | TOrcFxAPIHandle | IN | The handle to the model in which the newly cloned object is created. If `NULL` is passed then the new object will be created in the same model as the source objects. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
If you are maintaining a list of objects associated with this model handle, you must update it to include the new objects created by this procedure.

## See Also
- [[C_CreateClone.md]] -- creates a single clone in the same model
- [[C_CreateClone2.md]] -- creates a single clone with destination model
- [[C_CreateObject.md]] -- creates a new object
- [[C_DestroyObject.md]] -- destroys an object
