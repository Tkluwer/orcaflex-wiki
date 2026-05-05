---
title: "C_SetProgressHandler"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetProgressHandler(TOrcFxAPIHandle ModelHandle, TProgressHandlerProc ProgressHandlerProc, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetProgressHandler.htm"
source_hash: "c2a05083ea014acaed235675fe9b46252afd4e27.html"
topics: [set, handler, progress, callback, model]
related_functions: ["C_SetDiffractionProgressHandler.md", "ProgressHandlerProc.md"]
---
# C_SetProgressHandler

## Signature
```c
void C_SetProgressHandler(
    TOrcFxAPIHandle ModelHandle,
    TProgressHandlerProc ProgressHandlerProc,
    int *lpStatus
);
```

## Description
Call `C_SetProgressHandler` to set up an application defined handler for progress notification. This allows your application to be given notification of the progress of time consuming operations. Progress is notified when you call:

- `C_GetRangeGraph`
- `C_GetRangeGraph2`
- `C_GetRangeGraph3`
- `C_GetRangeGraph4`
- `C_GetSampleTimes`
- `C_GetSpectralResponseGraph`
- `C_GetStaticResult`
- `C_GetStaticResult2`
- `C_GetTimeHistory`
- `C_GetTimeHistory2`
- `C_LoadData`
- `C_LoadSimulation`
- `C_OpenLinkedStatistics`
- `C_OpenLinkedStatistics2`
- `C_ProcessBatchScript`
- `C_SaveData` and `C_SaveSimulation`

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| ProgressHandlerProc | TProgressHandlerProc | IN | A callback function to handle progress notifications. If you do not want to receive progress notification pass `NULL`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[ProgressHandlerProc.md]] -- progress handler callback prototype
- [[C_SetDiffractionProgressHandler.md]] -- diffraction-specific progress handler
