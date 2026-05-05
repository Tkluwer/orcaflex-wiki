---
title: "C_CreateTimeHistorySummary"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateTimeHistorySummary(int TimeHistorySummaryType, int NumOfSamples, double *lpTimes, double *lpValues, TOrcFxAPIHandle *lpTimeHistorySummaryHandle, int *lpNumOfSummaryValues, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateTimeHistorySummary.htm"
source_hash: "d1956c08fb6492565586f691364e984ea8e5473f.html"
topics: ["results", "time-history", "summary", "deprecated"]
related_functions: ["C_CreateTimeHistorySummary2.md", "C_DestroyTimeHistorySummary.md", "C_GetNumOfSamples.md", "C_GetSampleTimes.md", "C_GetTimeHistory2.md", "C_GetTimeHistorySummaryValues.md"]
---
# C_CreateTimeHistorySummary

## Signature
```c
void C_CreateTimeHistorySummary(
    int TimeHistorySummaryType,
    int NumOfSamples,
    double *lpTimes,
    double *lpValues,
    TOrcFxAPIHandle *lpTimeHistorySummaryHandle,
    int *lpNumOfSummaryValues,
    int *lpStatus
);
```

## Description
`C_CreateTimeHistorySummary` has been superseded by `C_CreateTimeHistorySummary2`. We recommend that any new code you write uses `C_CreateTimeHistorySummary2`.

Calling `C_CreateTimeHistorySummary` is equivalent to calling `C_CreateTimeHistorySummary2` and passing `NULL` for the `lpSpecification` parameter.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| TimeHistorySummaryType | int | IN | See the `TimeHistorySummaryType` parameter of `C_CreateTimeHistorySummary2`. |
| NumOfSamples | int | IN | See the `NumOfSamples` parameter of `C_CreateTimeHistorySummary2`. |
| lpTimes | double* | IN | See the `lpTimes` parameter of `C_CreateTimeHistorySummary2`. |
| lpValues | double* | IN | See the `lpValues` parameter of `C_CreateTimeHistorySummary2`. |
| lpTimeHistorySummaryHandle | TOrcFxAPIHandle* | OUT | See the `lpTimeHistorySummaryHandle` parameter of `C_CreateTimeHistorySummary2`. |
| lpNumOfSummaryValues | int* | OUT | See the `lpNumOfSummaryValues` parameter of `C_CreateTimeHistorySummary2`. |
| lpStatus | int* | OUT | See the `lpStatus` parameter of `C_CreateTimeHistorySummary2`. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateTimeHistorySummary2.md]] -- preferred function for time history summaries
- [[C_DestroyTimeHistorySummary.md]] -- destroys the summary handle
- [[C_GetNumOfSamples.md]] -- gets number of samples
- [[C_GetSampleTimes.md]] -- gets sample times
- [[C_GetTimeHistory2.md]] -- gets time history values
- [[C_GetTimeHistorySummaryValues.md]] -- gets summary values
