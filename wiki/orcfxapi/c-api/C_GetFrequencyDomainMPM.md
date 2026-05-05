---
title: "C_GetFrequencyDomainMPM"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainMPM(const double StormDuration, const double StdDev, const double Tz, double *lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainMPM.htm"
source_hash: "13d2abfb5ebed82dbb72231722a7d233b185ef09.html"
topics: [c-api, frequency-domain, most-probable-maximum, statistics]
related_functions: ["C_GetFrequencyDomainResults.md"]
---
# C_GetFrequencyDomainMPM

## Signature
```c
void C_GetFrequencyDomainMPM(
    const double StormDuration,
    const double StdDev,
    const double Tz,
    double *lpValue,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainMPM` to calculate the most probable maximum (MPM) for a frequency domain result. The value returned is the Rayleigh extremes MPM given by $\sigma \sqrt{2 \ln (T/T_z)}$ where $\sigma$ is the standard deviation and $T$ is the storm duration. This value has the same units as `StdDev`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| StormDuration | const double | IN | The storm duration, or return period. |
| StdDev | const double | IN | The standard deviation of the frequency domain result. Typically this is obtained by a call to `C_GetFrequencyDomainResults`. |
| Tz | const double | IN | The mean up-crossing period of the frequency domain result, measured in the same time units as `StormDuration`. Typically this is obtained by a call to `C_GetFrequencyDomainResults`. |
| lpValue | double* | OUT | Points to a variable in which the MPM will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The MPM is returned via `lpValue`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainResults.md]] -- obtains frequency domain results (provides StdDev and Tz)
- [[TFrequencyDomainResults.md]] -- structure containing frequency domain results
