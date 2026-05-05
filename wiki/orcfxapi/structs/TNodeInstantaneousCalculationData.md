---
title: "TNodeInstantaneousCalculationData"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TNodeInstantaneousCalculationData.htm"
source_hash: "fa4c8100efd0cfaa360426c686e66a38bfa77ce0.html"
topics: [struct, external-function, line, node, instantaneous-calculation]
related_functions: ["TExtFnInfo"]
---
# TNodeInstantaneousCalculationData

## Purpose
Contains information about the instantaneous state of a node in an OrcaFlex line. This information is available for bend stiffness, axial stiffness, torsional stiffness and applied load external functions.

Note: Some of the fields are noted as being not available for nodes at end A or end B. For such fields values of `NaN` are used in these cases.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. |
| Position | TVector | The global axes X,Y,Z coordinates of the position of the node origin relative to the global origin. |
| NodeOrientation | TMatrix | A matrix containing the orientation of the node, relative to global axes. The matrix is in row-major order. The first 3 elements (first row) are the global axes components of the node local x-direction, the next 3 (second row) are the global axes components of the node local y-direction, and the last 3 (third row) are the global axes components of the node local z-direction. |
| OrientationIn | TMatrix | Orientation matrix of the segment closer to end A, relative to global axes, in the same form as `NodeOrientation`. For the node at end A this is the end orientation. |
| OrientationOut | TMatrix | Orientation matrix of the segment closer to end B, relative to global axes, in the same form as `NodeOrientation`. For the node at end B this is the end orientation. |
| Velocity | TVector | The X,Y,Z components in the global axes directions, of the velocity of the node origin relative to global. |
| AngularVelocity | TVector | The x,y,z components in the node axes directions, of the angular velocity of the node relative to global. Note: this vector is given in node axes components, **not** global axes components. |
| AlphaIn | double | The angle change, in radians, between the incoming segment direction and the node's axial direction. Any pre-bend is excluded. |
| AlphaOut | double | The angle change, in radians, between the outgoing segment direction and the node's axial direction. Any pre-bend is excluded. |
| CurvatureIn | TVector2 | A vector with magnitude equal to AlphaIn divided by half the unstretched length of the preceding segment. The vector's direction is normal to the node's in plane of bending. Given with respect to the node's local in axes (defined by `OrientationIn`). First component = local x component of curvature, second component = local y component of curvature. Third component is zero by definition hence `TVector2`. Not available for the node at end A. Any pre-bend is excluded. |
| CurvatureOut | TVector2 | Defined similarly to `CurvatureIn`. Not available for the node at end B. Any pre-bend is excluded. |
| NodeArcLength | double | The arclength of the node. |
| MidSegArcLengthIn | double | The arclength of the mid-segment point for the segment on the end A side of the node. Not available for the node at end A. |
| MidSegArcLengthOut | double | The arclength of the mid-segment point for the segment on the end B side of the node. Not available for the node at end B. |
| SegmentStrain | double | The total mean axial strain of the outgoing segment, as a simple ratio (not percentage). Corresponds to the total mean axial strain in OrcaFlex line tension calculations. Stretched length includes contributions from all possible sources of strain. Not available for the node at end B. |
| SegmentTwist | double | The twist, in radians, for the outgoing segment. Not available when the line does not include torsion, or for the node at end B. |

## Used By
- [[TExtFnInfo]]

## See Also
- [[Nativeexternalfunctions,Instantaneouscalculationdata]] — Instantaneous Calculation Data concept
- [[Externallycalculatedaxialstiffness]] — Axial Stiffness external function
- [[Externallycalculatedbendstiffness]] — Bend Stiffness external function
- [[Externallycalculatedtorsionalstiffness]] — Torsional Stiffness external function
