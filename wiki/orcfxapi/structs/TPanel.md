---
title: "TPanel"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TPanel.htm"
source_hash: "4d4557f8eaca29aa81036079ad386794345b4de2.html"
topics: [struct, panel, diffraction, mesh]
related_functions: ["C_GetPanels"]
---
# TPanel

## Purpose
This type is used to represent a diffraction body panel. Each panel is an array of 4 vertices.

## Definition
```c
typedef TVector TPanel[4];
```

## Notes
A `TPanel` is simply an array of 4 `TVector` elements, each representing a vertex of the quadrilateral panel in 3D space.

## Used By
- [[C_GetPanels]]
