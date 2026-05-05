---
title: "TWamitGdfHeader"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TWamitGdfHeader.htm"
source_hash: "a4cb6250faca2b0c5951043719935e3b6afc674c.html"
topics: [struct, wamit, gdf, panel-mesh, export]
related_functions: ["C_SavePanelMesh", "C_SavePanelMeshMem"]
---
# TWamitGdfHeader

## Purpose
This type is used to represent the header for a WAMIT GDF file. This structure is passed to `C_SavePanelMesh` or `C_SavePanelMeshMem` when saving a WAMIT GDF file.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TWamitGdfHeader)`. |
| Header | LPCTSTR | The header text that appears in the first line of the GDF file. |
| Ulen | double | The characteristic length value, output on the second line of the GDF file. |
| Grav | double | The gravitational constant, output on the second line of the GDF file. |
| IsX | int | Whether the x=0 plane is a geometric plane of symmetry: 1 = yes, 0 = no. |
| IsY | int | Whether the y=0 plane is a geometric plane of symmetry: 1 = yes, 0 = no. |

## Symmetry Flags Mapping
| OrcaFlex Constant | IsX | IsY |
|-------------------|-----|-----|
| `msNone` | 0 | 0 |
| `msXZ` | 0 | 1 |
| `msYZ` | 1 | 0 |
| `msXZYZ` | 1 | 1 |

## Unicode and ANSI
The Unicode structure name is `TWamitGdfHeaderW` and the ANSI structure name is `TWamitGdfHeaderA`.

## Used By
- [[C_SavePanelMesh]]
- [[C_SavePanelMeshMem]]
