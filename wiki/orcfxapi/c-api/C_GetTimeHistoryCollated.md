---
title: "C_GetTimeHistoryCollated"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetTimeHistoryCollated(TOrcFxAPIHandle CollatedResultsHandle, TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, int VarID, double *lpValues, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetTimeHistoryCollated.htm"
source_hash: "509c4b730b7a27dfb8fa95efca7736a0ae475b08.html"
topics: [c-api, results, time-history, collated]
related_functions: ["C_CreateCollatedResultsAdmin.md", "C_DestroyCollatedResultsAdmin.md", "C_GetMultipleTimeHistoriesCollated.md", "C_GetNumOfSamplesCollated.md", "C_GetSampleTimesCollated.md"]
---
# C_GetTimeHistoryCollated

## Signature
```c
void C_GetTimeHistoryCollated(
    TOrcFxAPIHandle CollatedResultsHandle,
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    int VarID,
    double *lpValues,
    int *lpStatus
);
```

## Description
Call `C_GetTimeHistoryCollated` to extract collated time history results. To find the corresponding simulation times, call [[C_GetSampleTimesCollated.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CollatedResultsHandle | TOrcFxAPIHandle | IN | The collated results handle obtained by calling [[C_CreateCollatedResultsAdmin.md]]. |
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want time history results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. Call [[C_GetVarID.md]] to obtain a `VarID` from a variable name. |
| lpValues | double* | OUT | Points to an array of `double` of length N, where N is the number of samples for the specified collated results and can be obtained by calling [[C_GetNumOfSamplesCollated.md]]. The function populates the array with the N sample values. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Time history values are returned via `lpValues`, and status via `lpStatus`. |

## Unicode and ANSI
The Unicode function name is `C_GetTimeHistoryCollatedW` and the ANSI function name is `C_GetTimeHistoryCollatedA`.

## See Also
- [[C_CreateCollatedResultsAdmin.md]] -- creates a collated results object
- [[C_DestroyCollatedResultsAdmin.md]] -- destroys a collated results object
- [[C_GetMultipleTimeHistoriesCollated.md]] -- extracts multiple collated time histories
- [[C_GetNumOfSamplesCollated.md]] -- gets number of collated samples
- [[C_GetRangeGraphCollated.md]] -- extracts collated range graph
- [[C_GetSampleTimesCollated.md]] -- gets collated sample times
