---
title: "TTurbineInstantaneousCalculationData"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TTurbineInstantaneousCalculationData.htm"
source_hash: "7d7cb71472790e35b58d4545fef5a67ebf44f9d1.html"
topics: [struct, external-function, turbine, instantaneous-calculation]
related_functions: ["TExtFnInfo"]
---
# TTurbineInstantaneousCalculationData

## Purpose
The `TTurbineInstantaneousCalculationData` contains information about the instantaneous state of a turbine object. This information is available for external functions for turbine objects.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. |
| GeneratorAngVel | double | The angular velocity of the generator shaft. |
| MainShaftAngVel | double | The angular velocity of the main shaft. |
| BladeCount | int | The number of blades on the turbine. |
| BladePitchAngle | double | The blade pitch angle, in radians. |
| RotorAngle | double | The angle between the hub frame and the turbine frame, in the range 0 to 2*pi radians. Or equivalently, the angle between blade 1's z-axis direction, projected onto the turbine xy-plane, and the turbine local x-direction. |
| HorizontalHubWindSpeed | double | The magnitude of the X,Y components in the global axes directions, of the wind velocity, measured at the hub (i.e. the turbine frame origin), and relative to global. |
| HubRelativeWindVelocity | TVector | The X,Y,Z components in the global axes directions, of the wind velocity, measured at the hub, and relative to the hub. |
| TurbinePosition | TVector | The global axes X,Y,Z coordinates of the position of the turbine origin relative to the global origin. |
| TurbineOrientation | TMatrix | A matrix containing the orientation of the turbine, relative to global axes, in row-major order. The rows contain the global axes components of the unit vectors in the turbine local x-, y- and z-axes directions. |
| TurbineVelocity | TVector | The X,Y,Z components in the global axes directions, of the velocity of the turbine origin relative to global. |
| TurbineAngularVelocity | TVector | The x,y,z components in the turbine axes directions, of the angular velocity of the turbine relative to global. Note: given in turbine axes, not global axes. |
| TurbineAcceleration | TVector | The X,Y,Z components in the global axes directions, of the acceleration of the turbine origin relative to global. |
| TurbineAngularAcceleration | TVector | The x,y,z components in the turbine axes directions, of the angular acceleration of the turbine relative to global. Note: given in turbine axes, not global axes. |

## Used By
- [[TExtFnInfo]]
