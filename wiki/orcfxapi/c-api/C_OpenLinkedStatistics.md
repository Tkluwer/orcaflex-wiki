---
title: "C_OpenLinkedStatistics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_OpenLinkedStatistics(TOrcFxAPIHandle ObjectHandle, const TObjectExtra *lpObjectExtra, const TPeriod *lpPeriod, int NumOfVars, int *lpVars, TOrcFxAPIHandle *lpStatisticsHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_OpenLinkedStatistics.htm"
source_hash: "cae78be023f601dfd962d6de5427a226f4fe21fa.html"
topics: [linked-statistics, results, deprecated]
related_functions: ["C_OpenLinkedStatistics2.md", "C_QueryLinkedStatistics.md", "C_CalculateLinkedStatisticsTimeSeriesStatistics.md", "C_CloseLinkedStatistics.md", "TObjectExtra.md", "TPeriod.md"]
---
# C_OpenLinkedStatistics

## Signature
```c
void C_OpenLinkedStatistics(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra *lpObjectExtra,
    const TPeriod *lpPeriod,
    int NumOfVars,
    int *lpVars,
    TOrcFxAPIHandle *lpStatisticsHandle,
    int *lpStatus
);
```

## Description
**Note:** `C_OpenLinkedStatistics` has been superseded by `C_OpenLinkedStatistics2`. We recommend that any new code you write uses `C_OpenLinkedStatistics2`.

`C_OpenLinkedStatistics` is used in tandem with `C_QueryLinkedStatistics`, `C_CalculateLinkedStatisticsTimeSeriesStatistics` and `C_CloseLinkedStatistics` to get OrcaFlex Linked statistics results.

Linked Statistics in OrcaFlex consist of:
1. mean, standard deviation, maxima and minima of a set of variables,
2. the times the extremes occurred and
3. the values of the other variables in the set at these times.

To extract Linked Statistics results you should first call `C_OpenLinkedStatistics` to specify the set of variables and the period of simulation required. The results themselves can then be extracted by one or more calls to `C_QueryLinkedStatistics` or `C_CalculateLinkedStatisticsTimeSeriesStatistics`. You must then call `C_CloseLinkedStatistics` to free memory allocated up by `C_OpenLinkedStatistics`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | See the `ObjectHandle` parameter of `C_OpenLinkedStatistics2`. |
| lpObjectExtra | const TObjectExtra* | IN | Points to a `TObjectExtra` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| lpPeriod | const TPeriod* | IN | See the `lpPeriod` parameter of `C_OpenLinkedStatistics2`. |
| NumOfVars | int | IN | See the `NumOfVars` parameter of `C_OpenLinkedStatistics2`. |
| lpVars | int* | IN | See the `lpVars` parameter of `C_OpenLinkedStatistics2`. |
| lpStatisticsHandle | TOrcFxAPIHandle* | OUT | See the `lpStatisticsHandle` parameter of `C_OpenLinkedStatistics2`. |
| lpStatus | int* | OUT | See the `lpStatus` parameter of `C_OpenLinkedStatistics2`. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_OpenLinkedStatistics2.md]] — recommended replacement for this function
- [[TObjectExtra.md]] — additional object information structure
- [[TPeriod.md]] — period specification structure
