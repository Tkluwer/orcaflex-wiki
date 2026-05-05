---
title: "C_SimulateToleranceIntervals"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SimulateToleranceIntervals(TOrcFxAPIHandle ExtremeStatisticsHandle, int SimulatedDataSetCount, TInterval *lpToleranceIntervals, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SimulateToleranceIntervals.htm"
source_hash: "4bcdc1eab841f2be4182c1d17c712b4b4f9cc6ac.html"
topics: [simulate, tolerance-intervals, extreme-statistics, distribution]
related_functions: ["C_OpenExtremeStatistics.md", "C_FitExtremeStatistics.md", "C_CalculateExtremeStatisticsExcessesOverThreshold.md"]
---
# C_SimulateToleranceIntervals

## Signature
```c
void C_SimulateToleranceIntervals(
    TOrcFxAPIHandle ExtremeStatisticsHandle,
    int SimulatedDataSetCount,
    TInterval *lpToleranceIntervals,
    int *lpStatus
);
```

## Description
`C_SimulateToleranceIntervals` simulates tolerance intervals for the fitted distribution.

> **Note:** The method for producing tolerance intervals involves simulation, i.e. sampling from the fitted distribution. Successive calls to this function will therefore produce different results due to sampling variation.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ExtremeStatisticsHandle | TOrcFxAPIHandle | IN | The extreme statistics handle returned by `C_OpenExtremeStatistics`. |
| SimulatedDataSetCount | int | IN | The number of simulated data sets used to generate the tolerance intervals. We recommend that you use a value of 1000 which matches the value used by OrcaFlex. |
| lpToleranceIntervals | TInterval* | OUT | Points to an array of `TInterval` structures. The array is allocated by the caller and must have length of at least $N$, where $N$ is the number of threshold excesses. The number of threshold excesses is obtained by calling `C_CalculateExtremeStatisticsExcessesOverThreshold`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_OpenExtremeStatistics.md]] -- open extreme statistics
- [[C_FitExtremeStatistics.md]] -- fit the extreme value distribution
- [[C_CalculateExtremeStatisticsExcessesOverThreshold.md]] -- calculate threshold excesses
- [[TInterval.md]] -- interval struct
