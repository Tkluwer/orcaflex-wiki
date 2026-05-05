---
title: "Compound object properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Compoundobjectpropertiesreport.htm"
toc_path: "Modelling, data and results"
source_hash: "9d044e9c4fe8973dde4fbe63bfdf031332cd11e8.html"
topics: [objects, properties, compound, mass, volume, centre of mass, inertia, buoyancy]
entities_referenced: [Line, Link, Winch, Constraint, Shape, Vessel, Line Stiffener, Spar Buoy, Towed Fish]
concepts_referenced: [compound object properties, rigid body assumption, centre of mass, mass moments of inertia, centre of volume, centre of wetted volume, partial submergence, instantaneous positions]
related_pages: ["3Dbuoys,Propertiesreport.md"]
last_ingested: "2026-05-05"
---
# Compound object properties report

## Summary
This page describes the compound object properties report, available from the model browser popup menu (and included in a line's properties report). It aggregates mass, volume, buoyancy, and inertia properties for a selected set of objects, assuming they are connected as a single rigid body. Important exclusions are documented: links, winches, constraints, and shapes contribute nothing; vessels and line stiffeners prevent the report entirely. Properties are reported using instantaneous object positions. Key formulas for centre of mass, mass moments of inertia, centre of volume, and centre of wetted volume are provided.

## Key Content

### Overview
The compound object properties report is available from the popup menu on the model browser, and reports properties for the selected objects or groups. It is also included in the properties report for an individual line.

The reported properties are based on an assumption that the objects are connected together in such a way as to move as a single rigid body. No attempt is made by OrcaFlex to verify whether or not that assumption is valid. It is your responsibility to ensure that the selected objects are appropriately chosen.

### Objects That Do Not Contribute
- **Links, winches, constraints**: have no mass or volume. They can be included but contribute nothing.
- **Shapes**: have no mass, and while they have well-defined volume, that volume is never used to generate buoyancy force, so shapes contribute nothing.
- **Vessels** have well-defined mass, but their buoyancy is treated differently. Compound properties are not reported if a vessel is included.
- **Line stiffeners** are implemented in a way that makes it difficult to calculate compound properties, so compound properties are not reported if a line stiffener is included.

### Notes
- Centre of mass and mass moments of inertia are reported using the instantaneous object positions (in the current model state). These positions can change from reset state, to static state, and during dynamics, and the values reported reflect those changes.
- Wetted volume properties are also reported using instantaneous positions, and can account for partial submergence. However, other properties related to volume and buoyancy are reported assuming complete submergence.
- Inertia contributions due to flooding of spar buoy or towed fish hollow cylinders are not accounted for.
- Compression due to bulk modulus effects is not accounted for.

### Reported Properties

**Weight**: The force due to gravity acting on the mass of the objects.

**Buoyancy**: The weight of water displaced by the volume of the objects, based on nominal water density.

**Submerged weight**: Weight $-$ buoyancy.

**Mass**: The total mass of the objects.

**Displaced mass**: The mass of water displaced by the volume of the objects, based on nominal water density.

**Submerged mass**: Mass $-$ displaced mass.

**Centre of mass**:
$$\frac{\displaystyle \sum_i m_i \vec{p}^\mathrm{m}_i}{\displaystyle \sum_i m_i}$$
where $m_i$ and $\vec{p}^\mathrm{m}_i$ are the masses and centres of mass of the objects. Reported with respect to the axes of an object selected on the properties form.

**Mass moments of inertia**: The total rotational inertia of the objects, acting about the compound centre of mass, reported as a tensor with respect to the axes of the selected object.

**Volume**: The total volume of the objects.

**Centre of volume**:
$$\frac{\displaystyle \sum_i v_i \vec{p}^\mathrm{v}_i}{\displaystyle \sum_i v_i}$$
where $v_i$ and $\vec{p}^\mathrm{v}_i$ are the volumes and centres of volume. Reported with respect to the axes of the selected object.

**Wetted volume**: The total wetted volume of the objects.

**Centre of wetted volume**:
$$\frac{\displaystyle \sum_i \bar{v}_i \bar{\vec{p}}^\mathrm{v}_i}{\displaystyle \sum_i \bar{v}_i}$$
where $\bar{v}_i$ and $\bar{\vec{p}}^\mathrm{v}_i$ are the wetted volumes and centres of wetted volume. Reported with respect to the axes of the selected object.

## Cross-References
- [[3Dbuoys,Propertiesreport.md|3D buoys: Properties report]] -- similar report for individual 3D buoys
- Modelbrowser.htm -- model browser, object properties
- Linedata,Propertiesreport.htm -- line properties report
- Links.htm -- links
- Winches.md -- winches
- Constraints.htm -- constraints
- Shapes.md -- shapes
- Vessels.md -- vessels
- Attachments,Stiffeners.htm -- line stiffeners
- Environment,Seadensitydata.htm -- nominal water density
