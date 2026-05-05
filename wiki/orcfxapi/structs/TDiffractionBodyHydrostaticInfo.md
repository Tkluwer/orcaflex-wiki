---
title: "TDiffractionBodyHydrostaticInfo"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TDiffractionBodyHydrostaticInfo.htm"
source_hash: "b47e3c348511159ba807aaedc1ac787addd71cfa.html"
topics: ["struct", "diffraction", "hydrostatic", "body"]
related_functions: ["../c-api/C_GetDiffractionOutput.md"]
---
# TDiffractionBodyHydrostaticInfo

## Purpose
The `TDiffractionBodyHydrostaticInfo` data structure contains hydrostatic results for a diffraction analysis body.

## Members
| Name | Type | Description |
|------|------|-------------|
| Volume | double | The volume of water displaced by the body. |
| CentreOfBuoyancy | TVector | The centre of buoyancy in body coordinates. |
| Mass | double | The mass of the body. |
| CentreOfMass | TVector | The centre of mass in body coordinates. |
| RestoringMatrix | TMatrix6 | The hydrostatic stiffness matrix of the body in body coordinates. |
| InertiaMatrix | TMatrix6 | The full inertia matrix for rigid-body motion relative to the body origin. The bottom right submatrix is the 3 by 3 inertia tensor. |
| Awp | double | Water plane area: the total area of the free surface that is enclosed by all the body waterlines. |
| Lxx | double | The second moment of area with respect to the body axes of the free surface that is enclosed by all the body waterlines. |
| Lyy | double | The second moment of area with respect to the body axes of the free surface that is enclosed by all the body waterlines. |
| Lxy | double | The second moment of area with respect to the body axes of the free surface that is enclosed by all the body waterlines. |
| CentreOfFloatation | TVector2 | The centre of floatation in body coordinates, i.e. the centroid of the free surface that is enclosed by all the body waterlines. |
| MeanHydrostaticForce | TVector | The mean hydrostatic load in body coordinates, i.e. the sum of the weight and the load due to hydrostatic water pressure in the absence of waves. |
| MeanHydrostaticMoment | TVector | The mean hydrostatic moment in body coordinates. |
| Position | TVector | The position of the body origin in global coordinates. |

## Used By
- [[../c-api/C_GetDiffractionOutput.md|C_GetDiffractionOutput]]

## Notes
- All coordinates are in body coordinates unless specified otherwise.
- The restoring matrix and inertia matrix are 6x6 matrices represented by `TMatrix6`.
- `CentreOfFloatation` uses `TVector2` (2D vector for the horizontal plane).
