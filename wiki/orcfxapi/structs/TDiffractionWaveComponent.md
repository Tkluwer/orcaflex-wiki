---
title: "TDiffractionWaveComponent"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TDiffractionWaveComponent.htm"
source_hash: "8312b4c6d01e812d4cebced3619905eee56af2a3.html"
topics: ["struct", "diffraction", "wave", "component"]
related_functions: ["../c-api/C_GetDiffractionWaveComponents.md"]
---
# TDiffractionWaveComponent

## Purpose
The `TDiffractionWaveComponent` structure is used to store information about a single wave component. This information is returned from `C_GetDiffractionWaveComponents`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Frequency | double | The frequency of the wave component. |
| FrequencyLowerBound | double | For a random wave, the component represents a frequency interval. `FrequencyLowerBound` defines the lower bound of this interval. Otherwise (user-specified components) set to `OrcinaUndefinedReal()`. |
| FrequencyUpperBound | double | For a random wave, defines the upper bound of the frequency interval. Otherwise (user-specified components) set to `OrcinaUndefinedReal()`. |
| Amplitude | double | The amplitude of the wave component. |
| WaveNumber | double | The wave number of the wave component. This is defined as $2 \pi / L$ where $L$ is the wave length for this component. |
| Direction | double | The direction of the wave component measured in degrees, relative to the sea state direction during an OrcaWave drag linearisation calculation. |

## Used By
- [[../c-api/C_GetDiffractionWaveComponents.md|C_GetDiffractionWaveComponents]]

## Notes
- For user-specified components, `FrequencyLowerBound` and `FrequencyUpperBound` are set to `OrcinaUndefinedReal()`.
- For random wave components, the bounds define a frequency interval.
- Direction is relative to the sea state direction during OrcaWave drag linearisation.
