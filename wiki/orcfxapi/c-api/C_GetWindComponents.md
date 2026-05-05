---
title: "C_GetWindComponents"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetWindComponents(TOrcFxAPIHandle ModelHandle, int *lpCount, TWindComponent *lpWindComponents, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetWindComponents.htm"
source_hash: "a7c5842f75f5a8d943f760c33365a5a58c3ffe2e.html"
topics: [c-api, results, wind-components]
related_functions: []
---
# C_GetWindComponents

## Signature
```c
void C_GetWindComponents(
    TOrcFxAPIHandle ModelHandle,
    int *lpCount,
    TWindComponent *lpWindComponents,
    int *lpStatus
);
```

## Description

Call `C_GetWindComponents` to get a list of wind components used in the model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpCount | int* | OUT | Points to a variable in which the total number of wind components is returned. |
| lpWindComponents | TWindComponent* | OUT | Points to a block of memory to receive the array of wind components. To find out how much memory to allocate call `C_GetWindComponents` passing `NULL` as the `lpWindComponents` parameter and use the value returned in `lpCount` to determine how much memory to allocate. The array must be of length `*lpCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Wind components are returned via `lpWindComponents`, and status via `lpStatus`. |

## See Also
- [[TWindComponent.md]] -- wind component structure
