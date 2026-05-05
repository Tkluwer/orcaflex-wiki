---
title: "C_CloseExtremeStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CloseExtremeStatistics(TOrcFxAPIHandle ExtremeStatisticsHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CloseExtremeStatistics.htm"
source_hash: "f6ac097c570900b5128461f92cd088400ac7e049.html"
topics: ["results", "extreme-statistics", "close"]
related_functions: ["C_OpenExtremeStatistics.md"]
---
# C_CloseExtremeStatistics

## Signature
```c
void C_CloseExtremeStatistics(
    TOrcFxAPIHandle ExtremeStatisticsHandle,
    int *lpStatus
);
```

## Description
`C_CloseExtremeStatistics` disposes of the resources associated with the handle.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ExtremeStatisticsHandle | TOrcFxAPIHandle | IN | The extreme statistics handle returned by `C_OpenExtremeStatistics`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_OpenExtremeStatistics.md]] -- opens an extreme statistics analysis
