---
title: "C_SetDiffractionProgressHandler"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetDiffractionProgressHandler(TOrcFxAPIHandle DiffractionHandle, TProgressHandlerProc ProgressHandlerProc, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetDiffractionProgressHandler.htm"
source_hash: "0c6e53ffea7fab71a988c9ed462bcdfe31cb7750.html"
topics: [set, handler, diffraction, progress, callback, orcawave]
related_functions: ["C_SetProgressHandler.md", "ProgressHandlerProc.md", "C_CreateDiffraction.md"]
---
# C_SetDiffractionProgressHandler

## Signature
```c
void C_SetDiffractionProgressHandler(
    TOrcFxAPIHandle DiffractionHandle,
    TProgressHandlerProc ProgressHandlerProc,
    int *lpStatus
);
```

## Description
Call `C_SetDiffractionProgressHandler` to set up an application defined handler for progress notification. This allows your application to be given notification of the progress of time consuming operations. Progress is notified when you call `C_LoadDiffractionData`, `C_LoadDiffractionDataMem`, `C_LoadDiffractionResults`, `C_LoadDiffractionResultsMem`, `C_SaveDiffractionData`, `C_SaveDiffractionDataMem`, `C_SaveDiffractionResults` and `C_SaveDiffractionResultsMem`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| ProgressHandlerProc | TProgressHandlerProc | IN | A callback function to handle progress notifications. If you do not want to receive progress notification pass `NULL`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[ProgressHandlerProc.md]] -- progress handler callback prototype
- [[C_SetProgressHandler.md]] -- model progress handler
- [[C_CreateDiffraction.md]] -- create a diffraction object
