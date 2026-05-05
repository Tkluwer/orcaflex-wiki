---
title: "C_GetFrequencyDomainResultsProcess"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainResultsProcess(TOrcFxAPIHandle ObjectHandle, const TObjectExtra2 *lpObjectExtra, int VarID, int *lpComponentCount, TComplex *lpProcess, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainResultsProcess.htm"
source_hash: "b8014d5c7ed7c11061630d3480bf3c7430951580.html"
topics: [c-api, frequency-domain, results, process]
related_functions: ["C_GetFrequencyDomainResults.md", "C_GetFrequencyDomainResultsFromProcess.md", "C_GetFrequencyDomainSpectralDensityGraphFromProcess.md", "C_GetFrequencyDomainSpectralResponseGraphFromProcess.md", "C_GetFrequencyDomainProcessComponents3.md", "C_GetVarID.md"]
---
# C_GetFrequencyDomainResultsProcess

## Signature
```c
void C_GetFrequencyDomainResultsProcess(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra2 *lpObjectExtra,
    int VarID,
    int *lpComponentCount,
    TComplex *lpProcess,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainResultsProcess` to extract frequency domain results expressed as a process. The model must use the frequency domain dynamics solution method and be in the simulation complete state.

A process is specified by an array of results process components. Each results process component is a harmonic represented as a complex number $z_i$, where $i$ is the component index. The results process components are in one-to-one correspondence with the model process components, as returned by `C_GetFrequencyDomainProcessComponents3`.

The results process component is defined as follows:
- The frequency is the same as the corresponding model process component.
- The amplitude is equal to $\sqrt{2}|z_i|$.
- The phase lead is given by $\arg z_i$.

The phase definition is dependent on the process type:
- For `ProcessType` `iptWave`, it is the phase lead relative to the wave component's crest at the global origin.
- For `ProcessType` `iptWind`, it is the phase lead relative to the wind component's peak velocity.
- For `ProcessType` `iptWaveDrift`, it does not define the phase lead relative to some physical feature of the environmental system. However, it allows the phase lead of different result variables to be defined relative to each other.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want frequency domain results. |
| lpObjectExtra | const TObjectExtra2* | IN | Points to a `TObjectExtra2` variable which specifies additional information, e.g. where on the object results are required. Can be `NULL` if no additional information is needed. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the time history results are requested. Call `C_GetVarID` to obtain a `VarID` from a variable name. |
| lpComponentCount | int* | OUT | Points to a variable in which the number of components is returned. |
| lpProcess | TComplex* | OUT | Points to an array of complex numbers in which the process will be returned. It is the caller's responsibility to allocate (and deallocate) the memory. To find out how much memory to allocate call `C_GetFrequencyDomainResultsProcess` passing `NULL` as the `lpProcess` parameter and use the value returned in `lpComponentCount` to determine how much memory to allocate. The array must be of length `*lpComponentCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The count is returned via `lpComponentCount`, the process via `lpProcess`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetFrequencyDomainResultsProcessW` and the ANSI function name is `C_GetFrequencyDomainResultsProcessA`.

## See Also
- [[C_GetFrequencyDomainResults.md]] -- extracts frequency domain results directly
- [[C_GetFrequencyDomainResultsFromProcess.md]] -- obtains results from a process
- [[C_GetFrequencyDomainProcessComponents3.md]] -- gets model process components
- [[C_GetVarID.md]] -- obtains a VarID from a variable name
