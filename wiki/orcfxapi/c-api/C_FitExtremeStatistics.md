---
title: "C_FitExtremeStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_FitExtremeStatistics(TOrcFxAPIHandle ExtremeStatisticsHandle, const TExtremeStatisticsSpecification *lpSpecification, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_FitExtremeStatistics.htm"
source_hash: "9c906ae534893aaf5e8a2c0ec09c11c03dc135c5.html"
topics: ["results", "extreme-statistics", "fitting"]
related_functions: ["C_OpenExtremeStatistics.md", "C_QueryExtremeStatistics.md", "C_CalculateExtremeStatisticsExcessesOverThreshold.md", "C_SimulateToleranceIntervals.md"]
---
# C_FitExtremeStatistics

## Signature
```c
void C_FitExtremeStatistics(
    TOrcFxAPIHandle ExtremeStatisticsHandle,
    const TExtremeStatisticsSpecification *lpSpecification,
    int *lpStatus
);
```

## Description
`C_FitExtremeStatistics` fits the specified extreme value statistical model to the time history.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ExtremeStatisticsHandle | TOrcFxAPIHandle | IN | The extreme statistics handle returned by `C_OpenExtremeStatistics`. |
| lpSpecification | const TExtremeStatisticsSpecification* | IN | Points to a `TExtremeStatisticsSpecification` structure specifying the statistical model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[../structs/TExtremeStatisticsSpecification.md]] -- structure specifying the statistical model
- [[C_OpenExtremeStatistics.md]] -- opens an extreme statistics analysis
- [[C_QueryExtremeStatistics.md]] -- queries extreme statistics results
- [[C_CalculateExtremeStatisticsExcessesOverThreshold.md]] -- calculates excesses over threshold
- [[C_SimulateToleranceIntervals.md]] -- simulates tolerance intervals
