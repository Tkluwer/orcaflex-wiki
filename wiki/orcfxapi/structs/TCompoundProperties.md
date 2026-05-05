---
title: "TCompoundProperties"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TCompoundProperties.htm"
source_hash: "1811bafdcd70d6b79b95181cf841a94636d06d3f.html"
topics: ["struct", "mass", "volume", "compound"]
related_functions: ["../c-api/C_GetCompoundProperties.md"]
---
# TCompoundProperties

## Purpose
The `TCompoundProperties` structure represents the compound properties of a collection of objects.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TCompoundProperties)` before calling a function with a `TCompoundProperties` parameter. |
| Mass | double | The total mass of the objects. |
| CentreOfMass | TVector | The centre of mass of the objects, with respect to the axes of the reference object. |
| MassMomentOfInertia | TMatrix | The mass moment of inertia of the objects, reported as a tensor, with respect to the axes of the reference object, through the centre of mass. |
| Volume | double | The total volume of the objects. |
| CentreOfVolume | TVector | The centre of volume of the objects, with respect to the axes of the reference object. |
| WettedVolume | double | The total volume of the objects. |
| CentreOfWettedVolume | TVector | The centre of wetted volume of the objects, with respect to the axes of the reference object. |

## Used By
- [[../c-api/C_GetCompoundProperties.md|C_GetCompoundProperties]]

## Notes
- All positions and moments are reported with respect to the axes of the reference object.
- The mass moment of inertia is reported through the centre of mass.
