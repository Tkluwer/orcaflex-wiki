---
title: "CorrectExternalFileReferencesProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/CorrectExternalFileReferencesProc.htm"
source_hash: "843824acbed4a7651f9a6c96a86fd6e05a78860b.html"
topics: [callback, external-file-references, load]
---
# CorrectExternalFileReferencesProc

## Signature
```c
void __stdcall CorrectExternalFileReferencesProc(
    TOrcFxAPIHandle ModelHandle
);
```

## Purpose
Application-defined callback function that is called during `C_LoadSimulation` to give the application an opportunity to correct any out-of-date external file references. See `C_SetCorrectExternalFileReferencesHandler` for more details.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| ModelHandle | IN | The handle of the model. |

## Notes
- This callback is invoked during model loading when external file references need correction.
- Register this callback via `C_SetCorrectExternalFileReferencesHandler`.

## See Also
- [[C_SetCorrectExternalFileReferencesHandler]]
