---
title: "TFatigueOverallDamage"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueOverallDamage.htm"
source_hash: "e8750f029ab0e993c9a4a06d05d0109d52f97e7d.html"
topics: ["struct", "fatigue", "damage", "life"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueOverallDamage

## Purpose
The `TFatigueOverallDamage` structure contains results for overall damage, that is summed over all load cases.

## Members
| Name | Type | Description |
|------|------|-------------|
| Damage | double | The overall damage. |
| Life | double | The life, reported in seconds. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- `Damage` is the total damage summed across all load cases.
- `Life` is reported in seconds.
