---
title: "TTimeSteps"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TTimeSteps.htm"
source_hash: "fac80178aff64f081f8c1eccbe59ac5f00370fdb.html"
topics: [struct, time-step, simulation, recommendation]
related_functions: ["C_GetRecommendedTimeSteps"]
---
# TTimeSteps

## Purpose
The `TTimeSteps` structure stores the results of a call to `C_GetRecommendedTimeSteps`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TTimeSteps)` before calling `C_GetRecommendedTimeSteps`. |
| InnerTimeStep | double | The recommended inner time step. |
| OuterTimeStep | double | The recommended outer time step. |

## Used By
- [[C_GetRecommendedTimeSteps]]
