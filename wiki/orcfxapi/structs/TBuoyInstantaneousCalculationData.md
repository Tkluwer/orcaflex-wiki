---
title: "TBuoyInstantaneousCalculationData"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TBuoyInstantaneousCalculationData.htm"
source_hash: "4c2fe8e85220379d51883f3f4fccc62f9fad4078.html"
topics: ["struct", "external-function", "buoy", "instantaneous"]
related_functions: ["../c-api/C_GetTimeHistory2.md", "../c-api/C_RecordExternalFunctionError.md"]
---
# TBuoyInstantaneousCalculationData

## Purpose
The `TBuoyInstantaneousCalculationData` contains information about the instantaneous state of a 6D buoy. This information is available for applied load external functions for 6D Buoys.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. |
| Position | TVector | The global axes X,Y,Z coordinates of the position of the buoy origin relative to the global origin. |
| Orientation | TMatrix | A matrix containing the orientation of the buoy, relative to global axes. The matrix is in row-major order: rows contain the global axes components of the unit vectors in the buoy local x-, y- and z-axes directions. |
| Velocity | TVector | The X,Y,Z components in the global axes directions, of the velocity of the buoy origin relative to global. |
| AngularVelocity | TVector | The x,y,z components in the buoy axes directions, of the angular velocity of the buoy relative to global. Note: This vector is given in buoy axes components, not global axes components. |
| ProportionWet | double | The proportion of the buoy that is submerged in the sea. Value in range 0 to 1. Available for Lumped Buoys only. |
| WettedCentroidPosition | TVector | The buoy local axes coordinates of the centroid of the wetted portion of the buoy, relative to the buoy origin. Available for Lumped Buoys only. |
| FluidVelocity | TVector | The global axes X,Y,Z components of the velocity of the fluid (current and wave combined) relative to global, at the buoy's wetted centroid. Available for Lumped Buoys only. |
| FluidDensity | double | The density of the fluid at the buoy's wetted centroid. If `ProportionWet` is zero then `FluidDensity` is zero. Available for Lumped Buoys only. |

## Used By
- Passed via `lpInstantaneousCalculationData` member of [[TExtFnInfo.md|TExtFnInfo]]

## Notes
- `AngularVelocity` is given in **buoy axes** components, not global axes components.
- `ProportionWet`, `WettedCentroidPosition`, `FluidVelocity`, and `FluidDensity` are only available for Lumped Buoys.
- `FluidDensity` is a mass density and can be used directly in formulae like $\frac{1}{2} \rho A V^2$. OrcaFlex internally uses mass densities so that such formulae can be written in their natural form.
- In US units (length=ft, mass=kp, force=kp), be aware that the standard drag formula $\frac{1}{2} \rho A V^2$ does not give force in kps without converting to mass density ($\rho / g$). This issue does not arise in SI units (m, te, kN) which are a consistent set.
