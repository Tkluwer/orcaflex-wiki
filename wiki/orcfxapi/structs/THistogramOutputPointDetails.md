---
title: "THistogramOutputPointDetails"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/THistogramOutputPointDetails.htm"
source_hash: "ff131223e11c3e35e7d89754a2aa56fa8012cba4.html"
topics: ["struct", "histogram", "output-point"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# THistogramOutputPointDetails

## Purpose
The `THistogramOutputPointDetails` structure contains output point details for histogram calculations.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The line arc length of the output point. |
| RadialPos | int | The radial position of the output point, one of `rpInner`, `rpOuter` or `rpMid`. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- **Superseded**: This structure has been superseded by [[THistogramOutputPointDetails2.md|THistogramOutputPointDetails2]]. New code should use `THistogramOutputPointDetails2`.
- The `rpSpecified` value for `RadialPos` is not supported by this structure. Use `THistogramOutputPointDetails2` instead.
