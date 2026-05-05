---
title: "Supports: Support type data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Supports,Supporttypedata.htm"
toc_path: "Modelling, data and results|Supports"
source_hash: "8d1ab6080eceec20215e02c6f706a2c16c3b8c77.html"
topics: [supports, support type, geometry, stiffness, friction, contact]
entities_referenced: [Support Type, Support]
concepts_referenced: [support type data, normal stiffness, shear stiffness, friction, support geometry, flat support, V-shaped support, U-shaped support, user-specified support, nonlinear stiffness, variable data]
related_pages: ["Supports,Modelling.md"]
last_ingested: "2026-05-05"
---
# Supports: Support type data

## Summary
This page defines the support type data form, which specifies the geometry and physical properties of the support cylinders that constitute a support. It covers normal stiffness (linear or nonlinear via variable data), shear stiffness (for friction, with ~ option to use normal stiffness), contact diameter, and the four geometry types: Flat, V-shaped, U-shaped, and User-specified. Each geometry type has its own parameters (lengths, angles, segments) that are fully specified.

## Key Content

Support type data define the geometry and physical properties of the support cylinders.

### Normal Stiffness
Can be either linear or nonlinear. For linear stiffness, enter a single stiffness value (reaction force per unit depth of penetration). For nonlinear stiffness, use variable data to define a table of reaction force against depth of penetration.

### Shear Stiffness
Used by the friction calculation. A value of 0 disables friction. A value of ~ tells OrcaFlex to use the value for normal stiffness; if normal stiffness is nonlinear, the value corresponding to zero penetration is used.

To enable friction for this contact, values must be entered on the friction coefficients data form.

Support cylinders define axial and normal friction directions: axial friction resists sliding along a cylinder axis; normal friction resists sliding that would drag a line over or around a support.

### Diameter
The contact diameter of the support cylinders. Circles of this diameter are drawn at the cylinder ends if **draw ends in wire frame view** is selected.

### Geometry
Support cylinder geometry takes one of four forms:

1. **Flat**: a single support cylinder along the support $y$-axis direction.
   - Data: **Length** -- the length of the support cylinder.

2. **V shaped**: two support cylinders in a V configuration. The angle of the "V" is twice the angle the cylinders make with the support $y$-axis direction.
   - Data: **Length** -- length of the support cylinders. **Angle** -- angle between cylinder axes and the support $y$-axis.

3. **U shaped**: three support cylinders in a U configuration: one along the support $y$-axis and two along the support $z$-axis.
   - Data: **Horizontal length** -- length of the horizontal cylinder (defines separation between the $z$-axes of the vertical cylinders). **Vertical length** -- length of the vertical cylinders.

4. **User specified**: an arbitrary number of support cylinders. Positions are defined sequentially by individual cylinder lengths and the angle change between consecutive cylinders.
   - Data: **Support segments** table. For each segment: **length** defines the cylinder length and the start point for the next segment; **angle change** defines the direction change in the support $yz$-plane between this cylinder and the next. The first segment represents a single horizontal cylinder in the support $y$-axis direction. Each subsequent segment represents a *pair* of cylinders placed symmetrically about the support $z$-axis. Set the first segment length to zero if you do not want a horizontal base.

## Cross-References
- [[Supports,Modelling.md|Supports: Modelling]] -- contact model and geometry specification methods
- Variabledata.htm -- variable data for nonlinear stiffness
- Frictiontheory.htm -- friction calculation
- Frictioncoefficientsdata.htm -- friction coefficients
- Preferences.htm -- draw support cylinder axes preference
