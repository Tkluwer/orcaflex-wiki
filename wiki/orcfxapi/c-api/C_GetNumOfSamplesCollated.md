---
title: "C_GetNumOfSamplesCollated"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetNumOfSamplesCollated(TOrcFxAPIHandle CollatedResultsHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNumOfSamplesCollated.htm"
source_hash: "e130715830e7e8b23706c298f03582613ba04e43.html"
topics: [c-api, results, sample-count, collated]
related_functions: ["C_CreateCollatedResultsAdmin.md", "C_GetTimeHistoryCollated.md", "C_GetMultipleTimeHistoriesCollated.md", "C_GetRangeGraphCollated.md", "C_GetSampleTimesCollated.md"]
---
# C_GetNumOfSamplesCollated

## Signature
```c
int C_GetNumOfSamplesCollated(
    TOrcFxAPIHandle CollatedResultsHandle,
    int *lpStatus
);
```

## Description
Call `C_GetNumOfSamplesCollated` to find out how many samples there are in a collated time history. This is needed to allocate memory for the results of calls to `C_GetSampleTimesCollated`, `C_GetTimeHistoryCollated` and `C_GetMultipleTimeHistoriesCollated`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CollatedResultsHandle | TOrcFxAPIHandle | IN | The collated results handle obtained by calling `C_CreateCollatedResultsAdmin`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of samples present in each time history for the specified collated results. |

## See Also
- [[C_CreateCollatedResultsAdmin.md]] -- creates collated results administrator
- [[C_GetTimeHistoryCollated.md]] -- extracts a collated time history
- [[C_GetMultipleTimeHistoriesCollated.md]] -- extracts multiple collated time histories
- [[C_GetRangeGraphCollated.md]] -- gets a collated range graph
- [[C_GetSampleTimesCollated.md]] -- gets collated sample times
