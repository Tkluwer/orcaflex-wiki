---
title: "C_GetFrequencyDomainTimeHistorySampleCount"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainTimeHistorySampleCount(double FromTime, double ToTime, double SampleInterval, int *lpSampleCount, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainTimeHistorySampleCount.htm"
source_hash: "5d45c6bc413388fde310e6af802c84ded568bd2c.html"
topics: [c-api, frequency-domain, time-history, sample-count]
related_functions: ["C_GetFrequencyDomainTimeHistoryFromProcess.md", "C_GetFrequencyDomainTimeHistorySampleTimes.md"]
---
# C_GetFrequencyDomainTimeHistorySampleCount

## Signature
```c
void C_GetFrequencyDomainTimeHistorySampleCount(
    double FromTime,
    double ToTime,
    double SampleInterval,
    int *lpSampleCount,
    int *lpStatus
);
```

## Description
`C_GetFrequencyDomainTimeHistorySampleCount` is used to determine the number of samples in a time history synthesised from a frequency domain analysis.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| FromTime | double | IN | The start time of the time history. |
| ToTime | double | IN | The finish time of the time history. |
| SampleInterval | double | IN | The sample interval of the time history. |
| lpSampleCount | int* | OUT | Points to a variable in which the sample count will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The sample count is returned via `lpSampleCount`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainTimeHistoryFromProcess.md]] -- synthesises a time history from a process
- [[C_GetFrequencyDomainTimeHistorySampleTimes.md]] -- obtains the sample times
