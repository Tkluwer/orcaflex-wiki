---
title: "TArclengthRange"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TArclengthRange.htm"
source_hash: "2359162749280d8ec49c0f01b191bfceed93a3bc.html"
topics: ["struct", "range-graph", "arclength"]
related_functions: ["../c-api/C_GetRangeGraphNumOfPoints3.md", "../c-api/C_GetRangeGraph4.md"]
---
# TArclengthRange

## Purpose
The `TArclengthRange` data structure is used to specify arclength ranges for range graph results functions. It is used when calling `C_GetRangeGraphNumOfPoints3` and `C_GetRangeGraph4`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TArclengthRange)` before calling a function with a `TArclengthRange` parameter. |
| Mode | int | Can be one of: `armEntireRange` -- range graph results will be produced for the entire arclength range; `armSpecifiedArclengths` -- range graph results will be produced for arclengths between `FromArclength` and `ToArclength`; `armSpecifiedSections` -- range graph results will be produced for sections between `FromSection` and `ToSection`. |
| FromArclength | double | Only used when Mode equals `armSpecifiedArclengths`. A value of `OrcinaDefaultReal()` is interpreted to mean the beginning of the line. |
| ToArclength | double | Only used when Mode equals `armSpecifiedArclengths`. A value of `OrcinaDefaultReal()` is interpreted to mean the end of the line. |
| FromSection | int | Only used when Mode equals `armSpecifiedSections`. A value <= 0 is interpreted to mean the beginning of the line. |
| ToSection | int | Only used when Mode equals `armSpecifiedSections`. A value <= 0 is interpreted to mean the end of the line. |

## Used By
- [[../c-api/C_GetRangeGraphNumOfPoints3.md|C_GetRangeGraphNumOfPoints3]]
- [[../c-api/C_GetRangeGraph4.md|C_GetRangeGraph4]]

## Notes
- Three modes are available: entire range, specified arclengths, or specified sections.
- `OrcinaDefaultReal()` can be used to indicate line endpoints for `FromArclength`/`ToArclength`.
