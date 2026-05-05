---
title: "TExternallyCalculatedImposedMotionStructValue"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TExternallyCalculatedImposedMotionStructValue.htm"
source_hash: "b88c08a4690817d6d49c2f8777c91ce7a9ca9884.html"
topics: ["struct", "external-function", "imposed-motion", "vessel", "constraint"]
related_functions: ["../c-api/C_RecordExternalFunctionError.md"]
---
# TExternallyCalculatedImposedMotionStructValue

## Purpose
`TExternallyCalculatedImposedMotionStructValue` is the data structure used to represent the calculated value for a vessel primary motion external function, or a constraint imposed motion external function. The value is passed in the `lpStructValue` field of `TExtFnInfo`.

The fields in this structure define, in 6 degrees of freedom, the position, velocity and acceleration of a child-frame relative to a parent-frame:
- For vessel primary motion: parent-frame = global axes, child-frame = vessel primary axes.
- For constraint imposed motion: parent-frame = constraint in-frame, child-frame = constraint out-frame.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. This member is set by OrcaFlex before it calls the external function. This member must not be altered. |
| Position | TVector | The position of the child-frame, relative to and with respect to the parent-frame. |
| Orientation | TMatrix | A 3 by 3 matrix containing the orientation of the child-frame, relative to the parent-frame. The rows of this matrix are unit vectors in the child-frame axes directions, expressed as vector components with respect to the axes of the parent-frame. |
| Velocity | TVector | The velocity of the child-frame, relative to and with respect to the parent-frame. |
| AngularVelocity | TVector | The angular velocity of the child-frame, relative to the parent-frame, but reported with respect to the axes of the child-frame. |
| Acceleration | TVector | The acceleration of the child-frame, relative to and with respect to the parent-frame. |
| AngularAcceleration | TVector | The angular acceleration of the child-frame, relative to the parent-frame, but reported with respect to the axes of the child-frame. |

## Used By
- Passed via `lpStructValue` member of [[TExtFnInfo.md|TExtFnInfo]]

## Notes
- `Size` is set by OrcaFlex before calling the external function and must not be altered.
- `AngularVelocity` and `AngularAcceleration` are reported with respect to child-frame axes.
- Used for both vessel primary motion and constraint imposed motion external functions.
