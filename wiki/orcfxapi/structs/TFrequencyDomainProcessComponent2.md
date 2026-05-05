---
title: "TFrequencyDomainProcessComponent2"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFrequencyDomainProcessComponent2.htm"
source_hash: "17b2b14af62fa9f2ab8fb58757e4747829ae6496.html"
topics: ["struct", "frequency-domain", "process", "component"]
related_functions: ["../c-api/C_GetFrequencyDomainProcessComponents2.md"]
---
# TFrequencyDomainProcessComponent2

## Purpose
The `TFrequencyDomainProcessComponent2` structure contains the properties of a frequency domain process component. This information is returned from `C_GetFrequencyDomainProcessComponents2`.

## Members
| Name | Type | Description |
|------|------|-------------|
| ProcessType | int | One of `iptWave`, `iptWind`, `iptWaveDrift` or `iptLFIdentifier`. Identifies the type of independent process. The `iptLFIdentifier` type is non-physical and is only added after a solve at low-frequency, combined linearisation solution frequencies when the number of physical wave frequency and low-frequency components are the same. It is used internally by the API. |
| ProcessIndex | int | Identifies the independent process in which this component is contained. All components with the same index are from the same independent process. The lowest index value is always zero. |
| Frequency | double | The frequency of the component. |
| FrequencyLowerBound | double | For a component in a spectral process, the component represents a frequency interval. `FrequencyLowerBound` defines this interval. For components not defined by a frequency spectrum, set to `OrcinaUndefinedReal()`. |
| FrequencyUpperBound | double | For a spectral component, defines the upper bound of the frequency interval. Otherwise set to `OrcinaUndefinedReal()`. |
| PhaseLagWrtSimulationTime | double | The phase lag of the component in degrees, with respect to the simulation time origin. For `iptWave`: phase lag to the time the wave crest passes the global origin. For `iptWind`: phase lag to the time of peak velocity. For `iptWaveDrift`: random phase lag assigned using the wave drift load component seed. Only used for synthesis of time histories. |

## Used By
- [[../c-api/C_GetFrequencyDomainProcessComponents2.md|C_GetFrequencyDomainProcessComponents2]]

## Notes
- This is the newer version adding phase lag support and `iptLFIdentifier` process type.
- `PhaseLagWrtSimulationTime` is only used for the synthesis of time histories.
- The `iptLFIdentifier` type is non-physical and used internally.
