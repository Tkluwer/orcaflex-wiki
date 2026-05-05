---
title: "C_CalculateExtremeStatisticsExcessesOverThreshold"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_CalculateExtremeStatisticsExcessesOverThreshold(TOrcFxAPIHandle ExtremeStatisticsHandle, const TExtremeStatisticsSpecification *lpSpecification, double *lpExcesses, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CalculateExtremeStatisticsExcessesOverThreshold.htm"
source_hash: "35f101329aaef5144d85808f9530b5e834a3ddf6.html"
topics: ["results", "extreme-statistics", "threshold"]
related_functions: ["C_OpenExtremeStatistics.md", "C_FitExtremeStatistics.md"]
---
# C_CalculateExtremeStatisticsExcessesOverThreshold

## Signature
```c
int C_CalculateExtremeStatisticsExcessesOverThreshold(
    TOrcFxAPIHandle ExtremeStatisticsHandle,
    const TExtremeStatisticsSpecification *lpSpecification,
    double *lpExcesses,
    int *lpStatus
);
```

## Description
`C_CalculateExtremeStatisticsExcessesOverThreshold` calculates the excesses over a specified threshold. Declustering of the time history is also performed.

The function is optional in the sense that an analysis can be performed without calling `C_CalculateExtremeStatisticsExcessesOverThreshold`. There are two main scenarios where the function is useful:

1. Call `C_CalculateExtremeStatisticsExcessesOverThreshold` as part of an iterative search algorithm to determine an appropriate choice of threshold. Once the threshold is chosen the analysis proceeds with a call to `C_FitExtremeStatistics`.
2. Following a call to `C_FitExtremeStatistics`, `C_CalculateExtremeStatisticsExcessesOverThreshold` can be used to determine the excesses values used to fit the statistical distribution.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ExtremeStatisticsHandle | TOrcFxAPIHandle | IN | The extreme statistics handle returned by `C_OpenExtremeStatistics`. |
| lpSpecification | const TExtremeStatisticsSpecification* | IN | Points to a `TExtremeStatisticsSpecification` structure specifying the threshold and decluster period. If `C_FitExtremeStatistics` has already been called, then `lpSpecification` can be `NULL`. In this scenario the function returns the excesses corresponding to the threshold and decluster period that were passed to `C_FitExtremeStatistics`. |
| lpExcesses | double* | OUT | Points to an array of `double` values. The array is allocated by the caller and must have length of at least $N$ values, where $N$ is the number of excesses. In order to obtain $N$ call `C_CalculateExtremeStatisticsExcessesOverThreshold` passing `NULL` for this parameter. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of excesses. |

## See Also
- [[../structs/TExtremeStatisticsSpecification.md]] -- structure specifying threshold and decluster period
- [[C_OpenExtremeStatistics.md]] -- opens an extreme statistics analysis
- [[C_FitExtremeStatistics.md]] -- fits the statistical distribution to the extreme data
