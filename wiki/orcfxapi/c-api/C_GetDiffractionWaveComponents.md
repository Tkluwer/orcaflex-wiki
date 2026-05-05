---
title: "C_GetDiffractionWaveComponents"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDiffractionWaveComponents(TOrcFxAPIHandle DiffractionHandle, int *lpCount, TDiffractionWaveComponent *lpWaveComponents, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDiffractionWaveComponents.htm"
source_hash: "cc73019b7a8e516e22a10068f4cd91e6454613c5.html"
topics: [c-api, diffraction, wave-components]
related_functions: ["C_CreateDiffraction.md"]
---
# C_GetDiffractionWaveComponents

## Signature
```c
void C_GetDiffractionWaveComponents(
    TOrcFxAPIHandle DiffractionHandle,
    int *lpCount,
    TDiffractionWaveComponent *lpWaveComponents,
    int *lpStatus
);
```

## Description
Call `C_GetDiffractionWaveComponents` to get a list of wave components used in an OrcaWave model.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpCount | int* | OUT | Points to a variable in which the total number of wave components is returned. |
| lpWaveComponents | TDiffractionWaveComponent* | OUT | Points to a block of memory to receive the array of wave components. To find out how much memory to allocate call `C_GetDiffractionWaveComponents` passing `NULL` as the `lpWaveComponents` parameter and use the value returned in `lpCount` to determine how much memory to allocate. The array must be of length `*lpCount`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The count is returned via `lpCount`, the components via `lpWaveComponents`, and status via `lpStatus`. |

## See Also
- [[C_CreateDiffraction.md]] -- creates a diffraction handle
- [[TDiffractionWaveComponent.md]] -- structure describing a wave component
