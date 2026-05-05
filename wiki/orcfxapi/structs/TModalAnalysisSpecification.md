---
title: "TModalAnalysisSpecification"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TModalAnalysisSpecification.htm"
source_hash: "8f6070fa818fdf71e274467a31b79e3be9faf10d.html"
topics: ["struct", "modal-analysis", "specification"]
related_functions: ["../c-api/C_CreateModes.md"]
---
# TModalAnalysisSpecification

## Purpose
The `TModalAnalysisSpecification` structure is used to specify a modal analysis calculation in a call to `C_CreateModes`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TModalAnalysisSpecification)` before calling `C_CreateModes`. |
| CalculateShapes | BOOL | Determines whether or not mode shapes are to be calculated. |
| FirstMode | int | Specifies the number of the first mode to be calculated. Modes are numbered from 1 to `DOFcount` where 1 is the fundamental. A value of -1 means the lowest numbered mode (mode 1). If greater than `DOFcount`, interpreted as `DOFcount`. |
| LastMode | int | Specifies the number of the last mode to be calculated. A value of -1 means the highest numbered mode (`DOFcount`). If greater than `DOFcount`, interpreted as `DOFcount`. |
| IncludeCoupledObjects | BOOL | Determines whether or not coupled objects are included in a single line modal analysis. This field is ignored for whole system analyses. |
| AnglesReportedInRadians | BOOL | Determines whether mode shape offsets for rotational degrees of freedom are reported in radians or degrees. |

## Used By
- [[../c-api/C_CreateModes.md|C_CreateModes]]

## Notes
- Modes are numbered from 1 (fundamental) to `DOFcount` (highest frequency).
- Convenience: Set `FirstMode` or `LastMode` to -1 for the first and last mode respectively.
- **Modal mass and modal stiffness are only reported if angles are reported in radians.** This is required to ensure consistency. If angles are not reported in radians, modal mass and stiffness will be `OrcinaNullReal()`.
- `IncludeCoupledObjects` is ignored for whole system analyses.
