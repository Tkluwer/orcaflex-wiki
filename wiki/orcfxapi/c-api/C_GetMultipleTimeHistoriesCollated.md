---
title: "C_GetMultipleTimeHistoriesCollated"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetMultipleTimeHistoriesCollated(TOrcFxAPIHandle CollatedResultsHandle, int Count, const TTimeHistorySpecification *lpSpecification, double *lpValues, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetMultipleTimeHistoriesCollated.htm"
source_hash: "111677544e862ae557d7d45683ee15f532929b9f.html"
topics: [c-api, results, time-history, multiple, collated]
related_functions: ["C_GetTimeHistoryCollated.md", "C_CreateCollatedResultsAdmin.md", "C_GetNumOfSamplesCollated.md", "C_GetRangeGraphCollated.md", "C_GetSampleTimesCollated.md"]
---
# C_GetMultipleTimeHistoriesCollated

## Signature
```c
void C_GetMultipleTimeHistoriesCollated(
    TOrcFxAPIHandle CollatedResultsHandle,
    int Count,
    const TTimeHistorySpecification *lpSpecification,
    double *lpValues,
    int *lpStatus
);
```

## Description
`C_GetMultipleTimeHistoriesCollated` extracts multiple collated time history results. Using this function is usually more efficient than making multiple calls to `C_GetTimeHistoryCollated`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CollatedResultsHandle | TOrcFxAPIHandle | IN | The collated results handle obtained by calling `C_CreateCollatedResultsAdmin`. |
| Count | int | IN | The number of time histories to be extracted. |
| lpSpecification | const TTimeHistorySpecification* | IN | Points to an array of `TTimeHistorySpecification` structures, of length `Count`, that specify which time histories are to be extracted. |
| lpValues | double* | OUT | Points to an array of `double` of length `Count * N`, where N is the number of samples for the specified collated results, obtained by calling `C_GetNumOfSamplesCollated`. The function populates the array with the time history values. The output array is populated as a 2D array with time as the outer dimension. The value for variable `varIndex` and time sample `sampleIndex` is given by `lpValues[varIndex + sampleIndex * Count]` where `0 <= varIndex < Count` and `0 <= sampleIndex < N`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Time history values are returned via `lpValues`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetMultipleTimeHistoriesCollatedW` and the ANSI function name is `C_GetMultipleTimeHistoriesCollatedA`.

## See Also
- [[C_GetTimeHistoryCollated.md]] -- extracts a single collated time history
- [[C_CreateCollatedResultsAdmin.md]] -- creates collated results administrator
- [[C_GetNumOfSamplesCollated.md]] -- gets the number of collated samples
- [[C_GetRangeGraphCollated.md]] -- gets a collated range graph
- [[C_GetSampleTimesCollated.md]] -- gets collated sample times
