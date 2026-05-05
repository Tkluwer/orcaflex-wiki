---
title: "C_PauseSimulation"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_PauseSimulation(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_PauseSimulation.htm"
source_hash: "77dc844e0b5adf68ee7fa1584777a21066148f65.html"
topics: [simulation, pause, calculation]
related_functions: ["C_GetModelState.md", "C_GetSimulationComplete.md", "C_RunSimulation.md", "C_RunSimulation2.md", "DynamicsProgressHandlerProc.md"]
---
# C_PauseSimulation

## Signature
```c
void C_PauseSimulation(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_PauseSimulation` to pause a simulation whilst it is running.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
This function can only be called when the model is in `msRunningSimulation` state. The model state can be obtained by calling `C_GetModelState`.

The model will only be in this state while calls to `C_RunSimulation` or `C_RunSimulation2` are being executed. Because of this the natural time to call `C_PauseSimulation` is from the `DynamicsProgressHandlerProc` which is called repeatedly during the execution of `C_RunSimulation` or `C_RunSimulation2`.

## See Also
- [[C_GetModelState.md]] — get the current model state
- [[C_GetSimulationComplete.md]] — check if simulation has completed
- [[C_RunSimulation.md]] — run a simulation
- [[C_RunSimulation2.md]] — run a simulation with auto-save
- [[DynamicsProgressHandlerProc.md]] — callback for dynamics progress notifications
