---
title: "TAirGapReportParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TAirGapReportParameters.htm"
source_hash: "5d5d95ee0742284cf2e78bd585ff8f94ddb0bc2c.html"
topics: ["struct", "report", "air-gap"]
related_functions: ["../c-api/C_SaveSpreadsheet.md"]
---
# TAirGapReportParameters

## Purpose
The `TAirGapReportParameters` structure is used when the `C_SaveSpreadsheet` function is used to save air gap reports.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TAirGapReportParameters)` before calling a function with a `TAirGapReportParameters` parameter. |
| Period | TPeriod | A `TPeriod` structure for the air gap report. |

## Used By
- [[../c-api/C_SaveSpreadsheet.md|C_SaveSpreadsheet]]

## Notes
- This struct is passed as a parameter to `C_SaveSpreadsheet` when requesting air gap report output.
