---
title: "Friction coefficients data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Frictioncoefficientsdata.htm"
toc_path: "Modelling, data and results"
source_hash: "26b3d2bb933fb0cdf13703c1e67e95f7656e46bb.html"
topics: ["friction", "data", "coefficients", "elastic solids", "supports", "line types", "buoys", "contact"]
entities_referenced: ["Line", "3D Buoy", "6D Buoy", "Elastic Solid", "Support", "Line Type"]
concepts_referenced: ["friction coefficients", "contact friction", "specificity rule", "lateral friction", "axial friction"]
related_pages: ["Frictiontheory.md", "Shapes.md", "Supports,Data.md", "Linedata,Seabed.md", "3Dbuoys,Data.md", "6Dbuoys,Commondata.md"]
last_ingested: "2026-05-05"
---
# Friction coefficients data

## Summary
This page describes the data form used to specify friction coefficients for contact interactions between objects (lines, 3D buoys, 6D buoys) and elastic solids or supports. Unlike seabed friction which is specified per-object, this is a many-to-many mapping handled through four tables (line types, 6D buoys, 3D buoys, support types). The page explains how OrcaFlex resolves ambiguity when multiple rows match the same contact pair, using a specificity rule that prefers more specific entries over generic "(all)" wildcards.

## Key Content

These data are the friction coefficients for contact with either elastic solids or supports. Contact interactions are many-to-many; each elastic solid can come into contact with any number of lines and buoys, and vice versa. The situation with supports is similar, supports can have multiple supported lines, and a line can be supported by many supports. As a result, the specification of these data is more complex than that for seabed friction coefficients.

> **Note:** Friction for contact with elastic solids or with supports is only included during the dynamic simulation, and not in statics.

The data comprise friction coefficients defined in the following tables:

1. **line types** for contact between lines and elastic solids
2. **6D buoys** for contact between 6D buoys and elastic solids
3. **3D buoys** for contact between 3D buoys and elastic solids
4. **support types** for contact between supports and supported lines

### Line types table

The table contains a user-defined number of rows, each containing the following data:

#### Line type, shape

The given friction coefficients will be used for contact between the specified shape and any node which uses the specified line type.

The line type name can also be '(all line types)'. In this case, any node in the model, irrespective of the line type it is based on, will use the given friction coefficients when in contact with the specified shape.

Similarly, and independently of the line type setting, the shape can be '(all shapes)'.

#### Friction coefficients

Lateral and axial friction coefficients. If the axial coefficient is set to ~ then the lateral friction coefficient is used for all directions of motion.

### 6D buoys table and 3D buoys table

These tables are entirely analogous to the line types table. Instead of line types, you specify 3D buoys or 6D buoys, and there is only a single friction coefficient, because buoy friction in OrcaFlex is isotropic.

### Support types table

This table contains a user-defined number of rows, each containing the following data:

#### Support type, line

The given friction coefficients will be used for contact between the specified line and any support which uses the specified support type. Note that *lines* are listed in this table, whereas line *types* are used in the specification of friction with elastic solids.

In much the same way as the line types table above, you can give friction coefficients for '(all support types)' and/or '(all lines)'.

#### Friction coefficients

Lateral and axial friction coefficients. If the axial coefficient is set to ~ then the lateral friction coefficient is used for all directions of motion.

> **Notes:**
> - Friction between lines and elastic solids or between lines and the seabed defines axial and lateral directions using the [[Frictiontheory.md|line nodes]].
> - The axial and lateral directions for friction between lines and supports are defined by the support cylinders. Axial friction resists sliding motion along a support cylinder axis, while lateral friction resists sliding motion that would drag a line over or around a support.

### How the data are interpreted

For the most part it should be clear how the data are interpreted. The exception is when multiple rows specify friction coefficients for the same elastic solid and contacting object.

If a node using 'Line type1' comes into contact with 'Shape1' then OrcaFlex has two choices for friction coefficient since this particular contact matches both rows of the table. OrcaFlex deals with this ambiguity with the rule that the more specific combination is chosen.

A row with named line type and named shape is the most specific combination and the friction coefficients from such an entry will always be chosen over any other entries.

A row with '(all line types)' and '(all shapes)' is the least specific combination and other entries will always be chosen over this.

The other possibilities are:

1. Rows with '(all line types)' and a named shape
2. Rows with a named line type and '(all shapes)'

OrcaFlex regards such rows as equally specific and, to avoid ambiguity, does not allow you to mix rows of type 1 and 2 in the same table. If you do so, OrcaFlex will report the error when you try to run the simulation.

Similarly for multiple rows with identical line type and shape entries, the friction coefficients are not well-defined and OrcaFlex will again report an error.

If no friction coefficients are specified for a particular combination of line type and shape then no friction will be applied to that case.

The data in the remaining tables for 6D buoys, 3D buoys and support types are interpreted in exactly the same way.

## Cross-References

- [[Frictiontheory.md|Friction theory]] -- the underlying Coulomb friction model
- [[Shapes.md|Shapes]] -- elastic solids definition
- [[Supports,Data.md|Supports data]] -- supports modelling
- [[Linedata,Seabed.md|Line data: Seabed]] -- seabed friction specification
- [[3Dbuoys,Data.md|3D buoy data]] -- 3D buoy data form
- [[6Dbuoys,Commondata.md|6D buoy data]] -- 6D buoy data form

The following pages are referenced from this source but have not yet been ingested:
- Supports,Modelling.htm (support cylinders)
