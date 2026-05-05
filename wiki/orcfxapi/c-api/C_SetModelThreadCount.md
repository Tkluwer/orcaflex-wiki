---
title: "C_SetModelThreadCount"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetModelThreadCount(TOrcFxAPIHandle ModelHandle, int ThreadCount, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetModelThreadCount.htm"
source_hash: "c7200618c222495f1489fc447fb0cba60409ace1.html"
topics: [set, thread-count, performance, parallel, calculation]
related_functions: ["C_GetModelThreadCount.md"]
---
# C_SetModelThreadCount

## Signature
```c
void C_SetModelThreadCount(
    TOrcFxAPIHandle ModelHandle,
    int ThreadCount,
    int *lpStatus
);
```

## Description
Call `C_SetModelThreadCount` to set the number of processing threads which OrcFxAPI uses for calculations.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | Can be a model handle, a fatigue handle or a diffraction handle. |
| ThreadCount | int | IN | The number of processing threads. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetModelThreadCount.md]] -- get current thread count
