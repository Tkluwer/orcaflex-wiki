---
title: "StaticsProgressHandlerProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/StaticsProgressHandlerProc.htm"
source_hash: "9484f7be27b8c4dabb3d8aa715af5aa338c6c66b.html"
topics: [callback, progress, statics]
---
# StaticsProgressHandlerProc

## Signature
```c
void __stdcall StaticsProgressHandlerProc(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpProgress,
    BOOL *lpCancel
);
```

## Purpose
Application-defined callback function that processes statics progress notification. Called repeatedly during the statics calculation -- see `C_CalculateStatics` for more details.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| ModelHandle | IN | The handle of the model. |
| lpProgress | IN | Points to a null-terminated string giving details of the progress of the static calculation. This string can be used to provide user feedback. |
| lpCancel | IN/OUT | Points to a `BOOL` variable which determines whether the operation is cancelled -- set this `BOOL` variable non-zero to abort the operation or leave it unchanged to continue. |

## Notes
- This callback is invoked repeatedly during the statics calculation phase.
- Setting `*lpCancel` to non-zero aborts the statics calculation.

## See Also
- [[C_CalculateStatics]]
- [[C_ProcessBatchScript]]
