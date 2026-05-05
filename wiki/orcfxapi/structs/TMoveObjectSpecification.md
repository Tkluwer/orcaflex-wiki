---
title: "TMoveObjectSpecification"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TMoveObjectSpecification.htm"
source_hash: "5c1db392eee8da2496c1ddf1544c319802249ef6.html"
topics: ["struct", "move", "object", "manipulation"]
related_functions: ["../c-api/C_MoveObjects.md"]
---
# TMoveObjectSpecification

## Purpose
The `TMoveObjectSpecification` data structure is used to specify how to move the objects in a call to `C_MoveObjects`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TMoveObjectSpecification)` before calling a function with a `TMoveObjectSpecification` parameter. |
| MoveSpecifiedBy | int | Specifies the type of move to perform. Can be `sbDisplacement`, `sbPolarDisplacement`, `sbNewPosition`, `sbHorizontalRotation` or `sbGeneralRotation`. |
| Displacement | TVector | Only used when `MoveSpecifiedBy` is `sbDisplacement`. A vector, with respect to global axes, that specifies the displacement applied to each point. |
| PolarDisplacementDirection | double | Only used when `MoveSpecifiedBy` is `sbPolarDisplacement`. The azimuth direction measured in degrees, relative to global axes, of the polar displacement. |
| PolarDisplacementDistance | double | Only used when `MoveSpecifiedBy` is `sbPolarDisplacement`. The distance of the polar displacement applied to each point. |
| NewPositionReferencePoint | TMoveObjectPoint | Only used when `MoveSpecifiedBy` is `sbNewPosition`. Each point will be offset so that this reference point is moved to `NewPosition`. Must be in the points list passed to `C_MoveObjects`. |
| NewPosition | TVector | Only used when `MoveSpecifiedBy` is `sbNewPosition`. The target position for the reference point. |
| RotationAngle | double | Only used for `sbHorizontalRotation` or `sbGeneralRotation`. The rotation angle measured in degrees. |
| RotationCentre | TVector | Only used for `sbHorizontalRotation` or `sbGeneralRotation`. The centre point about which rotation occurs. |
| RotationAxisAzimuth | double | Only used for `sbGeneralRotation`. The azimuth of the rotation axis measured in degrees. Not used for `sbHorizontalRotation`. |
| RotationAxisDeclination | double | Only used for `sbGeneralRotation`. The declination of the rotation axis measured in degrees. Not used for `sbHorizontalRotation`. |

## Used By
- [[../c-api/C_MoveObjects.md|C_MoveObjects]]
- [[TMoveObjectPoint.md|TMoveObjectPoint]]

## Notes
- Five move types: displacement, polar displacement, new position, horizontal rotation, and general rotation.
- `sbHorizontalRotation`: rotates in the horizontal plane about `RotationCentre`. `RotationCentre.Z`, `RotationAxisAzimuth` and `RotationAxisDeclination` are not used.
- `sbGeneralRotation`: rotates around a specified axis defined by azimuth and declination, passing through `RotationCentre`.
- `sbNewPosition`: the reference point specified by `NewPositionReferencePoint` MUST be in the list of points passed to `C_MoveObjects`.
