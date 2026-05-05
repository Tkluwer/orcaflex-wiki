---
title: "C_GetTimeHistorySummaryValues"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetTimeHistorySummaryValues(TOrcFxAPIHandle TimeHistorySummaryHandle, double *lpX, double *lpY, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetTimeHistorySummaryValues.htm"
source_hash: "c2438c6871f1ea010c3104f6c6ead5a35a7dabb5.html"
topics: [c-api, results, time-history, summary]
related_functions: ["C_CreateTimeHistorySummary2.md", "C_DestroyTimeHistorySummary.md"]
---
# C_GetTimeHistorySummaryValues

## Signature
```c
void C_GetTimeHistorySummaryValues(
    TOrcFxAPIHandle TimeHistorySummaryHandle,
    double *lpX,
    double *lpY,
    int *lpStatus
);
```

## Description
`C_GetTimeHistorySummaryValues` is called to retrieve the time history summary values. A call to [[C_CreateTimeHistorySummary2.md]] must have been made before calling this function.

The values are returned as 2 arrays containing X,Y pairs specifying a curve (X[0],Y[0]), (X[1],Y[1]), (X[2],Y[2]), ..., (X[N-1],Y[N-1]).

Following the call to `C_GetTimeHistorySummaryValues` you should call [[C_DestroyTimeHistorySummary.md]] to tidy up memory allocated by the call to `C_CreateTimeHistorySummary2`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| TimeHistorySummaryHandle | TOrcFxAPIHandle | IN | The time history summary handle returned by a successful call to [[C_CreateTimeHistorySummary2.md]]. |
| lpX | double* | OUT | Points to an array of `double` of length N, where N is the number of summary samples as returned by the `lpNumOfSummaryValues` parameter of the [[C_CreateTimeHistorySummary2.md]] function. The function populates the array with the X values. |
| lpY | double* | OUT | Points to an array of `double` of length N, where N is the number of summary samples as returned by the `lpNumOfSummaryValues` parameter of the [[C_CreateTimeHistorySummary2.md]] function. The function populates the array with the Y values. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Summary values are returned via `lpX` and `lpY`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetTimeHistorySummaryValuesW` and the ANSI function name is `C_GetTimeHistorySummaryValuesA`.

## See Also
- [[C_CreateTimeHistorySummary2.md]] -- creates a time history summary
- [[C_DestroyTimeHistorySummary.md]] -- destroys a time history summary
