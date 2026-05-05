---
title: "TConstraintInstantaneousCalculationData"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TConstraintInstantaneousCalculationData.htm"
source_hash: "cc1d99892d9aecf85f0434e29c3633f5a0231505.html"
topics: ["struct", "external-function", "constraint", "instantaneous"]
related_functions: ["../c-api/C_GetTimeHistory2.md", "../c-api/C_RecordExternalFunctionError.md"]
---
# TConstraintInstantaneousCalculationData

## Purpose
The `TConstraintInstantaneousCalculationData` contains information about the instantaneous state of a constraint object. This information is available for applied load external functions for constraint objects.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. |
| InFramePosition | TVector | The global axes X,Y,Z coordinates of the position of the constraint in-frame origin relative to the global origin. |
| InFrameOrientation | TMatrix | A matrix containing the orientation of the constraint in-frame, relative to global axes. The matrix is in row-major order: rows contain the global axes components of the unit vectors in the constraint in-frame local x-, y- and z-axes directions. |
| InFrameVelocity | TVector | The X,Y,Z components in the global axes directions, of the velocity of the constraint in-frame origin relative to global. |
| InFrameAngularVelocity | TVector | The x,y,z components in the constraint in-frame axes directions, of the angular velocity of the constraint in-frame relative to global. Note: This vector is given in constraint in-frame axes components, not global axes components. |
| OutFramePosition | TVector | The global axes X,Y,Z coordinates of the position of the constraint out-frame origin relative to the global origin. |
| OutFrameOrientation | TMatrix | A matrix containing the orientation of the constraint out-frame, relative to global axes. Row-major order: rows contain global axes components of the constraint out-frame local x-, y- and z-axes directions. |
| OutFrameVelocity | TVector | The X,Y,Z components in the global axes directions, of the velocity of the constraint out-frame origin relative to global. |
| OutFrameAngularVelocity | TVector | The x,y,z components in the constraint out-frame axes directions, of the angular velocity of the constraint out-frame relative to global. Note: This vector is given in constraint out-frame axes components, not global axes components. |

## Used By
- Passed via `lpInstantaneousCalculationData` member of [[TExtFnInfo.md|TExtFnInfo]]

## Notes
- Both `InFrameAngularVelocity` and `OutFrameAngularVelocity` are given in their respective frame axes components, not global axes components.
- Provides the full state (position, orientation, velocity, angular velocity) for both in-frame and out-frame of the constraint.
