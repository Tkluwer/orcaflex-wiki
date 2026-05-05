---
title: "C_GetFrequencyDomainTimeHistoryFromProcess"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainTimeHistoryFromProcess(TOrcFxAPIHandle ModelHandle, int ComponentCount, const TComplex *lpProcess, double FromTime, double SampleInterval, int SampleCount, double *lpValues, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainTimeHistoryFromProcess.htm"
source_hash: "592a81e8b2de19f552335a5ba149c551d30686b5.html"
topics: [c-api, frequency-domain, time-history, process]
related_functions: ["C_GetFrequencyDomainResultsProcess.md", "C_GetFrequencyDomainTimeHistorySampleCount.md", "C_GetFrequencyDomainTimeHistorySampleTimes.md"]
---
# C_GetFrequencyDomainTimeHistoryFromProcess

## Signature
```c
void C_GetFrequencyDomainTimeHistoryFromProcess(
    TOrcFxAPIHandle ModelHandle,
    int ComponentCount,
    const TComplex *lpProcess,
    double FromTime,
    double SampleInterval,
    int SampleCount,
    double *lpValues,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainTimeHistoryFromProcess` to synthesise a time history from a process. The synthesised time history contains just the dynamic component of the value. The model must use the frequency domain dynamics solution method and be in the simulation complete state.

Following a solve at low-frequency, combined linearisation solution frequencies, the component count is used to determine if the prevailing solve type is wave frequency or low frequency.

Typically the process is obtained by calling `C_GetFrequencyDomainResultsProcess`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| ComponentCount | int | IN | The number of components. |
| lpProcess | const TComplex* | IN | The process, an array of complex numbers of length `ComponentCount`. |
| FromTime | double | IN | The start time of the time history. |
| SampleInterval | double | IN | The sample interval of the time history. |
| SampleCount | int | IN | The number of samples in the time history. This is typically obtained by calling `C_GetFrequencyDomainTimeHistorySampleCount`. |
| lpValues | double* | OUT | Points to an array of `double` of length `SampleCount`. The function populates the array with the `SampleCount` sample values. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Time history values are returned via `lpValues`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainResultsProcess.md]] -- obtains the raw process data
- [[C_GetFrequencyDomainTimeHistorySampleCount.md]] -- gets the recommended sample count
- [[C_GetFrequencyDomainTimeHistorySampleTimes.md]] -- gets the sample times
