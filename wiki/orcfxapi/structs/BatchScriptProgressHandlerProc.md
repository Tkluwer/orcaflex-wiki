---
title: "BatchScriptProgressHandlerProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/BatchScriptProgressHandlerProc.htm"
source_hash: "c04a56d9359304c5f8e24301c595b794abc01e32.html"
topics: [callback, progress, batch-script]
---
# BatchScriptProgressHandlerProc

## Signature
```c
void __stdcall BatchScriptProgressHandlerProc(
    TOrcFxAPIHandle ModelHandle,
    LPCTSTR lpProgress,
    BOOL *lpCancel
);
```

## Purpose
Application-defined callback function that processes batch script progress notification. Called repeatedly while a batch script is being processed by `C_ProcessBatchScript`.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| ModelHandle | IN | The handle of the model. |
| lpProgress | IN | Points to a null-terminated string giving details of the progress of the batch script. This string can be used to provide user feedback. |
| lpCancel | IN/OUT | Points to a `BOOL` variable which determines whether the operation is cancelled -- set this `BOOL` variable non-zero to abort the operation or leave it unchanged to continue. |

## Notes
- This callback is invoked repeatedly during batch script processing.
- The progress string provides human-readable status information.
- Setting `*lpCancel` to non-zero will abort the batch script operation.

## See Also
- [[C_ProcessBatchScript]]
