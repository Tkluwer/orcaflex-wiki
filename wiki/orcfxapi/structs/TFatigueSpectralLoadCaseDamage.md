---
title: "TFatigueSpectralLoadCaseDamage"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueSpectralLoadCaseDamage.htm"
source_hash: "e84ef2e06f6003861ccaeeb360fc188ecc9bfbbc.html"
topics: ["struct", "fatigue", "spectral", "load-case", "damage"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueSpectralLoadCaseDamage

## Purpose
The `TFatigueSpectralLoadCaseDamage` structure contains load case damage results for spectral fatigue analysis.

## Members
| Name | Type | Description |
|------|------|-------------|
| MeanResponse | double | The mean value of the response variable. For homogeneous pipe fatigue the response variable is ZZ stress, for mooring fatigue the response variable is tension, etc. |
| Damage | double | The load case damage. |
| DamageRate | double | The load case damage rate, reported as damage per second. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- Used for spectral (frequency domain) fatigue analysis.
- The response variable depends on the fatigue analysis type.
- `DamageRate` is given in damage per second.
