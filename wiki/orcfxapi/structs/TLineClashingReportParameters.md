---
title: "TLineClashingReportParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TLineClashingReportParameters.htm"
source_hash: "585ced11d5b8f9157fb5d91e7794674590d86a61.html"
topics: ["struct", "report", "line-clashing"]
related_functions: ["../c-api/C_SaveSpreadsheet.md"]
---
# TLineClashingReportParameters

## Purpose
The `TLineClashingReportParameters` structure is used when the `C_SaveSpreadsheet` function is used to save line clashing reports.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TLineClashingReportParameters)` before calling a function with a `TLineClashingReportParameters` parameter. |
| Period | TPeriod | A `TPeriod` structure for the line clashing report. |

## Used By
- [[../c-api/C_SaveSpreadsheet.md|C_SaveSpreadsheet]]

## Notes
- Similar structure to `TAirGapReportParameters` -- both are used with `C_SaveSpreadsheet` for different report types.
