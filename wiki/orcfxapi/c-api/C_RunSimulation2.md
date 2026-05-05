---
title: "C_RunSimulation2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_RunSimulation2(TOrcFxAPIHandle ModelHandle, TDynamicsProgressHandlerProc DynamicsProgressHandlerProc, const TRunSimulationParameters *lpRunSimulationParameters, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_RunSimulation2.htm"
source_hash: "8fdcfe566152ad326e01f00f33c98bfdb64f0e06.html"
topics: [simulation, run, dynamics, calculation, auto-save]
related_functions: ["C_RunSimulation.md", "C_CalculateStatics.md", "C_GetModelState.md", "C_SaveData.md", "C_SaveSimulation.md"]
---
# C_RunSimulation2

## Signature
```c
void C_RunSimulation2(
    TOrcFxAPIHandle ModelHandle,
    TDynamicsProgressHandlerProc DynamicsProgressHandlerProc,
    const TRunSimulationParameters *lpRunSimulationParameters,
    int *lpStatus
);
```

## Description
Call `C_RunSimulation2` to run an OrcaFlex simulation. This function is the equivalent of selecting **Calculation | Run simulation** from the OrcaFlex menu.

`C_RunSimulation2` is the recommended replacement for `C_RunSimulation` and adds simulation auto-save support via the `TRunSimulationParameters` structure.

**Unicode/ANSI**: The Unicode function name is `C_RunSimulation2W` and the ANSI function name is `C_RunSimulation2A`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| DynamicsProgressHandlerProc | TDynamicsProgressHandlerProc | IN | A callback function to handle progress notifications. If you do not want to receive progress notification pass `NULL`. |
| lpRunSimulationParameters | const TRunSimulationParameters* | IN | Points to a structure holding extra parameters for `C_RunSimulation2`. These parameters are to do with simulation auto save. See `TRunSimulationParameters` for details. If `NULL` is passed for this parameter then simulation auto save is disabled. In this case `C_RunSimulation2` behaves identically to `C_RunSimulation`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. Returns `stOK` even if the simulation goes unstable -- check the model state via `C_GetModelState` afterwards. |

## Remarks
The model must be in the correct state (either `msInStaticState` or `msSimulationStopped`) before calling `C_RunSimulation2`. To find out what state the model is you can call `C_GetModelState`.

The model will be in state `msInStaticState` immediately following a successful call to `C_CalculateStatics`. Following successful calls to `C_ExtendSimulation` or `C_LoadSimulation` the model will be in state `msSimulationStopped`.

If the simulation goes unstable then the simulation will be aborted. When this happens `C_RunSimulation2` exits and returns `stOK` for the status and the model is placed in state `msSimulationStoppedUnstable`. You should test the model state by calling `C_GetModelState`.

## See Also
- [[C_RunSimulation.md]] -- original (deprecated) version
- [[C_CalculateStatics.md]] -- prerequisite statics calculation
- [[C_GetModelState.md]] -- check model state before/after simulation
- [[C_ExtendSimulation.md]] -- extend an existing simulation
- [[C_LoadSimulation.md]] -- load a saved simulation
- [[C_SaveData.md]] -- save model data
- [[C_SaveSimulation.md]] -- save simulation file
- [[DynamicsProgressHandlerProc.md]] -- progress callback prototype
- [[TRunSimulationParameters.md]] -- auto-save parameters struct
