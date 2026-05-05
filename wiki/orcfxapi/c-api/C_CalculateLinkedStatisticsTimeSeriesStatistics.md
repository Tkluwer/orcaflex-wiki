---
title: "C_CalculateLinkedStatisticsTimeSeriesStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CalculateLinkedStatisticsTimeSeriesStatistics(TOrcFxAPIHandle StatisticsHandle, int VarID, TTimeSeriesStatistics *lpStatistics, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CalculateLinkedStatisticsTimeSeriesStatistics.htm"
source_hash: "f2bb4db967fd9b9f6e604af62ccb830ed4e9c0d4.html"
topics: ["results", "linked-statistics", "time-series", "statistics"]
related_functions: ["C_OpenLinkedStatistics2.md", "C_CloseLinkedStatistics.md", "C_QueryLinkedStatistics.md"]
---
# C_CalculateLinkedStatisticsTimeSeriesStatistics

## Signature
```c
void C_CalculateLinkedStatisticsTimeSeriesStatistics(
    TOrcFxAPIHandle StatisticsHandle,
    int VarID,
    TTimeSeriesStatistics *lpStatistics,
    int *lpStatus
);
```

## Description
`C_CalculateLinkedStatisticsTimeSeriesStatistics` returns summary statistics for a linked statistics variable.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| StatisticsHandle | TOrcFxAPIHandle | IN | Handle to the linked statistics information which was created by the call to `C_OpenLinkedStatistics2`. |
| VarID | int | IN | Specifies the variable that you want summary statistics for. Must be one of the variables specified in the Vars parameter of `C_OpenLinkedStatistics2`. |
| lpStatistics | TTimeSeriesStatistics* | OUT | Points to a variable in which the summary statistics will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[../structs/TTimeSeriesStatistics.md]] -- structure for time series summary statistics
- [[C_CloseLinkedStatistics.md]] -- closes linked statistics handle
- [[C_OpenLinkedStatistics2.md]] -- opens linked statistics analysis
- [[C_QueryLinkedStatistics.md]] -- queries linked statistics data
