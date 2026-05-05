---
title: "C_GetTimeHistory2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetTimeHistory2(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, const TPeriod *lpPeriod, int VarID, double *lpValues, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetTimeHistory2.htm"
source_hash: "2893310be13d9867f693d345b9d230733c3ab3df.html"
topics: [c-api, results, time-history]
related_functions: ["C_GetTimeHistory.md", "C_GetMultipleTimeHistories.md", "C_GetNumOfSamples.md", "C_GetSampleTimes.md", "C_GetStaticResult2.md"]
---
# C_GetTimeHistory2

## Signature
```c
void C_GetTimeHistory2(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    const TPeriod *lpPeriod,
    int VarID,
    double *lpValues,
    int *lpStatus
);
```

## Description
Call `C_GetTimeHistory2` to extract time history results. This is the recommended function, superseding `C_GetTimeHistory`. To find the corresponding simulation times, call [[C_GetSampleTimes.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want time history results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. If the `PeriodNum` member of `lpPeriod` is set to `pnStaticState` then this function call is identical to [[C_GetStaticResult2.md]]. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. Call [[C_GetVarID.md]] to obtain a `VarID` from a variable name. |
| lpValues | double* | OUT | Points to an array of `double` of length N, where N is the number of samples for this period, obtained by calling [[C_GetNumOfSamples.md]]. The function populates the array with the N sample values. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Time history values are returned via `lpValues`, and status via `lpStatus`. |

## Unicode and ANSI
The Unicode function name is `C_GetTimeHistory2W` and the ANSI function name is `C_GetTimeHistory2A`.

## See Also
- [[TObjectExtra2.md]] -- structure specifying additional object information
- [[TPeriod.md]] -- structure specifying a time period
- [[C_GetMultipleTimeHistories.md]] -- extracts multiple time histories (more efficient for multiple variables)
- [[C_GetNumOfSamples.md]] -- gets the number of samples for a period
- [[C_GetSampleTimes.md]] -- gets simulation sample times
- [[C_GetStaticResult2.md]] -- equivalent to calling this with `pnStaticState`
