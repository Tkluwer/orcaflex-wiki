---
title: "C_CreateTimeHistorySummary2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateTimeHistorySummary2(int TimeHistorySummaryType, int NumOfSamples, const TTimeHistorySummarySpecification *lpSpecification, double *lpTimes, double *lpValues, TOrcFxAPIHandle *lpTimeHistorySummaryHandle, int *lpNumOfSummaryValues, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateTimeHistorySummary2.htm"
source_hash: "8ea5ddd9cca361d53bfc723825ea8599c874271c.html"
topics: ["results", "time-history", "summary", "rainflow", "spectral"]
related_functions: ["C_CalculateRratio.md", "C_DestroyTimeHistorySummary.md", "C_GetNumOfSamples.md", "C_GetSampleTimes.md", "C_GetTimeHistory2.md", "C_GetTimeHistorySummaryValues.md"]
---
# C_CreateTimeHistorySummary2

## Signature
```c
void C_CreateTimeHistorySummary2(
    int TimeHistorySummaryType,
    int NumOfSamples,
    const TTimeHistorySummarySpecification *lpSpecification,
    double *lpTimes,
    double *lpValues,
    TOrcFxAPIHandle *lpTimeHistorySummaryHandle,
    int *lpNumOfSummaryValues,
    int *lpStatus
);
```

## Description
`C_CreateTimeHistorySummary2` is used in conjunction with `C_GetTimeHistorySummaryValues` and `C_DestroyTimeHistorySummary` to obtain spectral density, empirical distribution and rainflow half cycle results.

Before calling these functions you must first extract some time history results using the `C_GetNumOfSamples`, `C_GetSampleTimes` and `C_GetTimeHistory2` functions.

The result of the `C_GetNumOfSamples` function call is then used as the `NumOfSamples` parameter. The `lpTimes` parameter used in the call to `C_GetSampleTimes` is then used as the `lpTimes` parameter. The `lpValues` parameter used in the call to `C_GetTimeHistory2` is then used as the `lpValues` parameter.

The `C_CreateTimeHistorySummary2` function can then be called. The next step is to call `C_GetTimeHistorySummaryValues` to extract the time history summary values. Finally `C_DestroyTimeHistorySummary` is called to tidy up memory allocated by the call to `C_CreateTimeHistorySummary2`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| TimeHistorySummaryType | int | IN | Determines the type of time history summary calculated. Must be one of: `thstSpectralDensity`, `thstEmpiricalDistribution`, `thstRainflowHalfCycles` or `thstRainflowAssociatedMean`. |
| NumOfSamples | int | IN | The number of samples contained in the arrays referred to by the `lpTimes` and `lpValues` parameters. This parameter should be set to the value returned by a call to `C_GetNumOfSamples`. |
| lpSpecification | const TTimeHistorySummarySpecification* | IN | Points to a `TTimeHistorySummarySpecification` variable that specifies the calculation options. You can pass `NULL` to request that default options are used. |
| lpTimes | double* | IN | Points to an array of `double` of length `NumOfSamples`. This parameter should be set to the `lpTimes` parameter which was used in a successful call to `C_GetSampleTimes`. Note: This parameter is only used if `TimeHistorySummaryType` is set to `thstSpectralDensity`. Otherwise it is ignored and can be set to `NULL`. |
| lpValues | double* | IN | Points to an array of `double` of length `NumOfSamples`. This parameter should be set to the `lpValues` parameter which was used in a successful call to `C_GetTimeHistory2`. |
| lpTimeHistorySummaryHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the time history summary handle will be returned. This handle is needed for subsequent calls to `C_GetTimeHistorySummaryValues` and `C_DestroyTimeHistorySummary`. |
| lpNumOfSummaryValues | int* | OUT | Points to a variable in which the number of summary values will be returned. This is used when allocating the `lpX` and `lpY` parameters of `C_GetTimeHistorySummaryValues`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[../structs/TTimeHistorySummarySpecification.md]] -- specification structure for calculation options
- [[C_CalculateRratio.md]] -- calculates R ratio values from rainflow data
- [[C_DestroyTimeHistorySummary.md]] -- destroys the summary handle
- [[C_GetNumOfSamples.md]] -- gets number of samples
- [[C_GetSampleTimes.md]] -- gets sample times
- [[C_GetTimeHistory2.md]] -- gets time history values
- [[C_GetTimeHistorySummaryValues.md]] -- gets summary values
