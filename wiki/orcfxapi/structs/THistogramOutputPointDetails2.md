---
title: "THistogramOutputPointDetails2"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/THistogramOutputPointDetails2.htm"
source_hash: "b6a1c83f0065c54a0e8fb7a0cbdda9e1207f57e7.html"
topics: ["struct", "histogram", "output-point"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# THistogramOutputPointDetails2

## Purpose
The `THistogramOutputPointDetails2` structure contains output point details for histogram calculations. This is the recommended version, superseding `THistogramOutputPointDetails`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The line arc length of the output point. |
| RadialPos | int | The radial position of the output point, one of `rpInner`, `rpOuter`, `rpMid` or `rpSpecified`. |
| r | double | The specified radius value, used only when `RadialPos` is `rpSpecified`. For other values of `RadialPos` this member's value is undefined. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- This is the recommended structure for new code (supersedes `THistogramOutputPointDetails`).
- Adds support for `rpSpecified` radial position and the `r` member for specifying a custom radius.
- When `RadialPos` is not `rpSpecified`, the `r` member value is undefined.
