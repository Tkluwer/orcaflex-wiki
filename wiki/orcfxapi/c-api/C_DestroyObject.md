---
title: "C_DestroyObject"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyObject(TOrcFxAPIHandle ObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyObject.htm"
source_hash: "cf1b9f0579bcaab64bc10d283b2c3edfa9a241ed.html"
topics: ["general", "object", "destroy"]
related_functions: ["C_CreateClone.md", "C_CreateClone2.md", "C_CreateClone3.md", "C_CreateObject.md"]
---
# C_DestroyObject

## Signature
```c
void C_DestroyObject(
    TOrcFxAPIHandle ObjectHandle,
    int *lpStatus
);
```

## Description
Call `C_DestroyObject` to destroy an object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle to the object to be destroyed. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
If you are maintaining a list of objects associated with this model handle then you must update it to remove the object destroyed by this function.

## See Also
- [[C_CreateClone.md]] -- creates a clone of an object
- [[C_CreateClone2.md]] -- creates a clone in a different model
- [[C_CreateClone3.md]] -- creates multiple clones with dependencies
- [[C_CreateObject.md]] -- creates a new object
