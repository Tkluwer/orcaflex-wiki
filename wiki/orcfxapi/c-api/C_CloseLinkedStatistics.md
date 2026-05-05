---
title: "C_CloseLinkedStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CloseLinkedStatistics(TOrcFxAPIHandle StatisticsHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CloseLinkedStatistics.htm"
source_hash: "b09ad2c83db40289fda4dae7dbb11771ae05fd57.html"
topics: ["results", "linked-statistics", "close"]
related_functions: ["C_CalculateLinkedStatisticsTimeSeriesStatistics.md", "C_OpenLinkedStatistics2.md", "C_QueryLinkedStatistics.md"]
---
# C_CloseLinkedStatistics

## Signature
```c
void C_CloseLinkedStatistics(
    TOrcFxAPIHandle StatisticsHandle,
    int *lpStatus
);
```

## Description
`C_CloseLinkedStatistics` frees the internal memory that was created by a successful call to `C_OpenLinkedStatistics2`. When you have finished calling `C_QueryLinkedStatistics` and `C_CalculateLinkedStatisticsTimeSeriesStatistics` you should call this procedure. If the original call to `C_OpenLinkedStatistics2` failed and returned an error in the `lpStatus` parameter then this procedure should not be called. After a successful call to `C_CloseLinkedStatistics` the specified `StatisticsHandle` is no longer valid.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| StatisticsHandle | TOrcFxAPIHandle | IN | Handle to the linked statistics information which was created by the call to `C_OpenLinkedStatistics2`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CalculateLinkedStatisticsTimeSeriesStatistics.md]] -- calculates linked statistics summary statistics
- [[C_OpenLinkedStatistics2.md]] -- opens a linked statistics analysis
- [[C_QueryLinkedStatistics.md]] -- queries linked statistics data
