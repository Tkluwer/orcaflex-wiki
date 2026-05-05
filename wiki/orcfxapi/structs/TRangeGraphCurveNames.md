---
title: "TRangeGraphCurveNames"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TRangeGraphCurveNames.htm"
source_hash: "fea9e136786e0d35ef1b935cd40a1ff45d1f476d.html"
topics: [struct, range-graph, curve-names, results]
related_functions: ["C_GetRangeGraphCurveNames", "C_GetRangeGraphCurveNamesCollated", "C_GetRangeGraph4", "C_GetRangeGraphCollated"]
---
# TRangeGraphCurveNames

## Purpose
The `TRangeGraphCurveNames` data structure is used by `C_GetRangeGraphCurveNames` and `C_GetRangeGraphCurveNamesCollated` to obtain display names for the curves returned by calls to `C_GetRangeGraph4` and `C_GetRangeGraphCollated`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TRangeGraphCurveNames)` before calling `C_GetRangeGraphCurveNames`. |
| Min | TCurveName | The display name for the minimum curve. |
| Max | TCurveName | The display name for the maximum curve. |
| Mean | TCurveName | The display name for the mean curve. |
| StdDev | TCurveName | The display name for the standard deviation curve. |
| Upper | TCurveName | The display name for the upper curve. |
| Lower | TCurveName | The display name for the lower curve. |

## Notes
Not all of these curves are meaningful for all range graphs. For example, effective tension results have upper and lower limits defined, but position results have no limits defined. If one of these members is the empty string, that curve is not defined for the given result.

## Unicode and ANSI
The Unicode structure name is `TRangeGraphCurveNamesW` and the ANSI structure name is `TRangeGraphCurveNamesA`.

## Used By
- [[C_GetRangeGraphCurveNames]]
- [[C_GetRangeGraphCurveNamesCollated]]
