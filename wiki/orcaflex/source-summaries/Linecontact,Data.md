---
title: "Line contact: Data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linecontact,Data.htm"
toc_path: "Modelling, data and results|Lines|Line contact"
source_hash: "8e59c76f4b7feb4d8a318a156ae9342d7a3fb9fe.html"
topics: [line-contact, data, penetrators, stiffness, friction, relationships, containment]
entities_referenced: ["Line"]
concepts_referenced: ["line-contact", "penetrators", "splined-line", "penetrating-line", "contact-stiffness", "friction", "containment", "penetrator-discretisation"]
related_pages: ["Linecontact,Modelling.md", "Variabledata.md", "Frictiontheory.md"]
last_ingested: "2026-05-05"
---
# Line contact: Data

## Summary
This page documents the data form for line contact in OrcaFlex, covering the Relationships page (which specifies the contact between pairs of lines) and the Penetrator Locations page (which defines penetrator positions along the penetrating line). It explains all data items including containment, stiffness (linear/nonlinear), friction, and penetrator discretisation parameters.

## Key Content

### Relationships Page

#### Enabled
Allows individual relationships to be disabled and made inactive. A disabled relationship is ignored and has no impact on any calculations.

#### Penetrating Line, Penetrating Line Is, Splined Line
Three choices that select two lines from those present in the model, specifying the contact and containment relationship between them.

The splined line presents a curved cylindrical contact surface to the penetrators attached to the penetrating line; the curved cylinder axis follows a smooth spline curve that passes through the nodes of the splined line.

Penetrators on the penetrating line will come into contact with this surface and experience reaction and friction forces calculated based on the **normal stiffness** and **shear stiffness**. The splined line contact surface will be either the external or internal surface, depending on whether the penetrating line is **inside**, **outside** or **around** the splined line.

#### Penetrator Locations
Penetrators are attached to some or all nodes of the penetrating line. The default behaviour attaches a penetrator at every node, at the node centre. Alternatively, the distribution and position of penetrators can be defined in detail by defining a named data set of penetrator locations on the **penetrator locations** page and selecting that named set on the **relationships** page.

#### Containment Enabled
Defines whether or not fluid loads and elastic solid contact on the inner line in this relationship should take account of its containment within the outer line.

#### Penetrator Discretisation Count and Scale
**Count** specifies the number of penetrators used to represent the contact at each node (or at each row of penetrator locations data).

If count is greater than one, the penetrators are discretised and the **scale** is used to calculate the effective contact radius and effective contact area of the penetrators.

#### Normal and Shear Stiffness
**Normal stiffness** can be either linear or nonlinear:
- Linear: a single stiffness value representing reaction force per unit depth of penetration per unit area of contact.
- Nonlinear: variable data specifying a table of reaction force per unit area of contact against depth of penetration.

**Shear stiffness** is used by the friction calculation:
- A value of 0 disables friction.
- A value of ~ results in the normal stiffness being used (if nonlinear, the normal stiffness corresponding to zero penetration is used).

If both stiffness values are zero, no contact forces will be applied, but fluid loads will still be affected by any containment that the relationship defines.

#### Friction Coefficients
Normal and axial friction coefficients. If the axial coefficient is set to '~', then the normal friction coefficient is used for all directions of motion.

### Penetrator Locations Page

#### Number of Data Sets, Name
A set of penetrator locations represents a specific distribution of line contact penetrators along the penetrating line. Each data set is named, rather than being associated with a particular relationship, so locations can be used by more than one relationship.

#### Position, z Relative To
Penetrator locations are specified by giving their $x$, $y$, and $z$ position relative to the penetrating line. The $z$ value is the arc length along the penetrating line, starting from zero at either end A or end B according to **z relative to**. OrcaFlex will attach a penetrator to the line node nearest to the arc length required. The $x$ and $y$ values give the radial offset from the penetrating line axis, in line axes directions.

#### Contact Diameter, Contact Area, Contact Length
The contact properties of the penetrators. The contact length specifies the length considered for scaling. A value of ~ for the contact length indicates that it is to be calculated as contact area divided by contact diameter.

## Cross-References
- [[Linecontact,Modelling.md]] -- Line contact modelling details
- [[Variabledata.md]] -- Variable data (not yet ingested)
- [[Frictiontheory.md]] -- Friction theory (not yet ingested)
