---
title: "C_GetSampleTimes"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetSampleTimes(TOrcFxAPIHandle ModelHandle, TPeriod *lpPeriod, double *lpTimes, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSampleTimes.htm"
source_hash: "a240da56528a3f83492a761f7b21d2ccbe4f2110.html"
topics: [c-api, results, time-history]
related_functions: ["C_GetNumOfSamples.md", "C_GetTimeHistory2.md", "C_GetSampleTimesCollated.md"]
---
# C_GetSampleTimes

## Signature
```c
void C_GetSampleTimes(
    TOrcFxAPIHandle ModelHandle,
    TPeriod *lpPeriod,
    double *lpTimes,
    int *lpStatus
);
```

## Description
Call `C_GetSampleTimes` to find the simulation times which are in the specified period. Before calling this function, use [[C_GetNumOfSamples.md]] to determine the array size needed for `lpTimes`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model containing the simulation. |
| lpPeriod | TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. |
| lpTimes | double* | OUT | Points to an array of `double` of length N, where N is the number of samples for this period and can be obtained by calling [[C_GetNumOfSamples.md]]. The function populates the array with the N sample times. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Sample times are returned via `lpTimes`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetSampleTimesW` and the ANSI function name is `C_GetSampleTimesA`.

## See Also
- [[C_GetNumOfSamples.md]] -- gets the number of samples for a period
- [[C_GetTimeHistory2.md]] -- extracts a single time history
- [[C_GetSampleTimesCollated.md]] -- collated variant
