---
title: "C_GetTimeHistory"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetTimeHistory(TOrcFxAPIHandle ObjectHandle, const TObjectExtra *lpObjectExtra, const TPeriod *lpPeriod, int VarID, double *lpValues, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetTimeHistory.htm"
source_hash: "7837dd849ac1abb7cb1f55dc9e06e2166273de06.html"
topics: [c-api, results, time-history]
related_functions: ["C_GetTimeHistory2.md", "C_GetSampleTimes.md", "C_GetNumOfSamples.md"]
---
# C_GetTimeHistory

## Signature
```c
void C_GetTimeHistory(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra *lpObjectExtra,
    const TPeriod *lpPeriod,
    int VarID,
    double *lpValues,
    int *lpStatus
);
```

## Description
> **Note**: `C_GetTimeHistory` has been superseded by [[C_GetTimeHistory2.md]]. We recommend that any new code you write uses [[C_GetTimeHistory2.md]].

Call `C_GetTimeHistory` to extract time history results. To find the simulation times which correspond to time history results call [[C_GetSampleTimes.md]].

For full parameter descriptions, see [[C_GetTimeHistory2.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want time history results. |
| lpObjectExtra | const TObjectExtra* | IN | Points to a `TObjectExtra` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. |
| lpValues | double* | OUT | Points to an array of `double` of length N, where N is the number of samples for this period. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Time history values are returned via `lpValues`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetTimeHistoryW` and the ANSI function name is `C_GetTimeHistoryA`.
- This function is superseded by [[C_GetTimeHistory2.md]].

## See Also
- [[TObjectExtra.md]] -- structure specifying additional object information
- [[TPeriod.md]] -- structure specifying a time period
- [[C_GetTimeHistory2.md]] -- recommended function for extracting time history
