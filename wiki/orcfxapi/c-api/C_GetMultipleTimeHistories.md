---
title: "C_GetMultipleTimeHistories"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetMultipleTimeHistories(int Count, const TTimeHistorySpecification *lpSpecification, const TPeriod *lpPeriod, double *lpValues, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetMultipleTimeHistories.htm"
source_hash: "45801cd4f80c06c0e16c0318bf311623adafde06.html"
topics: [c-api, results, time-history, multiple]
related_functions: ["C_GetTimeHistory2.md", "C_GetMultipleTimeHistoriesCollated.md", "C_GetNumOfSamples.md"]
---
# C_GetMultipleTimeHistories

## Signature
```c
void C_GetMultipleTimeHistories(
    int Count,
    const TTimeHistorySpecification *lpSpecification,
    const TPeriod *lpPeriod,
    double *lpValues,
    int *lpStatus
);
```

## Description
`C_GetMultipleTimeHistories` extracts multiple time history results. Using this function is usually more efficient than making multiple calls to `C_GetTimeHistory2`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| Count | int | IN | The number of time histories to be extracted. |
| lpSpecification | const TTimeHistorySpecification* | IN | Points to an array of `TTimeHistorySpecification` structures, of length `Count`, that specify which time histories are to be extracted. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. |
| lpValues | double* | OUT | Points to an array of `double` of length `Count * N`, where N is the number of samples for this period, obtained by calling `C_GetNumOfSamples`. The function populates the array with the time history values. The output array is populated as a 2D array with time as the outer dimension. In other words, the time history value for variable `varIndex` and time sample `sampleIndex` is given by `lpValues[varIndex + sampleIndex * Count]` where `0 <= varIndex < Count` and `0 <= sampleIndex < N`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Time history values are returned via `lpValues`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetMultipleTimeHistoriesW` and the ANSI function name is `C_GetMultipleTimeHistoriesA`.

## See Also
- [[C_GetTimeHistory2.md]] -- extracts a single time history
- [[C_GetMultipleTimeHistoriesCollated.md]] -- extracts multiple time histories with collated samples
- [[C_GetNumOfSamples.md]] -- gets the number of samples for a period
- [[TTimeHistorySpecification.md]] -- structure specifying a time history request
