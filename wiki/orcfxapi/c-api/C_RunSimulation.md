---
title: "C_RunSimulation"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_RunSimulation(TOrcFxAPIHandle ModelHandle, TDynamicsProgressHandlerProc DynamicsProgressHandlerProc, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_RunSimulation.htm"
source_hash: "b0b882c8a830b63fad0bcd20c74abf07279f0f38.html"
topics: [simulation, run, dynamics, calculation, deprecated]
related_functions: ["C_RunSimulation2.md", "C_CalculateStatics.md", "C_GetModelState.md", "C_SaveData.md", "C_SaveSimulation.md"]
---
# C_RunSimulation

> **Note:** `C_RunSimulation` has been superseded by `C_RunSimulation2`. We recommend that any new code you write uses `C_RunSimulation2`.

## Signature
```c
void C_RunSimulation(
    TOrcFxAPIHandle ModelHandle,
    TDynamicsProgressHandlerProc DynamicsProgressHandlerProc,
    int *lpStatus
);
```

## Description
Call `C_RunSimulation` to run an OrcaFlex simulation. This function is the equivalent of selecting **Calculation | Run simulation** from the OrcaFlex menu.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| DynamicsProgressHandlerProc | TDynamicsProgressHandlerProc | IN | A callback function to handle progress notifications. If you do not want to receive progress notification pass `NULL`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. Returns `stOK` even if the simulation goes unstable -- check the model state via `C_GetModelState` afterwards. |

## Remarks
The model must be in the correct state (either `msInStaticState` or `msSimulationStopped`) before calling `C_RunSimulation`. To find out what state the model is you can call `C_GetModelState`.

The model will be in state `msInStaticState` immediately following a successful call to `C_CalculateStatics`. Following successful calls to `C_ExtendSimulation` or `C_LoadSimulation` the model will be in state `msSimulationStopped`.

If the simulation goes unstable then the simulation will be aborted. When this happens `C_RunSimulation` exits and returns `stOK` for the status and the model is placed in state `msSimulationStoppedUnstable`. You should test the model state by calling `C_GetModelState`.

## See Also
- [[C_RunSimulation2.md]] -- preferred replacement with auto-save support
- [[C_CalculateStatics.md]] -- prerequisite statics calculation
- [[C_GetModelState.md]] -- check model state before/after simulation
- [[C_ExtendSimulation.md]] -- extend an existing simulation
- [[C_LoadSimulation.md]] -- load a saved simulation
- [[C_SaveData.md]] -- save model data
- [[C_SaveSimulation.md]] -- save simulation file
