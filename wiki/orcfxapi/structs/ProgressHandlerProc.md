---
title: "ProgressHandlerProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/ProgressHandlerProc.htm"
source_hash: "770fb76f4cf4a77053fb1cdf4dd72a78f1da46a6.html"
topics: [callback, progress, generic]
---
# ProgressHandlerProc

## Signature
```c
void __stdcall ProgressHandlerProc(
    TOrcFxAPIHandle ModelHandle,
    int Progress,
    BOOL *lpCancel
);
```

## Purpose
Application-defined callback function that processes progress notification. Called repeatedly during time-consuming operations -- see `C_SetProgressHandler` for more details.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| ModelHandle | IN | The handle of the model. |
| Progress | IN | A number representing how much of the operation is complete. 0 = operation just begun; 1 to 100 = percentage progress; -1 = operation finished. |
| lpCancel | IN/OUT | Points to a `BOOL` variable which determines whether the operation is cancelled -- set this `BOOL` variable non-zero to abort the operation. |

## Notes
- Generic progress handler for various time-consuming operations.
- The `Progress` parameter uses 0-100 for percentage, -1 for completion.
- Setting `*lpCancel` to non-zero aborts the operation.

## See Also
- [[C_SetProgressHandler]]
