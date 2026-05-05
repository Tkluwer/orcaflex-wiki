---
title: "TFatigueHomogeneousPipeOutputPointDetails"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TFatigueHomogeneousPipeOutputPointDetails.htm"
source_hash: "d16e6830b15bcf7e5fabbc3c018b92d469140336.html"
topics: ["struct", "fatigue", "homogeneous-pipe", "output-point"]
related_functions: ["../c-api/C_GetFatigueOutput.md"]
---
# TFatigueHomogeneousPipeOutputPointDetails

## Purpose
The `TFatigueHomogeneousPipeOutputPointDetails` structure contains output point details for homogeneous pipe fatigue analysis.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The line arc length of the output point. |
| SNCurveIndex | int | The index of the SN curve used for this output point. |
| RadialPos | int | The radial position of the output point, one of `rpInner`, `rpOuter` or `rpMid`. |
| SCF | double | The stress concentration factor of the output point. |
| ThicknessCorrectionFactor | double | The thickness correction factor of the output point. |

## Used By
- [[../c-api/C_GetFatigueOutput.md|C_GetFatigueOutput]]

## Notes
- **Superseded**: This structure has been superseded by [[TFatigueHomogeneousPipeOutputPointDetails2.md|TFatigueHomogeneousPipeOutputPointDetails2]]. New code should use `TFatigueHomogeneousPipeOutputPointDetails2`.
- The `rpSpecified` value for `RadialPos` is not supported by this structure. Use `TFatigueHomogeneousPipeOutputPointDetails2` instead.
