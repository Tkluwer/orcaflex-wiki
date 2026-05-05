---
title: "TWingInstantaneousCalculationData"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TWingInstantaneousCalculationData.htm"
source_hash: "3bb5a6c489c32014c5ed95e574d8dce3224b4f7f.html"
topics: [struct, external-function, wing, instantaneous-calculation]
related_functions: ["TExtFnInfo"]
---
# TWingInstantaneousCalculationData

## Purpose
The `TWingInstantaneousCalculationData` contains information about the instantaneous state of a wing. This information is available for wing angle external functions.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. |
| Position | TVector | The global axes X,Y,Z coordinates of the position of the wing origin relative to the global origin. |
| Orientation | TMatrix | A matrix containing the orientation of the wing, relative to global axes, in row-major order. The rows contain the global axes components of the unit vectors in the wing local x-, y- and z-axes directions. |
| Velocity | TVector | The X,Y,Z components in the global axes directions, of the velocity of the wing origin relative to global. |
| AngularVelocity | TVector | The x,y,z components in the wing axes directions, of the angular velocity of the wing relative to global. Note: given in wing axes, not global axes. |

## Used By
- [[TExtFnInfo]]
