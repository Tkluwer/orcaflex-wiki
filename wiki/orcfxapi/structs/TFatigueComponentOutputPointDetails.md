---
title: "TFatigueComponentOutputPointDetails"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueComponentOutputPointDetails.htm"
source_hash: "5296bcb36c0029014db0c2813b115b95ee39c21b.html"
topics: ["struct", "fatigue", "output-point", "stress-factor"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueComponentOutputPointDetails

## Purpose
The `TFatigueComponentOutputPointDetails` structure contains output point details for fatigue analysis using the stress factor damage calculation or the externally calculated stress damage calculation.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The line arc length of the output point. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- A minimal structure with only the arclength position of the output point.
- Used for stress factor and externally calculated stress damage calculations.
