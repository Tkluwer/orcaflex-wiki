---
title: "C_GetDiffractionState"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDiffractionState(TOrcFxAPIHandle DiffractionHandle, int *lpDiffractionState, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDiffractionState.htm"
source_hash: "3b9aed010cd06251d5a6c357c176f1dc32bd34c7.html"
topics: [c-api, diffraction, state, calculation]
related_functions: ["C_CreateDiffraction.md", "C_CalculateDiffraction.md", "C_ResetDiffraction.md"]
---
# C_GetDiffractionState

## Signature
```c
void C_GetDiffractionState(
    TOrcFxAPIHandle DiffractionHandle,
    int *lpDiffractionState,
    int *lpStatus
);
```

## Description
Call `C_GetDiffractionState` to find out what calculation state the diffraction object is currently in.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| DiffractionHandle | TOrcFxAPIHandle | IN | The diffraction handle returned by `C_CreateDiffraction`. |
| lpDiffractionState | int* | OUT | Points to a variable in which the state will be returned. This will be one of the following constants which are defined in `OrcFxAPI.h`: `dsReset` (1), `dsCalculating` (2), `dsCalculationComplete` (3). |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The state is returned via `lpDiffractionState`, and status via `lpStatus`. |

## See Also
- [[C_CreateDiffraction.md]] -- creates a diffraction handle
- [[C_CalculateDiffraction.md]] -- starts a diffraction calculation
- [[C_ResetDiffraction.md]] -- resets the diffraction calculation
