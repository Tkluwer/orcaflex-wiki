---
title: "TSimulationTimeStatus"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TSimulationTimeStatus.htm"
source_hash: "85ce052bb32b3b09099a07bee7298ba11c3e1db5.html"
topics: [struct, simulation, time, status]
related_functions: ["C_GetSimulationTimeStatus"]
---
# TSimulationTimeStatus

## Purpose
The `TSimulationTimeStatus` structure stores the results of a call to `C_GetSimulationTimeStatus`.

## Members
| Name | Type | Description |
|------|------|-------------|
| StartTime | double | The time at which the simulation starts, the beginning of the build-up period. |
| StopTime | double | The time at which the simulation is complete, the end of the last simulation stage. |
| CurrentTime | double | The current or instantaneous time of the simulation. If a simulation has not started then this time will be `OrcinaUndefinedReal()`. |

## Used By
- [[C_GetSimulationTimeStatus]]
