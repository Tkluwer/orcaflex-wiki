---
title: "TWindComponent"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TWindComponent.htm"
source_hash: "00bbe7bd5adc4721b7bd252e0fec2c94df6144cc.html"
topics: [struct, wind, component]
related_functions: ["C_GetWindComponents"]
---
# TWindComponent

## Purpose
The `TWindComponent` structure is used to store information about a single wind component. This information is returned from `C_GetWindComponents`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Frequency | double | The frequency of the wind component. |
| FrequencyLowerBound | double | For random wind (e.g. defined by a frequency spectrum), the lower bound of the frequency interval this component represents. |
| FrequencyUpperBound | double | For random wind, the upper bound of the frequency interval this component represents. |
| Amplitude | double | The amplitude of the wind component. |
| PhaseLagWrtWindTime | double | The phase lag of the wind component, in degrees. With respect to wind time origin. |
| PhaseLagWrtSimulationTime | double | The phase lag of the wind component, in degrees. With respect to simulation time. |

## Used By
- [[C_GetWindComponents]]
