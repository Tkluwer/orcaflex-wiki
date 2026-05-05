---
title: "C_QueryExtremeStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_QueryExtremeStatistics(TOrcFxAPIHandle ExtremeStatisticsHandle, const TExtremeStatisticsQuery *lpQuery, TExtremeStatisticsOutput *lpOutput, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_QueryExtremeStatistics.htm"
source_hash: "832c64590fdc1bb7aeb170990d7b529f5a651196.html"
topics: [extreme-statistics, results, query]
related_functions: ["C_OpenExtremeStatistics.md", "C_FitExtremeStatistics.md", "C_SimulateToleranceIntervals.md", "TExtremeStatisticsQuery.md", "TExtremeStatisticsOutput.md"]
---
# C_QueryExtremeStatistics

## Signature
```c
void C_QueryExtremeStatistics(
    TOrcFxAPIHandle ExtremeStatisticsHandle,
    const TExtremeStatisticsQuery *lpQuery,
    TExtremeStatisticsOutput *lpOutput,
    int *lpStatus
);
```

## Description
`C_QueryExtremeStatistics` extracts results from the fitted statistical model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ExtremeStatisticsHandle | TOrcFxAPIHandle | IN | The extreme statistics handle returned by `C_OpenExtremeStatistics`. |
| lpQuery | const TExtremeStatisticsQuery* | IN | Points to a `TExtremeStatisticsQuery` structure specifying the query. |
| lpOutput | TExtremeStatisticsOutput* | OUT | Points to a `TExtremeStatisticsOutput` structure in which the query results are returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_OpenExtremeStatistics.md]] — open extreme statistics analysis
- [[C_FitExtremeStatistics.md]] — fit an extreme value distribution
- [[C_SimulateToleranceIntervals.md]] — simulate tolerance intervals
- [[TExtremeStatisticsQuery.md]] — query specification structure
- [[TExtremeStatisticsOutput.md]] — query output structure
