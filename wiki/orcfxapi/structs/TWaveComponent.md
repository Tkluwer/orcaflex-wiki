---
title: "TWaveComponent"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TWaveComponent.htm"
source_hash: "5f38eb0b7e4057ad5349224c5ba6ed42d197aa27.html"
topics: [struct, wave, component, wave-train]
related_functions: ["C_GetWaveComponents"]
---
# TWaveComponent

## Purpose
The `TWaveComponent` structure is used to store information about a single wave component. This information is returned from `C_GetWaveComponents`.

## Members
| Name | Type | Description |
|------|------|-------------|
| WaveTrainIndex | int | The index of the wave train to which this component belongs. Zero-based (first wave train has index 0). |
| Frequency | double | The frequency of the wave component. |
| Amplitude | double | The amplitude of the wave component. |
| PhaseLagWrtWaveTrainTime | double | The phase lag of the wave component, measured for the wave crest at the wave origin, in degrees. With respect to the wave train time origin. |
| PhaseLagWrtSimulationTime | double | The phase lag of the wave component, measured for the wave crest at the wave origin, in degrees. With respect to the simulation time origin. |
| WaveNumber | double | The wave number of the wave component, defined as 2*pi/L where L is the wave length. |
| Direction | double | The direction of the wave component, in degrees. Equal to the wave train direction data item in OrcaFlex. |

## See Also
- [[TWaveComponent2]] — successor with frequency interval bounds

## Used By
- [[C_GetWaveComponents]]
