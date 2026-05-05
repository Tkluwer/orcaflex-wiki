---
title: "C_GetWaveComponents"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetWaveComponents(TOrcFxAPIHandle ModelHandle, int *lpCount, TWaveComponent *lpWaveComponents, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetWaveComponents.htm"
source_hash: "458fbdf86cfac49c855219cbb1f120de6a3c1ed0.html"
topics: [c-api, results, wave-components]
related_functions: ["C_GetWaveComponents2.md"]
---
# C_GetWaveComponents

## Signature
```c
void C_GetWaveComponents(
    TOrcFxAPIHandle ModelHandle,
    int *lpCount,
    TWaveComponent *lpWaveComponents,
    int *lpStatus
);
```

## Description
> **Note**: `C_GetWaveComponents` has been superseded by [[C_GetWaveComponents2.md]]. We recommend that any new code you write uses [[C_GetWaveComponents2.md]].

Call `C_GetWaveComponents` to get a list of wave components used in the model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpCount | int* | OUT | Points to a variable in which the total number of wave components is returned. |
| lpWaveComponents | TWaveComponent* | OUT | Points to a block of memory to receive the array of wave components. To find out how much memory to allocate call `C_GetWaveComponents` passing `NULL` as the `lpWaveComponents` parameter and use the value returned in `lpCount` to determine how much memory to allocate. The array must be of length `*lpCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Wave components are returned via `lpWaveComponents`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetWaveComponentsW` and the ANSI function name is `C_GetWaveComponentsA`.
- This function is superseded by [[C_GetWaveComponents2.md]].

## See Also
- [[TWaveComponent.md]] -- wave component structure
- [[C_GetWaveComponents2.md]] -- recommended function for getting wave components
