---
title: "C_FinaliseLibrary"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_FinaliseLibrary(int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_FinaliseLibrary.htm"
source_hash: "bb8710afc8ec2edcb6cc000cb6e771dff8f96a1b.html"
topics: ["general", "library", "finalise"]
related_functions: []
---
# C_FinaliseLibrary

## Signature
```c
void C_FinaliseLibrary(
    int *lpStatus
);
```

## Description
Call `C_FinaliseLibrary` to finalise internal state of the library.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
- This function should be called before the library is unloaded. However, it is not necessary to call this function if the library is being unloaded because the process is terminating.
- You must not call this function while inside a `DllMain` function.
- After this function has been called, you must not make any further calls to the library.
