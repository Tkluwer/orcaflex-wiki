---
title: "C_GetSimulationComplete"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetSimulationComplete(TOrcFxAPIHandle ModelHandle, BOOL *lpSimulationComplete, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSimulationComplete.htm"
source_hash: "6c951975463090b1f89ded01cc697c2dff4313a6.html"
topics: [c-api, calculation, simulation]
related_functions: ["C_GetModelState.md", "C_RunSimulation.md", "C_RunSimulation2.md", "C_PauseSimulation.md", "C_ExtendSimulation.md"]
---
# C_GetSimulationComplete

## Signature
```c
void C_GetSimulationComplete(
    TOrcFxAPIHandle ModelHandle,
    BOOL *lpSimulationComplete,
    int *lpStatus
);
```

## Description
Call `C_GetSimulationComplete` to find out whether an OrcaFlex simulation has completed.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpSimulationComplete | BOOL* | OUT | Points to a boolean variable in which the function's result is stored. If the simulation is complete then this variable is set to a non-zero value. If the simulation has not completed then the variable is set to zero. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The completion status is returned via `lpSimulationComplete`, and status via `lpStatus`. |

## Remarks
A simulation will only be reported as complete when the model is in `msSimulationStopped` state. The model state can be obtained by calling [[C_GetModelState.md]].

However, there is a situation in which the model is in `msSimulationStopped` state and yet the simulation is reported as *not complete*. This occurs when the simulation is paused. Paused simulations arise in the following ways:

1. A call to [[C_PauseSimulation.md]] has been made during a simulation.
2. A completed simulation has been extended by calling [[C_ExtendSimulation.md]].
3. A simulation which has been paused and saved in OrcaFlex is subsequently loaded by calling [[C_LoadSimulation.md]].

## Notes
The Unicode function name is `C_GetSimulationCompleteW` and the ANSI function name is `C_GetSimulationCompleteA`.

## See Also
- [[C_ExtendSimulation.md]] -- extends a simulation
- [[C_GetModelState.md]] -- gets the model state
- [[C_LoadSimulation.md]] -- loads a simulation file
- [[C_PauseSimulation.md]] -- pauses a running simulation
- [[C_RunSimulation.md]] -- runs a simulation
- [[C_RunSimulation2.md]] -- runs a simulation with extended control
