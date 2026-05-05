---
title: "TShear7MdsFileParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TShear7MdsFileParameters.htm"
source_hash: "2af83e7acf1f64f4b439b4d55f9cc39c4ea70404.html"
topics: [struct, shear7, modal-analysis, export]
related_functions: ["C_SaveExternalProgramFile"]
---
# TShear7MdsFileParameters

## Purpose
The `TShear7MdsFileParameters` structure is used to specify which modes are to be included in a SHEAR7 `.mds` file created by a call to `C_SaveExternalProgramFile`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TShear7MdsFileParameters)` before calling a function with a `TShear7MdsFileParameters` parameter. |
| FirstMode | int | The first mode to include in the `.mds` file. A value of -1 is interpreted as the lowest numbered transverse (or inline) mode. |
| LastMode | int | The last mode to include in the `.mds` file. A value of -1 is interpreted as the highest numbered transverse (or inline) mode. |
| IncludeCoupledObjects | BOOL | Determines whether or not coupled objects are included in the modal analysis. |

## Notes
- "Transverse" means the modal analysis classifies the mode as either Transverse or Mostly Transverse. "Inline" means the modal analysis classifies the mode as either Inline or Mostly Inline. Whether transverse or inline modes are exported is determined by the setting of the Response data item on the SHEAR7 data form.
- These members are interpreted in exactly the same way as the `FirstMode` and `LastMode` parameters to the `SHEAR7MdsFile` batch script command.

## Used By
- [[C_SaveExternalProgramFile]]
