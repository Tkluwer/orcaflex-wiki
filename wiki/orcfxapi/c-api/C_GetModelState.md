---
title: "C_GetModelState"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetModelState(TOrcFxAPIHandle ModelHandle, int *lpModelState, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetModelState.htm"
source_hash: "640b1cd9e10e01969250835e2e79141f943d7298.html"
topics: [c-api, model, state, calculation]
related_functions: ["C_CalculateStatics.md", "C_ResetModel.md", "C_RunSimulation.md", "C_RunSimulation2.md"]
---
# C_GetModelState

## Signature
```c
void C_GetModelState(
    TOrcFxAPIHandle ModelHandle,
    int *lpModelState,
    int *lpStatus
);
```

## Description
Call `C_GetModelState` to find out what calculation state the model is currently in.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpModelState | int* | OUT | Points to a variable in which the model state will be returned. This will be one of the following constants which are defined in `OrcFxAPI.h`: `msReset` (1), `msCalculatingStatics` (2), `msInStaticState` (3), `msRunningSimulation` (4), `msSimulationStopped` (5), `msSimulationStoppedUnstable` (6). |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The model state is returned via `lpModelState`, and status via `lpStatus`. |

## See Also
- [[C_CalculateStatics.md]] -- calculates statics
- [[C_ResetModel.md]] -- resets the model
- [[C_RunSimulation.md]] -- runs a simulation
- [[C_RunSimulation2.md]] -- runs a simulation with extended control
