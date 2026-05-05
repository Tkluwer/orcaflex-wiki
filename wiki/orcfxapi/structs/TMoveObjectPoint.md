---
title: "TMoveObjectPoint"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TMoveObjectPoint.htm"
source_hash: "d42bd3c614b15931f2ed8112e5dd689611fcbdb0.html"
topics: ["struct", "move", "object", "manipulation"]
related_functions: ["../c-api/C_MoveObjects.md"]
---
# TMoveObjectPoint

## Purpose
The `TMoveObjectPoint` data structure specifies a point to be moved by a call to `C_MoveObjects`.

## Members
| Name | Type | Description |
|------|------|-------------|
| ObjectHandle | TOrcFxAPIHandle | The handle to the object to be moved. |
| PointIndex | int | Identifies which point on the object is to be moved. |

### PointIndex values by object type
| Object Type | PointIndex values |
|-------------|-------------------|
| Lines | 1 = end A, 2 = end B. Mid-line connections: 3, 4, etc. Spline control points follow sequentially. |
| Links | 1 = end A, 2 = end B. |
| Winches | Identifies the winch connection point. |
| Turbines | 1 = turbine frame; 2 = tower end A; 3 = tower end B (if tower influence used). |
| Vessels, 3D buoys, 6D buoys, shapes, constraints | Must be set to 1 (only one movable point). |

## Used By
- [[../c-api/C_MoveObjects.md|C_MoveObjects]]
- [[TMoveObjectSpecification.md|TMoveObjectSpecification]]

## Notes
- The meaning of `PointIndex` depends on the object type.
- Vessel, buoy, shape, and constraint objects only have one movable point (index must be 1).
- For lines, mid-line connections and spline control points are numbered sequentially after end B (point 2).
