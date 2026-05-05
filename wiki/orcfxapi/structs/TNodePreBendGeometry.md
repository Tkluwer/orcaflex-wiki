---
title: "TNodePreBendGeometry"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TNodePreBendGeometry.htm"
source_hash: "7371543a72f2eab69adeae4b49e27e760b81d3a4.html"
topics: [struct, line, pre-bend, geometry]
related_functions: ["C_GetNodePreBendGeometry"]
---
# TNodePreBendGeometry

## Purpose
The `TNodePreBendGeometry` structure is used to store information about a line's unstressed position as determined by the pre-bend data. This information is returned from `C_GetNodePreBendGeometry`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Arclength | double | The reference arclength of the node. |
| Pos | TVector | The global axes X,Y,Z coordinates of the position of the node origin relative to the global origin. |
| Orientation | TMatrix | A matrix containing the orientation of the node, relative to global axes. The matrix is in row-major order. The first 3 elements (first row) are the global axes components of the node local x-direction, the next 3 (second row) are the global axes components of the node local y-direction, and the last 3 (third row) are the global axes components of the node local z-direction. |
| Attitude | TVector | The Euler angles, in degrees, using the azimuth, declination and gamma convention, which represent the orientation matrix. |

## Used By
- [[C_GetNodePreBendGeometry]]
