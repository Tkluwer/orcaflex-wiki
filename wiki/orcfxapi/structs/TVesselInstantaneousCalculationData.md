---
title: "TVesselInstantaneousCalculationData"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TVesselInstantaneousCalculationData.htm"
source_hash: "ae43dc925582ae41067eeb67712631b8481efdae.html"
topics: [struct, external-function, vessel, instantaneous-calculation]
related_functions: ["TExtFnInfo"]
---
# TVesselInstantaneousCalculationData

## Purpose
The `TVesselInstantaneousCalculationData` contains information about the instantaneous state of a vessel. This information is available for applied load external functions for vessels.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. |
| Position | TVector | Global axes X,Y,Z coordinates of the vessel origin relative to global origin (all motion, including superimposed). |
| Orientation | TMatrix | Orientation of the vessel relative to global axes, in row-major order (all motion, including superimposed). |
| Velocity | TVector | X,Y,Z components in global axes directions, of the velocity of the vessel origin (all motion, including superimposed). |
| AngularVelocity | TVector | x,y,z components in vessel axes directions, of the angular velocity of the vessel. Note: given in vessel axes, not global axes. |
| LFPosition | TVector | Position due to the low frequency part of the primary motion only. Global axes components. |
| LFOrientation | TMatrix | Orientation due to the low frequency part of the primary motion only. |
| LFVelocity | TVector | Velocity due to the low frequency part of the primary motion only. Global axes components. |
| LFAngularVelocity | TVector | Angular velocity due to the low frequency part of the primary motion only. Vessel axes components. |
| WFPosition | TVector | Offset of the vessel origin due to the wave frequency part of the primary motion, relative to its position due to low frequency motion. Expressed in vessel axes directions after only LF motion applied. |
| WFOrientation | TMatrix | Orientation matrix for the wave frequency part, relative to the LF-only orientation. |
| WFVelocity | TVector | Wave frequency part of the translational velocity, expressed in vessel axes directions after only LF motion applied. |
| WFAngularVelocity | TVector | Wave frequency part of the angular velocity, expressed in vessel axes directions after all primary motion applied. Note: different axis convention than WFVelocity. |

## Used By
- [[TExtFnInfo]]
