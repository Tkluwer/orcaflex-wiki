---
title: "StringProgressHandlerProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/StringProgressHandlerProc.htm"
source_hash: "cb8733108ce8115485113c0c0551b2699254d904.html"
topics: [callback, progress, string, generic]
---
# StringProgressHandlerProc

## Signature
```c
void __stdcall StringProgressHandlerProc(
    TOrcFxAPIHandle Handle,
    LPCTSTR lpProgress,
    BOOL *lpCancel
);
```

## Purpose
Application-defined callback function that processes string progress notifications. This function is called repeatedly by the OrcFxAPI functions it is passed to, including `C_ProcessBatchScript`, `C_CalculateDiffraction`, `C_CalculateFatigue`, and `C_ExecutePostCalculationActions`.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| Handle | IN | The handle of the object to which progress applies. This can be a handle to a model, a fatigue object, or a diffraction object depending on which function is generating the progress notifications. |
| lpProgress | IN | Points to a null-terminated string giving progress details. This string can be used to provide user feedback. |
| lpCancel | IN/OUT | Points to a `BOOL` variable which determines whether the operation is cancelled -- set this `BOOL` variable non-zero to abort the operation or leave it unchanged to continue. |

## Notes
- Multipurpose progress handler used by several API functions.
- The `Handle` parameter can refer to different object types depending on context (model, fatigue, diffraction).
- Setting `*lpCancel` to non-zero aborts the operation.

## See Also
- [[C_ProcessBatchScript]]
- [[C_CalculateFatigue]]
- [[C_ExecutePostCalculationActions]]
