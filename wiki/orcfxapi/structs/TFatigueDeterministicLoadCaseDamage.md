---
title: "TFatigueDeterministicLoadCaseDamage"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueDeterministicLoadCaseDamage.htm"
source_hash: "98ea405487729da1c8afdd603a633968c881af13.html"
topics: ["struct", "fatigue", "deterministic", "load-case", "damage"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueDeterministicLoadCaseDamage

## Purpose
The `TFatigueDeterministicLoadCaseDamage` structure contains load case damage results for deterministic fatigue analysis.

## Members
| Name | Type | Description |
|------|------|-------------|
| MinResponse | double | The minimum value of the response variable. For homogeneous pipe fatigue the response variable is ZZ stress, for mooring fatigue the response variable is tension, etc. |
| MaxResponse | double | The maximum value of the response variable. |
| MeanResponse | double | The mean value of the response variable. |
| Damage | double | The load case damage. |
| DamageRate | double | The load case damage rate, reported as damage per second. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- The response variable depends on the fatigue analysis type (e.g. ZZ stress for homogeneous pipe, tension for mooring).
- `DamageRate` is given in damage per second.
