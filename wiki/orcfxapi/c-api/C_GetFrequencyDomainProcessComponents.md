---
title: "C_GetFrequencyDomainProcessComponents"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetFrequencyDomainProcessComponents(TOrcFxAPIHandle ModelHandle, int *lpCount, TFrequencyDomainProcessComponent *lpFrequencyDomainProcessComponents, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetFrequencyDomainProcessComponents.htm"
source_hash: "8d66a60b8c26fdee611eda3a39fb6349ca1b79e2.html"
topics: [c-api, frequency-domain, process-components]
related_functions: ["C_GetFrequencyDomainProcessComponents3.md", "C_GetFrequencyDomainResultsProcess.md"]
---
# C_GetFrequencyDomainProcessComponents

## Signature
```c
void C_GetFrequencyDomainProcessComponents(
    TOrcFxAPIHandle ModelHandle,
    int *lpCount,
    TFrequencyDomainProcessComponent *lpFrequencyDomainProcessComponents,
    int *lpStatus
);
```

## Description
Call `C_GetFrequencyDomainProcessComponents` to get a list of the model's frequency domain process components.

**Note:** `C_GetFrequencyDomainProcessComponents` has been superseded by `C_GetFrequencyDomainProcessComponents3`. We recommend that any new code you write uses `C_GetFrequencyDomainProcessComponents3`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpCount | int* | OUT | Points to a variable in which the total number of process components is returned. |
| lpFrequencyDomainProcessComponents | TFrequencyDomainProcessComponent* | OUT | Points to a block of memory to receive the array of process components. To find out how much memory to allocate call `C_GetFrequencyDomainProcessComponents` passing `NULL` as the `lpFrequencyDomainProcessComponents` parameter and use the value returned in `lpCount` to determine how much memory to allocate. The array must be of length `*lpCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The count is returned via `lpCount`, the components via `lpFrequencyDomainProcessComponents`, and status via `lpStatus`. |

## See Also
- [[C_GetFrequencyDomainProcessComponents3.md]] -- recommended replacement
- [[C_GetFrequencyDomainResultsProcess.md]] -- gets frequency domain results for a process
- [[TFrequencyDomainProcessComponent.md]] -- structure describing a process component
