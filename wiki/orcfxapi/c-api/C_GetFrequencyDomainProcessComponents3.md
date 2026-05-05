---
title: "C_GetFrequencyDomainProcessComponents3"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainProcessComponents3(TOrcFxAPIHandle ModelHandle, int FrequencyDomainSolveType, int *lpCount, TFrequencyDomainProcessComponent2 *lpFrequencyDomainProcessComponents, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainProcessComponents3.htm"
source_hash: "33cc50761d37a0c16248b6919f54d31cb6e1964c.html"
topics: [c-api, frequency-domain, process-components]
related_functions: ["C_GetFrequencyDomainProcessComponents.md", "C_GetFrequencyDomainProcessComponents2.md", "C_GetFrequencyDomainResultsProcess.md"]
---
# C_GetFrequencyDomainProcessComponents3

## Signature
```c
void C_GetFrequencyDomainProcessComponents3(
    TOrcFxAPIHandle ModelHandle,
    int FrequencyDomainSolveType,
    int *lpCount,
    TFrequencyDomainProcessComponent2 *lpFrequencyDomainProcessComponents,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainProcessComponents3` to get a list of the model's frequency domain process components for a specified solve type. This is the recommended function for obtaining process components; it supersedes `C_GetFrequencyDomainProcessComponents` and `C_GetFrequencyDomainProcessComponents2`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| FrequencyDomainSolveType | int | IN | Specifies which frequency domain solve type the frequency domain process components are returned for. Can be one of the following constants defined in `OrcFxAPI.h`: `fdstLatest` -- return components for the latest solve type run; `fdstWaveFrequency` -- return the wave frequency components, if available; `fdstLowFrequency` -- return the low frequency components, if available. |
| lpCount | int* | OUT | Points to a variable in which the total number of process components is returned. |
| lpFrequencyDomainProcessComponents | TFrequencyDomainProcessComponent2* | OUT | Points to a block of memory to receive the array of process components. To find out how much memory to allocate, call `C_GetFrequencyDomainProcessComponents3` passing `NULL` as the `lpFrequencyDomainProcessComponents` parameter and use the value returned in `lpCount` to determine the array length. The array must be of length `*lpCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The count is returned via `lpCount`, the components via `lpFrequencyDomainProcessComponents`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainProcessComponents.md]] -- original version (superseded)
- [[C_GetFrequencyDomainProcessComponents2.md]] -- previous version (superseded)
- [[C_GetFrequencyDomainResultsProcess.md]] -- gets frequency domain results for a process
- [[TFrequencyDomainProcessComponent2.md]] -- structure describing a process component
