---
title: "TFatigueShear7OutputPointDetails"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueShear7OutputPointDetails.htm"
source_hash: "130bbeb23492d7e8d6053a9593fb8d964f99df8d.html"
topics: ["struct", "fatigue", "shear7", "output-point"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueShear7OutputPointDetails

## Purpose
The `TFatigueShear7OutputPointDetails` structure contains output point details for Shear7 fatigue analysis.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The line arc length of the output point. If the line length has not been defined in the input data this member will be `NaN`. |
| xOverL | double | The output point arc length divided by the line length. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- Used specifically for Shear7 VIV fatigue analysis.
- `Arclength` may be `NaN` if the line length has not been defined in input data.
- `xOverL` provides a normalised position (arclength / line length).
