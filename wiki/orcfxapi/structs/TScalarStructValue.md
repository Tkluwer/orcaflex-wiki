---
title: "TScalarStructValue"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TScalarStructValue.htm"
source_hash: "052a0c559256aa3050c67c40991ffcc3363c4d19.html"
topics: [struct, external-function, turbine, single-dof, motion]
related_functions: ["TExtFnInfo"]
---
# TScalarStructValue

## Purpose
`TScalarStructValue` is the data structure used to represent a single degree of freedom motion external function. The value is passed in the `lpStructValue` field of [[TExtFnInfo]].

The fields in this structure define the value, velocity and acceleration of a child-coordinate relative to a parent-coordinate:
- For turbine generator motion, it defines the rotation of the generator, about the turbine's z-axis, relative to the turbine.
- For turbine blade pitch motion, it defines the rotation of the blade root, about the blade's z-axis, relative to the blade fitting frame.

Note: The blade pitch angle, for which a positive value defines an anticlockwise rotation about the blade z-axis as you look along it, is contrary to the usual OrcaFlex convention.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. This member is set by OrcaFlex before it calls the external function. Must not be altered. |
| Value | double | The value of the degree of freedom, e.g. the blade pitch angle. |
| Velocity | double | The first time derivative of value. |
| Acceleration | double | The second time derivative of value. |

## Used By
- [[TExtFnInfo]]
