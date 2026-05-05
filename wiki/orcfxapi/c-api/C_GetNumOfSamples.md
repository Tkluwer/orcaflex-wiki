---
title: "C_GetNumOfSamples"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetNumOfSamples(TOrcFxAPIHandle ModelHandle, const TPeriod *lpPeriod, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNumOfSamples.htm"
source_hash: "74d5aa55e03a9ceab4eb5c31e69b76ed64868f62.html"
topics: [c-api, results, sample-count, period]
related_functions: ["C_GetSampleTimes.md", "C_GetTimeHistory2.md", "C_GetMultipleTimeHistories.md"]
---
# C_GetNumOfSamples

## Signature
```c
int C_GetNumOfSamples(
    TOrcFxAPIHandle ModelHandle,
    const TPeriod *lpPeriod,
    int *lpStatus
);
```

## Description
Call `C_GetNumOfSamples` to find out how many samples there are in a simulation period. This is needed to allocate memory for the results of calls to `C_GetSampleTimes`, `C_GetTimeHistory2` and `C_GetMultipleTimeHistories`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model containing the simulation. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of samples present in each time history for the simulation loaded in this model. |

## See Also
- [[C_GetSampleTimes.md]] -- gets the sample times for a period
- [[C_GetTimeHistory2.md]] -- extracts a time history
- [[C_GetMultipleTimeHistories.md]] -- extracts multiple time histories
- [[TPeriod.md]] -- structure specifying a simulation period
