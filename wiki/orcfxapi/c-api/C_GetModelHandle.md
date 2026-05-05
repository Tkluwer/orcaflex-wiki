---
title: "C_GetModelHandle"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModelHandle(TOrcFxAPIHandle ObjectHandle, TOrcFxAPIHandle *lpModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModelHandle.htm"
source_hash: "b7d00dfa3f3a82eb496e340b4138115fb8bb18a3.html"
topics: [c-api, model, handle]
related_functions: ["C_CreateModel.md", "C_CreateObject.md", "C_EnumerateObjects.md", "C_ObjectCalled.md"]
---
# C_GetModelHandle

## Signature
```c
void C_GetModelHandle(
    TOrcFxAPIHandle ObjectHandle,
    TOrcFxAPIHandle *lpModelHandle,
    int *lpStatus
);
```

## Description
Call `C_GetModelHandle` to return a handle to the model which owns a particular object.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an object. This will have been obtained from a call to either `C_CreateObject`, `C_EnumerateObjects` or `C_ObjectCalled`. |
| lpModelHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the model handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The model handle is returned via `lpModelHandle`, and status via `lpStatus`. |

## See Also
- [[C_CreateModel.md]] -- creates a model
- [[C_CreateObject.md]] -- creates an object
- [[C_EnumerateObjects.md]] -- enumerates objects in a model
- [[C_ObjectCalled.md]] -- finds an object by name
