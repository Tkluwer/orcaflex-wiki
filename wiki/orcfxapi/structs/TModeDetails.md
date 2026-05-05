---
title: "TModeDetails"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TModeDetails.htm"
source_hash: "1ab06fa9d159013167b05ae8fb0e21011b820cf1.html"
topics: ["struct", "modal-analysis", "mode", "details"]
related_functions: ["../c-api/C_GetModeDetails.md", "../c-api/C_GetModeDegreeOfFreedomDetails.md", "../c-api/C_GetModeDegreeOfFreedomOwners.md", "../c-api/C_GetModeSummary.md"]
---
# TModeDetails

## Purpose
The `TModeDetails` structure describes the full details of a single mode and is returned from a call to `C_GetModeDetails`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TModeDetails)` before calling `C_GetModeDetails`. |
| ModeNumber | int | The mode number for this mode. The fundamental mode is numbered 1 and the highest frequency mode has mode number `DOFcount`. |
| Period | double | The period of this mode. |
| lpShapeWrtGlobal | double * | Points to an array of length `DOFcount`. The function populates the array with the mode offset of each degree of freedom, reported with respect to global axes. Caller allocates memory. Pass `NULL` if not required. |
| lpShapeWrtLocal | double * | Points to an array of length `DOFcount`. The function populates the array with the mode offset of each degree of freedom, reported with respect to local object axes. Caller allocates memory. Pass `NULL` if not required. |
| ModeType | int | Characterises the mode: `mtNotAvailable`, `mtTransverse`, `mtMostlyTransverse`, `mtInline`, `mtMostlyInline`, `mtAxial`, `mtMostlyAxial`, `mtMixed`, `mtRotational`, `mtMostlyRotational`. `mtNotAvailable` most commonly indicates no relative flow normal to the line. Always `mtNotAvailable` for whole system analyses. |
| PercentageInInlineDirection | double | The mode offset distribution in the inline direction. |
| PercentageInAxialDirection | double | The mode offset distribution in the axial direction. |
| PercentageInTransverseDirection | double | The mode offset distribution in the transverse direction. |
| PercentageInRotationalDirection | double | The mode offset distribution in the rotational direction. |
| Mass | double | The modal mass of this mode. |
| Stiffness | double | The modal stiffness of this mode. |

## Used By
- [[../c-api/C_GetModeDetails.md|C_GetModeDetails]]
- [[../c-api/C_GetModeDegreeOfFreedomDetails.md|C_GetModeDegreeOfFreedomDetails]]
- [[../c-api/C_GetModeDegreeOfFreedomOwners.md|C_GetModeDegreeOfFreedomOwners]]

## Notes
- The caller allocates memory for `lpShapeWrtGlobal` and `lpShapeWrtLocal`; pass `NULL` if not required.
- To discover which elements of the mode shape arrays correspond to particular degrees of freedom, call `C_GetModeDegreeOfFreedomDetails` (and for whole system analysis, `C_GetModeDegreeOfFreedomOwners`).
- If mode shapes have not been calculated (`CalculateShapes` was FALSE in `TModalAnalysisSpecification`), then `lpShapeWrtGlobal` and `lpShapeWrtLocal` are ignored. In this case, use `C_GetModeSummary` instead.
- **Modal mass and modal stiffness are only reported if angles are reported in radians.** Otherwise they will be `OrcinaNullReal()`.
- If `ModeType` is `mtNotAvailable`, the percentage distribution values will be `OrcinaNullReal()`. The rotational value is always `OrcinaNullReal()` for non-torsion lines.
