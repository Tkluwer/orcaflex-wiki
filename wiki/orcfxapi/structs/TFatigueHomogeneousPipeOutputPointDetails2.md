---
title: "TFatigueHomogeneousPipeOutputPointDetails2"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueHomogeneousPipeOutputPointDetails2.htm"
source_hash: "01ad390bb42b841737b6e63001628a5da2cd5180.html"
topics: ["struct", "fatigue", "homogeneous-pipe", "output-point"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueHomogeneousPipeOutputPointDetails2

## Purpose
The `TFatigueHomogeneousPipeOutputPointDetails2` structure contains output point details for homogeneous pipe fatigue analysis. This is the recommended version, superseding `TFatigueHomogeneousPipeOutputPointDetails`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The line arc length of the output point. |
| SNCurveIndex | int | The index of the SN curve used for this output point. |
| RadialPos | int | The radial position of the output point, one of `rpInner`, `rpOuter`, `rpMid` or `rpSpecified`. |
| r | double | The specified radius value, used only when `RadialPos` is `rpSpecified`. For other values of `RadialPos` this member's value is undefined. |
| SCF | double | The stress concentration factor of the output point. |
| ThicknessCorrectionFactor | double | The thickness correction factor of the output point. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- This is the recommended structure for new code (supersedes `TFatigueHomogeneousPipeOutputPointDetails`).
- Adds support for `rpSpecified` radial position and the `r` member for specifying a custom radius.
- When `RadialPos` is not `rpSpecified`, the `r` member value is undefined.
