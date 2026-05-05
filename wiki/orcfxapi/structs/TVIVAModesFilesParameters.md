---
title: "TVIVAModesFilesParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TVIVAModesFilesParameters.htm"
source_hash: "88b88b50c183d2a43b164a615eb909abad8d9f67.html"
topics: [struct, viva, modal-analysis, export]
related_functions: ["C_SaveExternalProgramFile"]
---
# TVIVAModesFilesParameters

## Purpose
The `TVIVAModesFilesParameters` structure is used to specify which modes are to be included in the VIVA modes files created by a call to `C_SaveExternalProgramFile`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TVIVAModesFilesParameters)` before calling a function with a `TVIVAModesFilesParameters` parameter. |
| FirstMode | int | The first mode to include. A value of -1 is interpreted as the lowest numbered transverse mode. |
| LastMode | int | The last mode to include. A value of -1 is interpreted as the highest numbered transverse mode. |
| IncludeCoupledObjects | BOOL | Determines whether or not coupled objects are included in the modal analysis. |

## Used By
- [[C_SaveExternalProgramFile]]
