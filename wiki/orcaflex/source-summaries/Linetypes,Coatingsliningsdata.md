---
title: "Line types: Coatings & linings data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetypes,Coatingsliningsdata.htm"
toc_path: "Modelling, data and results|Lines|Line types"
source_hash: "pages/7d39516b5050923821a62c0e09e844cec1dcfc2b.html"
topics: [coatings, linings, homogeneous pipe, line types, thickness, material density, multiple layers, variable data]
entities_referenced: [LineType, HomogeneousPipe]
concepts_referenced: [coatings, linings, multiple-layers, variable-data, material-density, outer-diameter, inner-diameter, drag-diameters, contact-diameter]
related_pages: ["Linetypes,Data.md", "Linetypes,Geometry,massexpansiondata.md", "Homogeneouspipe.md"]
last_ingested: "2026-05-05"
---
# Line types: Coatings & linings data

## Summary
This page documents the coatings and linings data available on the line type data form for homogeneous pipe line types only. Coatings and linings are used to model the additional mass and displacement of concrete coatings, plastic linings, etc. on steel pipes. They contribute mass, weight, and displacement, and modify the pipe's inner and outer diameters, but contribute no additional structural strength and are assumed not to be load bearing. Single layers can be specified directly on the data form; multiple layers require variable data sources.

## Key Content

### Overview

Coatings and linings are available for homogeneous pipe only.

They are typically used with steel pipes to model the additional mass and displacement of concrete coatings, plastic linings etc. They contribute mass, weight and displacement, and modify the pipe's inner and outer diameters. However, they contribute no additional structural strength and are assumed not to be load bearing. The stress diameters used in calculating stress results are those of the underlying pipe.

### Thickness and material density

The **thickness** is the physical dimension of the coating or lining. For a coating the outer diameter, contact diameter and drag diameters are all increased by twice the coating thickness. Similarly the pipe's inner diameter is reduced by twice the lining thickness, which has the effect of reducing the contents mass and weight.

The **material density** is used, together with the thickness, to calculate the additional mass and weight of the coating or lining.

### Multiple layers

The data on the line type data form only allow single coating or lining layers to be specified. It is, however, also possible to apply multiple layers of coatings or linings by defining **coatings or linings** variable data sources, which are then referenced by the thickness data on the line type data form.

These data sources specify a list of layers defined by thickness and material density. The layers are listed in the order of application. In other words the first layer is immediately adjacent to the pipe, the second layer is next to the first layer, and so on.

## Cross-References
- [[Linetypes,Data.md|Line types: Data]] -- parent line types data form and homogeneous pipe category
- [[Linetypes,Geometry,massexpansiondata.md|Line types: Geometry, mass & expansion data]] -- diameters modified by coatings/linings
- [[Homogeneouspipe.md|Homogeneous pipe]] -- homogeneous pipe modelling
- Variable data: references `Variabledata.htm` (variable data sources for multiple layers)
- Line type stress data: references [[Linetypes,Stressdata.md|stress diameters]]
