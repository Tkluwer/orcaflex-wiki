---
title: "TDiffractionPanelGeometry"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TDiffractionPanelGeometry.htm"
source_hash: "53e0ec9a430f0759a73fcf1c5833207224cae2eb.html"
topics: ["struct", "diffraction", "panel", "geometry"]
related_functions: ["../c-api/C_GetDiffractionOutput.md"]
---
# TDiffractionPanelGeometry

## Purpose
The `TDiffractionPanelGeometry` data structure contains geometry information for a diffraction panel.

## Members
| Name | Type | Description |
|------|------|-------------|
| ObjectId | int | Identifies the object that owns the panel. A value of -1 identifies the damping lid, otherwise this is a zero based index into the list of included bodies. |
| Vertices | TPanel | The coordinates of the 4 vertices of the panel. If the panel is a triangular panel then the coordinates of the final vertex (i.e. `Vertices[3]`) are NAN. |
| Centroid | TVector | The coordinates of centroid of the panel. |
| Normal | TVector | The unit normal of the panel (pointing out of the water). |
| Area | double | The area of the panel. |
| MeshFilePanelIndex | int | Identifies the source data (in a mesh file) from which the panel is derived. These are one-based indices into the panels that are imported from each mesh file. |
| PanelType | int | Identifies the type of panel. Can be one of: `ptBody`, `ptDampingLid` or `ptDipole`. |

## Used By
- [[../c-api/C_GetDiffractionOutput.md|C_GetDiffractionOutput]]

## Notes
- Panels may be quadrilateral (4 vertices) or triangular (3 vertices + NAN for the 4th).
- `MeshFilePanelIndex` uses one-based indexing matching the mesh view in OrcaWave.
- The normal points out of the water.
