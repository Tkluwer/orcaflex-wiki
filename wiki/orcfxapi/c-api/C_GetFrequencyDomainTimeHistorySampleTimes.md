---
title: "C_GetFrequencyDomainTimeHistorySampleTimes"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainTimeHistorySampleTimes(double FromTime, double SampleInterval, int SampleCount, double *lpTimes, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainTimeHistorySampleTimes.htm"
source_hash: "2b3f0502039bce611353278661728830a8802b60.html"
topics: [c-api, frequency-domain, time-history, sample-times]
related_functions: ["C_GetFrequencyDomainTimeHistoryFromProcess.md", "C_GetFrequencyDomainTimeHistorySampleCount.md"]
---
# C_GetFrequencyDomainTimeHistorySampleTimes

## Signature
```c
void C_GetFrequencyDomainTimeHistorySampleTimes(
    double FromTime,
    double SampleInterval,
    int SampleCount,
    double *lpTimes,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainTimeHistorySampleTimes` to obtain the sample times of a time history synthesised from a frequency domain analysis.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FromTime | double | IN | The start time of the time history. |
| SampleInterval | double | IN | The sample interval of the time history. |
| SampleCount | int | IN | The number of samples in the time history. This is typically obtained by calling `C_GetFrequencyDomainTimeHistorySampleCount`. |
| lpTimes | double* | OUT | Points to an array of `double` of length `SampleCount`. The function populates the array with the `SampleCount` sample times. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Sample times are returned via `lpTimes`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainTimeHistoryFromProcess.md]] -- synthesises a time history from a process
- [[C_GetFrequencyDomainTimeHistorySampleCount.md]] -- determines the sample count
