---
title: "Line types: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetypes,Propertiesreport.htm"
toc_path: "Modelling, data and results|Lines|Line types"
source_hash: "pages/37090a5104b2a2d9e6a3b5c242ce2d7d5d6f1130.html"
topics: [line types, properties report, derived values, weight, buoyancy, submerged weight, individual page, all page, data sheet, properties sheet]
entities_referenced: [LineType]
concepts_referenced: [line type properties report, derived values, individual page, all page, weight, buoyancy, submerged weight, displaced mass, submerged mass, diameter to weight ratio]
related_pages: ["Linetypes,Data.md", "Linetypes,Geometry,massexpansiondata.md"]
last_ingested: "2026-05-05"
---
# Line types: Properties report

## Summary
This page documents the line type properties report available from the popup menu on OrcaFlex data forms. The report has two views: an individual page showing derived values (diameter profile, weight, buoyancy, submerged weight, mass, displaced mass, submerged mass, and diameter-to-weight/mass ratios) for a selected line type, and an all page presenting a spreadsheet with data and properties worksheets for all line types.

## Key Content

### Overview

The line type properties report is available from the popup menu on the data form.

### Individual page

The *individual* page reports the following derived values for a selected line type:

#### Diameter profile, profile length (only reported for profiled line types)

The name of the variable data item that defines the profile, and its length.

#### Weight

The force due to gravity acting on the line type's mass.

#### Buoyancy

The weight of water displaced by the line type's volume, based on a nominal water density.

#### Submerged weight

Weight $-$ buoyancy.

#### Mass

The line type's mass.

#### Displaced mass

The mass of water displaced by the line type's volume, based on a nominal water density.

#### Submerged mass

Mass $-$ displaced mass.

#### Diameter to submerged weight ratio

Outer diameter / submerged weight.

#### Diameter to submerged mass ratio

Outer diameter / submerged mass.

> **Note:** For line types with non-zero bore, you must specify the contents density to be used in the calculation of the above properties, since this will affect the properties which involve weight.

#### Used in, contents density

The names and contents densities of each line that uses that line type.

### All page

The *all* page contains a spreadsheet with two worksheets:

1. The **data** sheet echoes the input data for each line type.
2. The **properties** sheet presents a table containing, for each line type, the derived values from the individual page, as described above.

## Cross-References
- Data forms: references `Dataforms.htm`
- Nominal water density: references `Environment,Seadensitydata.htm`
- Line types data form (view modes): references [[Linetypes,Data.md]]
- Geometry, mass & expansion data (outer diameter, bore): references [[Linetypes,Geometry,massexpansiondata.md]]
