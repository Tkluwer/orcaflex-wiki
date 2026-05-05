---
title: "EnumerateObjectsProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/EnumerateObjectsProc.htm"
source_hash: "c3c3eadc4da144e4bd882d811673fe7e575f1c46.html"
topics: [callback, enumeration, objects]
---
# EnumerateObjectsProc

## Signature
```c
void __stdcall EnumerateObjectsProc(
    TOrcFxAPIHandle ModelHandle,
    const TObjectInfo *lpObjectInfo
);
```

## Purpose
Application-defined callback function that processes object data from the `C_EnumerateObjects` function. After `C_EnumerateObjects` has been called, `EnumerateObjectsProc` is called once for each object in the model.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| ModelHandle | IN | The handle of the model. |
| lpObjectInfo | IN | Points to a `TObjectInfo` structure which contains information about the object (handle, type, and name). |

## Notes
- Called once per object in the model.
- The `TObjectInfo` structure provides the object handle, type, and name.
- Handle the data within the callback; the memory pointed to by `lpObjectInfo` is only valid during the call.

## See Also
- [[TObjectInfo]]
- [[C_EnumerateObjects]]
