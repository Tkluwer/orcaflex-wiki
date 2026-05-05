---
title: "C_OpenLinkedStatistics2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_OpenLinkedStatistics2(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, const TPeriod *lpPeriod, int NumOfVars, int *lpVars, TOrcFxAPIHandle *lpStatisticsHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_OpenLinkedStatistics2.htm"
source_hash: "916204a8b207b5d69ba22750838bc7d23ef2f7b1.html"
topics: [linked-statistics, results]
related_functions: ["C_QueryLinkedStatistics.md", "C_CalculateLinkedStatisticsTimeSeriesStatistics.md", "C_CloseLinkedStatistics.md", "TObjectExtra2.md", "TPeriod.md"]
---
# C_OpenLinkedStatistics2

## Signature
```c
void C_OpenLinkedStatistics2(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    const TPeriod *lpPeriod,
    int NumOfVars,
    int *lpVars,
    TOrcFxAPIHandle *lpStatisticsHandle,
    int *lpStatus
);
```

## Description
`C_OpenLinkedStatistics2` is used in tandem with `C_QueryLinkedStatistics`, `C_CalculateLinkedStatisticsTimeSeriesStatistics` and `C_CloseLinkedStatistics` to get OrcaFlex Linked statistics results.

Linked Statistics in OrcaFlex consist of:
1. mean, standard deviation, maxima and minima of a set of variables,
2. the times the extremes occurred and
3. the values of the other variables in the set at these times.

To extract Linked Statistics results you should first call `C_OpenLinkedStatistics2` to specify the set of variables and the period of simulation required. The results themselves can then be extracted by one or more calls to `C_QueryLinkedStatistics` or `C_CalculateLinkedStatisticsTimeSeriesStatistics`. You must then call `C_CloseLinkedStatistics` to free memory allocated by `C_OpenLinkedStatistics2`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want linked statistics results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. |
| NumOfVars | int | IN | The number of variables that you want linked statistics for. |
| lpVars | int* | IN | An array of constants specifying the OrcaFlex variables for which the linked statistics results are requested. Call `C_GetVarID` to find the value of the constants. The array must contain at least as many entries as specified by the `NumOfVars` parameter. |
| lpStatisticsHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the linked statistics information will be returned. You must store this value since it is needed when calling `C_QueryLinkedStatistics`. When you have finished using the handle you must call `C_CloseLinkedStatistics`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_OpenLinkedStatistics2W` and the ANSI function name is `C_OpenLinkedStatistics2A`.

## See Also
- [[C_QueryLinkedStatistics.md]] — query linked statistics results
- [[C_CalculateLinkedStatisticsTimeSeriesStatistics.md]] — calculate time series statistics
- [[C_CloseLinkedStatistics.md]] — close and free linked statistics resources
- [[TObjectExtra2.md]] — additional object information structure
- [[TPeriod.md]] — period specification structure
