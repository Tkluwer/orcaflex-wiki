---
title: "C_GetModelThreadCount"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetModelThreadCount(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModelThreadCount.htm"
source_hash: "97ad28a3da37d64ab747ee0e8f4de4bd2985b0b1.html"
topics: [c-api, threading, model]
related_functions: ["C_SetModelThreadCount.md"]
---
# C_GetModelThreadCount

## Signature
```c
int C_GetModelThreadCount(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_GetModelThreadCount` to find out the number of processing threads which OrcFxAPI uses for calculations.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | Can be a model handle, a fatigue handle or a diffraction handle. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of processing threads. |

## See Also
- [[C_SetModelThreadCount.md]] -- sets the number of processing threads
