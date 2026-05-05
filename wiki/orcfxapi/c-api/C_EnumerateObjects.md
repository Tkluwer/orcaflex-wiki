---
title: "C_EnumerateObjects"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_EnumerateObjects(TOrcFxAPIHandle ModelHandle, TEnumerateObjectsProc EnumerateObjectsProc, int *lpNumOfObjects, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_EnumerateObjects.htm"
source_hash: "9fb639fd69a5c4d9f5baaee8382235caa98854da.html"
topics: ["general", "enumeration", "objects"]
related_functions: ["EnumerateObjectsProc.md"]
---
# C_EnumerateObjects

## Signature
```c
void C_EnumerateObjects(
    TOrcFxAPIHandle ModelHandle,
    TEnumerateObjectsProc EnumerateObjectsProc,
    int *lpNumOfObjects,
    int *lpStatus
);
```

## Description
`C_EnumerateObjects` is called to obtain a list of all objects in the model. The callback function `EnumerateObjectsProc` is called once for each object in the model and is passed information about that object. If you just wish to find out how many objects there are in the model then pass `NULL` for the `EnumerateObjectsProc` parameter.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| EnumerateObjectsProc | TEnumerateObjectsProc | IN | A callback function to handle enumeration of the model. This callback function is called once for each object in the model. You can pass `NULL` for this parameter if you only want to find out how many objects there are in the model. |
| lpNumOfObjects | int* | OUT | Points to a variable in which the number of objects in the model is returned. The callback function `EnumerateObjectsProc` will be called this many times -- once for each object in the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_EnumerateObjectsW` and the ANSI function name is `C_EnumerateObjectsA`.

## See Also
- [[EnumerateObjectsProc.md]] -- callback function type for enumeration
