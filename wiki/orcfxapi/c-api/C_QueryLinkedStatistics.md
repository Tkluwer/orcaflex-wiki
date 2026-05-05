---
title: "C_QueryLinkedStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_QueryLinkedStatistics(TOrcFxAPIHandle StatisticsHandle, int VarID, int LinkedVarID, TStatisticsQuery *lpStatisticsQuery, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_QueryLinkedStatistics.htm"
source_hash: "bdcc597781c7dd972f39d0b4cab16ced9e775c11.html"
topics: [linked-statistics, results, query]
related_functions: ["C_OpenLinkedStatistics2.md", "C_CalculateLinkedStatisticsTimeSeriesStatistics.md", "C_CloseLinkedStatistics.md", "TStatisticsQuery.md"]
---
# C_QueryLinkedStatistics

## Signature
```c
void C_QueryLinkedStatistics(
    TOrcFxAPIHandle StatisticsHandle,
    int VarID,
    int LinkedVarID,
    TStatisticsQuery *lpStatisticsQuery,
    int *lpStatus
);
```

## Description
`C_QueryLinkedStatistics` is called to query linked statistics results.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| StatisticsHandle | TOrcFxAPIHandle | IN | Handle to the linked statistics information which was created by the call to `C_OpenLinkedStatistics2`. |
| VarNum | int | IN | Specifies the variable that you want statistics for. Must be one of the variables specified in the Vars parameter of `C_OpenLinkedStatistics2`. |
| LinkedVarNum | int | IN | Specifies the linked variable that you want statistics for. Must be one of the variables specified in the Vars parameter of `C_OpenLinkedStatistics2`. |
| lpStatisticsQuery | TStatisticsQuery* | OUT | Points to a `TStatisticsQuery` structure in which the results of the query are returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_OpenLinkedStatistics2.md]] — open linked statistics
- [[C_CalculateLinkedStatisticsTimeSeriesStatistics.md]] — calculate time series statistics
- [[C_CloseLinkedStatistics.md]] — close and free linked statistics resources
- [[TStatisticsQuery.md]] — statistics query result structure
