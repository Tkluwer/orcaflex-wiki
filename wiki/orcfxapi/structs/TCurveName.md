---
title: "TCurveName"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TCurveName.htm"
source_hash: "7020cdf4c12910cb4ced2acd61dfc26049166eea.html"
topics: ["struct", "string", "graph", "curve"]
related_functions: ["../c-api/C_GetRangeGraphCurveNames.md", "../c-api/C_GetRangeGraphCurveNamesCollated.md"]
---
# TCurveName

## Purpose
`TCurveName` is a string representing the display name for a graph curve.

## Members
`typedef TCHAR TCurveName[30];`

This is a fixed-length character array of 30 TCHAR elements. It is not a struct with named members but a typedef for a string buffer.

## Used By
- [[TRangeGraphCurveNames.md|TRangeGraphCurveNames]]
- [[../c-api/C_GetRangeGraphCurveNames.md|C_GetRangeGraphCurveNames]]
- [[../c-api/C_GetRangeGraphCurveNamesCollated.md|C_GetRangeGraphCurveNamesCollated]]

## Notes
- Unicode and ANSI: The Unicode type name is `TCurveNameW` and the ANSI type name is `TCurveNameA`.
- Fixed length of 30 TCHAR elements.
