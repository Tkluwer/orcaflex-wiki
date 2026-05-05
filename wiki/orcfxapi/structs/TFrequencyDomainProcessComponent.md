---
title: "TFrequencyDomainProcessComponent"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFrequencyDomainProcessComponent.htm"
source_hash: "c929877e08a828b63455d53d37e66e11b890b6c7.html"
topics: ["struct", "frequency-domain", "process", "component"]
related_functions: ["../c-api/C_GetFrequencyDomainProcessComponents.md"]
---
# TFrequencyDomainProcessComponent

## Purpose
The `TFrequencyDomainProcessComponent` structure contains the properties of a frequency domain process component. This information is returned from `C_GetFrequencyDomainProcessComponents`.

## Members
| Name | Type | Description |
|------|------|-------------|
| ProcessType | int | One of `iptWave`, `iptWind` or `iptWaveDrift`. Identifies the type of independent process in which this component is contained. |
| ProcessIndex | int | Identifies the independent process in which this component is contained. All components with the same index are from the same independent process. The lowest index value is always zero. |
| Frequency | double | The frequency of the component. |
| FrequencyLowerBound | double | For a component in a spectral process, the component represents a frequency interval. `FrequencyLowerBound` defines this interval. For components not defined by a frequency spectrum, set to `OrcinaUndefinedReal()`. |
| FrequencyUpperBound | double | For a spectral component, defines the upper bound of the frequency interval. Otherwise set to `OrcinaUndefinedReal()`. |

## Used By
- [[../c-api/C_GetFrequencyDomainProcessComponents.md|C_GetFrequencyDomainProcessComponents]]

## Notes
- For non-spectral components (e.g. regular wave, user-specified), `FrequencyLowerBound` and `FrequencyUpperBound` are `OrcinaUndefinedReal()`.
- This is the original version. See [[TFrequencyDomainProcessComponent2.md|TFrequencyDomainProcessComponent2]] for the newer version with phase lag support.
