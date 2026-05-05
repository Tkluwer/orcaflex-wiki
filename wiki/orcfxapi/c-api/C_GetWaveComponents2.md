---
title: "C_GetWaveComponents2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetWaveComponents2(TOrcFxAPIHandle ModelHandle, int *lpCount, TWaveComponent2 *lpWaveComponents, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetWaveComponents2.htm"
source_hash: "2d0fe62404a1609d54a91081ada75e089014435e.html"
topics: [c-api, results, wave-components]
related_functions: ["C_GetWaveComponents.md"]
---
# C_GetWaveComponents2

## Signature
```c
void C_GetWaveComponents2(
    TOrcFxAPIHandle ModelHandle,
    int *lpCount,
    TWaveComponent2 *lpWaveComponents,
    int *lpStatus
);
```

## Description
Call `C_GetWaveComponents2` to get a list of wave components used in the model. This is the recommended function, superseding `C_GetWaveComponents`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpCount | int* | OUT | Points to a variable in which the total number of wave components is returned. |
| lpWaveComponents | TWaveComponent2* | OUT | Points to a block of memory to receive the array of wave components. To find out how much memory to allocate call `C_GetWaveComponents2` passing `NULL` as the `lpWaveComponents` parameter and use the value returned in `lpCount` to determine how much memory to allocate. The array must be of length `*lpCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Wave components are returned via `lpWaveComponents`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetWaveComponents2W` and the ANSI function name is `C_GetWaveComponents2A`.
- This function supersedes `C_GetWaveComponents`.

## See Also
- [[TWaveComponent2.md]] -- wave component structure (v2)
- [[C_GetWaveComponents.md]] -- superseded version
