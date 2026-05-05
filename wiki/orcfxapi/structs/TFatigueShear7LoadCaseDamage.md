---
title: "TFatigueShear7LoadCaseDamage"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueShear7LoadCaseDamage.htm"
source_hash: "63cc6062826b1de6e127d0473cb01ccdf2d15ab1.html"
topics: ["struct", "fatigue", "shear7", "load-case", "damage"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueShear7LoadCaseDamage

## Purpose
The `TFatigueShear7LoadCaseDamage` structure contains load case damage results for Shear7 fatigue analysis.

## Members
| Name | Type | Description |
|------|------|-------------|
| Damage | double | The load case damage. |
| DamageRate | double | The load case damage rate, reported as damage per second. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- Used specifically for Shear7 VIV fatigue analysis.
- `DamageRate` is given in damage per second.
