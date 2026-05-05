---
title: "C_GetFrequencyDomainResultsFromProcess"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainResultsFromProcess(TOrcFxAPIHandle ModelHandle, int ComponentCount, const TComplex *lpProcess, TFrequencyDomainResults *lpValue, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainResultsFromProcess.htm"
source_hash: "385f5725ea3204f51ff9459e2768cd0a24114f48.html"
topics: [c-api, frequency-domain, results, process]
related_functions: ["C_GetFrequencyDomainResults.md", "C_GetFrequencyDomainResultsProcess.md", "C_GetFrequencyDomainSpectralDensityGraphFromProcess.md", "C_GetFrequencyDomainSpectralResponseGraphFromProcess.md"]
---
# C_GetFrequencyDomainResultsFromProcess

## Signature
```c
void C_GetFrequencyDomainResultsFromProcess(
    TOrcFxAPIHandle ModelHandle,
    int ComponentCount,
    const TComplex *lpProcess,
    TFrequencyDomainResults *lpValue,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainResultsFromProcess` to obtain frequency domain results from a process. The model must use the frequency domain dynamics solution method and be in the simulation complete state.

Typically frequency domain results would be extracted using `C_GetFrequencyDomainResults`. The intended scenario for `C_GetFrequencyDomainResultsFromProcess` is where the process supplied is a linear combination of processes obtained by calls to `C_GetFrequencyDomainResultsProcess`.

Following a solve at low-frequency, combined linearisation solution frequencies, the component count is used to determine if the prevailing solve type is wave frequency or low frequency.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| ComponentCount | int | IN | The number of components. |
| lpProcess | const TComplex* | IN | The process, an array of complex numbers of length `ComponentCount`. |
| lpValue | TFrequencyDomainResults* | OUT | Points to a `TFrequencyDomainResults` variable in which the frequency domain results will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via `lpValue`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainResults.md]] -- extracts frequency domain results directly
- [[C_GetFrequencyDomainResultsProcess.md]] -- obtains the raw process data
- [[C_GetFrequencyDomainSpectralDensityGraphFromProcess.md]] -- extracts spectral density from a process
- [[C_GetFrequencyDomainSpectralResponseGraphFromProcess.md]] -- extracts spectral response from a process
