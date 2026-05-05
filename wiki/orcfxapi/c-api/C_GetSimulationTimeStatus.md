---
title: "C_GetSimulationTimeStatus"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "double C_GetSimulationTimeStatus(TOrcFxAPIHandle ModelHandle, TSimulationTimeStatus *lpSimulationTimeStatus, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetSimulationTimeStatus.htm"
source_hash: "fc88efb5df77cafe4945770212f54a16c2bdec75.html"
topics: [c-api, calculation, simulation, time]
related_functions: ["C_RunSimulation.md", "C_RunSimulation2.md", "C_GetSimulationTimeToGo.md"]
---
# C_GetSimulationTimeStatus

## Signature
```c
double C_GetSimulationTimeStatus(
    TOrcFxAPIHandle ModelHandle,
    TSimulationTimeStatus *lpSimulationTimeStatus,
    int *lpStatus
);
```

## Description
Call `C_GetSimulationTimeStatus` to obtain:
- The time at which the simulation starts, the beginning of the build-up period.
- The time at which the simulation is complete, the end of the last simulation stage.
- The current or instantaneous time of the simulation.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpSimulationTimeStatus | TSimulationTimeStatus* | OUT | Points to a variable in which the simulation times will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| double | The return value is not documented as having specific meaning beyond what is returned in the `TSimulationTimeStatus` structure. |

## Notes
The Unicode function name is `C_GetSimulationTimeStatusW` and the ANSI function name is `C_GetSimulationTimeStatusA`.

## See Also
- [[TSimulationTimeStatus.md]] -- structure containing simulation time status values
- [[C_GetSimulationTimeToGo.md]] -- gets the real time remaining
