---
title: "TPanelMeshImportOptions"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TPanelMeshImportOptions.htm"
source_hash: "1052e05babfe5538289ae080db3404641bbf82d2.html"
topics: [struct, panel-mesh, import, diffraction]
related_functions: ["C_CreatePanelMesh2"]
---
# TPanelMeshImportOptions

## Purpose
The `TPanelMeshImportOptions` structure is used to specify import options in a call to `C_CreatePanelMesh2`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TPanelMeshImportOptions)` before calling `C_CreatePanelMesh2`. |
| Format | int | The panel mesh file format. One of: `mfWamitGdf` (1), `mfWamitFdf` (2), `mfWamitCsf` (3), `mfNemohDat` (4), `mfHydrostarHst` (5), `mfAqwaDat` (6), `mfSesamFem` (7), `mfGmshMsh` (8), `mfWavefrontObj` (9). |
| Scale | double | The imported vertices are scaled by this value on import. Useful for converting between different length units. Pass 1 to import the mesh without scaling. |
| BodyNumber | int | For mesh files that contain multiple bodies, the number of the body to import. Pass 1 for single body mesh files. |
| IncludeDryPanels | BOOL | Determines whether all panels will be imported (both wet diffracting panels and dry panels), or just the panels that are specified as being wet. |

## Used By
- [[C_CreatePanelMesh2]]
