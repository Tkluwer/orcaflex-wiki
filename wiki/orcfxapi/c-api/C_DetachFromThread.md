---
title: "C_DetachFromThread"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DetachFromThread(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DetachFromThread.htm"
source_hash: "5c8c0fd100dcc7dc0e084b7236f85e03bfba7b19.html"
topics: ["general", "threading", "multithreading"]
related_functions: ["C_AttachToThread.md"]
---
# C_DetachFromThread

## Signature
```c
void C_DetachFromThread(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_DetachFromThread` to detach a model from the calling thread, as a precursor to calling `C_AttachToThread`. `C_DetachFromThread` must be called from the thread which has affinity to the model.

A model can be assigned affinity to a different thread by taking the following steps:

1. Call `C_DetachFromThread` from the thread to which the model currently has affinity.
2. Call `C_AttachToThread` from a different thread, after which the model will have affinity to this thread.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_AttachToThread.md]] -- attaches model to a different thread after detaching
- [[Multithreading.md]] -- thread affinity concepts
