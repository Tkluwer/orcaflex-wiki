---
title: "C_GetSampleTimesCollated"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetSampleTimesCollated(TOrcFxAPIHandle CollatedResultsHandle, double *lpTimes, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSampleTimesCollated.htm"
source_hash: "472d9364d2a35bbcc89a1ab2bc4f5a488bf4d430.html"
topics: [c-api, results, time-history, collated]
related_functions: ["C_CreateCollatedResultsAdmin.md", "C_GetNumOfSamplesCollated.md", "C_GetTimeHistoryCollated.md"]
---
# C_GetSampleTimesCollated

## Signature
```c
int C_GetSampleTimesCollated(
    TOrcFxAPIHandle CollatedResultsHandle,
    double *lpTimes,
    int *lpStatus
);
```

## Description
Call `C_GetSampleTimesCollated` to find the simulation times for the specified collated results. Before calling this function, use [[C_GetNumOfSamplesCollated.md]] to determine the array size needed for `lpTimes`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CollatedResultsHandle | TOrcFxAPIHandle | IN | The collated results handle obtained by calling [[C_CreateCollatedResultsAdmin.md]]. |
| lpTimes | double* | OUT | Points to an array of `double` of length N, where N is the number of samples for the specified collated results and N can be obtained by calling [[C_GetNumOfSamplesCollated.md]]. The function populates the array with the N sample times. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The return value is not documented as having specific meaning beyond the status. |

## Notes
The Unicode function name is `C_GetSampleTimesCollatedW` and the ANSI function name is `C_GetSampleTimesCollatedA`.

## See Also
- [[C_CreateCollatedResultsAdmin.md]] -- creates a collated results object
- [[C_DestroyCollatedResultsAdmin.md]] -- destroys a collated results object
- [[C_GetTimeHistoryCollated.md]] -- extracts collated time history
- [[C_GetMultipleTimeHistoriesCollated.md]] -- extracts multiple collated time histories
- [[C_GetNumOfSamplesCollated.md]] -- gets number of collated samples
- [[C_GetRangeGraphCollated.md]] -- extracts collated range graph
