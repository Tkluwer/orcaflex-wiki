---
title: "C_DestroyCollatedResultsAdmin"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyCollatedResultsAdmin(TOrcFxAPIHandle CollatedResultsHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyCollatedResultsAdmin.htm"
source_hash: "66f6701e2add70e06f16ec9f4ff053f4cc18d339.html"
topics: ["results", "collated", "destroy"]
related_functions: ["C_CreateCollatedResultsAdmin.md", "C_GetTimeHistoryCollated.md", "C_GetMultipleTimeHistoriesCollated.md", "C_GetNumOfSamplesCollated.md", "C_GetRangeGraphCollated.md", "C_GetSampleTimesCollated.md"]
---
# C_DestroyCollatedResultsAdmin

## Signature
```c
void C_DestroyCollatedResultsAdmin(
    TOrcFxAPIHandle CollatedResultsHandle,
    int *lpStatus
);
```

## Description
Call `C_DestroyCollatedResultsAdmin` to free memory allocated by `C_CreateCollatedResultsAdmin`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CollatedResultsHandle | TOrcFxAPIHandle | IN | The collated results handle obtained by calling `C_CreateCollatedResultsAdmin`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateCollatedResultsAdmin.md]] -- creates collated results handle
- [[C_GetTimeHistoryCollated.md]] -- extracts collated time histories
- [[C_GetMultipleTimeHistoriesCollated.md]] -- extracts multiple collated time histories
- [[C_GetNumOfSamplesCollated.md]] -- gets number of collated samples
- [[C_GetRangeGraphCollated.md]] -- extracts collated range graphs
- [[C_GetSampleTimesCollated.md]] -- gets collated sample times
