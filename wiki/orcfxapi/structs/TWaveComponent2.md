---
title: "TWaveComponent2"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TWaveComponent2.htm"
source_hash: "3a5df94f92eeb1db9bbb11f22f4c7dab1487c0ae.html"
topics: [struct, wave, component, wave-train]
related_functions: ["C_GetWaveComponents2"]
---
# TWaveComponent2

## Purpose
The `TWaveComponent2` structure is used to store information about a single wave component. This is the successor to [[TWaveComponent]] and is returned from `C_GetWaveComponents2`. It adds frequency interval bounds for random wave trains.

## Members
| Name | Type | Description |
|------|------|-------------|
| WaveTrainIndex | int | The index of the wave train to which this component belongs. Zero-based (first wave train has index 0). |
| Frequency | double | The frequency of the wave component. |
| FrequencyLowerBound | double | For random wave trains (e.g. defined by a frequency spectrum), the lower bound of the frequency interval this component represents. For regular waves or user-specified components, set to `OrcinaUndefinedReal()`. |
| FrequencyUpperBound | double | For random wave trains, the upper bound of the frequency interval this component represents. For regular waves or user-specified components, set to `OrcinaUndefinedReal()`. |
| Amplitude | double | The amplitude of the wave component. |
| PhaseLagWrtWaveTrainTime | double | The phase lag of the wave component, measured for the wave crest at the wave origin, in degrees. With respect to the wave train time origin. |
| PhaseLagWrtSimulationTime | double | The phase lag of the wave component, measured for the wave crest at the wave origin, in degrees. With respect to the simulation time origin. |
| WaveNumber | double | The wave number of the wave component, defined as 2*pi/L where L is the wave length. |
| Direction | double | The direction of the wave component, in degrees. Equal to the wave train direction data item in OrcaFlex. |

## Used By
- [[C_GetWaveComponents2]]
