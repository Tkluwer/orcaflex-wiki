---
title: "TFatigueMooringOutputPointDetails"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueMooringOutputPointDetails.htm"
source_hash: "d4af7303c8f50e7cf0b0f7f95ebdc65e45f8b5c1.html"
topics: ["struct", "fatigue", "mooring", "output-point"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueMooringOutputPointDetails

## Purpose
The `TFatigueMooringOutputPointDetails` structure contains output point details for mooring fatigue analysis.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The line arc length of the output point. |
| TNCurveIndex | int | The index of the TN curve used for this output point. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- Uses TN curves (tension-number of cycles) rather than SN curves for mooring fatigue.
