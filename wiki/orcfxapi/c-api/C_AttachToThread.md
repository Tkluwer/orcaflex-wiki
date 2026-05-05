---
title: "C_AttachToThread"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_AttachToThread(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_AttachToThread.htm"
source_hash: "8a7df09b98096f1e54d5fd1b85505070bafe6214.html"
topics: ["general", "threading", "multithreading"]
related_functions: ["C_DetachFromThread.md"]
---
# C_AttachToThread

## Signature
```c
void C_AttachToThread(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_AttachToThread` to assign thread affinity for a model to the calling thread. This function can only be called after first calling `C_DetachFromThread`.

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
- [[C_DetachFromThread.md]] -- detaches model from current thread before re-attaching
- [[Multithreading.md]] -- thread affinity concepts
