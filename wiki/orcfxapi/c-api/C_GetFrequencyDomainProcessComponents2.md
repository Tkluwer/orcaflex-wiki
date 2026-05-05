---
title: "C_GetFrequencyDomainProcessComponents2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainProcessComponents2(TOrcFxAPIHandle ModelHandle, int *lpCount, TFrequencyDomainProcessComponent2 *lpFrequencyDomainProcessComponents, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainProcessComponents2.htm"
source_hash: "dd4eb844d57dd7ba11a9a8a680c1428676dfb686.html"
topics: [c-api, frequency-domain, process-components]
related_functions: ["C_GetFrequencyDomainProcessComponents3.md", "C_GetFrequencyDomainResultsProcess.md"]
---
# C_GetFrequencyDomainProcessComponents2

## Signature
```c
void C_GetFrequencyDomainProcessComponents2(
    TOrcFxAPIHandle ModelHandle,
    int *lpCount,
    TFrequencyDomainProcessComponent2 *lpFrequencyDomainProcessComponents,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainProcessComponents2` to get a list of the model's frequency domain process components.

**Note:** `C_GetFrequencyDomainProcessComponents2` has been superseded by `C_GetFrequencyDomainProcessComponents3`. We recommend that any new code you write uses `C_GetFrequencyDomainProcessComponents3`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpCount | int* | OUT | Points to a variable in which the total number of process components is returned. |
| lpFrequencyDomainProcessComponents | TFrequencyDomainProcessComponent2* | OUT | Points to a block of memory to receive the array of process components. To find out how much memory to allocate call `C_GetFrequencyDomainProcessComponents2` passing `NULL` as the `lpFrequencyDomainProcessComponents` parameter and use the value returned in `lpCount` to determine how much memory to allocate. The array must be of length `*lpCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The count is returned via `lpCount`, the components via `lpFrequencyDomainProcessComponents`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainProcessComponents3.md]] -- recommended replacement
- [[C_GetFrequencyDomainResultsProcess.md]] -- gets frequency domain results for a process
- [[TFrequencyDomainProcessComponent2.md]] -- structure describing a process component
