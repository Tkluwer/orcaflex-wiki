---
title: "C_GetSimulationTimeToGo"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "double C_GetSimulationTimeToGo(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSimulationTimeToGo.htm"
source_hash: "da858f4e86169ce63ae9e3e602c714cdcfa28541.html"
topics: [c-api, calculation, simulation, time]
related_functions: ["C_RunSimulation.md", "C_RunSimulation2.md", "C_GetSimulationTimeStatus.md"]
---
# C_GetSimulationTimeToGo

## Signature
```c
double C_GetSimulationTimeToGo(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_GetSimulationTimeToGo` to obtain an estimate of the real time remaining before the active simulation is complete.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| double | The real time remaining (in seconds) before the active simulation is complete. If no simulation is currently running then `OrcinaUndefinedReal()` is returned. Likewise, if the simulation has not been running long enough to make a reasonable estimate of the time to go then `OrcinaUndefinedReal()` is returned. |

## Notes
The Unicode function name is `C_GetSimulationTimeToGoW` and the ANSI function name is `C_GetSimulationTimeToGoA`.

## See Also
- [[C_RunSimulation.md]] -- runs a simulation
- [[C_RunSimulation2.md]] -- runs a simulation with extended control
- [[C_GetSimulationTimeStatus.md]] -- gets simulation start, end, and current times
