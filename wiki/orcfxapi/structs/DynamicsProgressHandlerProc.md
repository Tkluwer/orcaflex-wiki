---
title: "DynamicsProgressHandlerProc"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/DynamicsProgressHandlerProc.htm"
source_hash: "d6ca2b2739e432887f4118892440a78e49c50688.html"
topics: [callback, progress, dynamics, simulation]
---
# DynamicsProgressHandlerProc

## Signature
```c
void __stdcall DynamicsProgressHandlerProc(
    TOrcFxAPIHandle ModelHandle,
    double SimulationTime,
    double SimulationStart,
    double SimulationStop,
    BOOL *lpCancel
);
```

## Purpose
Application-defined callback function that processes progress notification during a call to `C_RunSimulation` or `C_RunSimulation2`. Called repeatedly, at frequent intervals, during the simulation.

## Parameters
| Name | Direction | Description |
|------|-----------|-------------|
| ModelHandle | IN | The handle of the model. |
| SimulationTime | IN | The current simulation time. Progress as a percentage can be calculated as: `100 * (SimulationTime - SimulationStart) / (SimulationStop - SimulationStart)`. |
| SimulationStart | IN | The simulation time at the start of the simulation. |
| SimulationStop | IN | The simulation time at which the simulation will be complete. |
| lpCancel | IN/OUT | Points to a `BOOL` variable which determines whether the operation is cancelled -- set this `BOOL` variable non-zero to abort the operation or leave it unchanged to continue. |

## Notes
- This callback is invoked repeatedly during dynamic simulation.
- Use the `SimulationTime`, `SimulationStart`, and `SimulationStop` parameters to compute percentage progress.
- Setting `*lpCancel` to non-zero aborts the simulation.

## See Also
- [[C_ProcessBatchScript]]
- [[C_RunSimulation]]
- [[C_RunSimulation2]]
