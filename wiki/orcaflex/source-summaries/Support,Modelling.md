---
title: "Supports: Modelling"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Supports,Modelling.htm"
toc_path: "Modelling, data and results|Supports"
source_hash: "2f0e9ffbb07d3ed19dcd22b046e0d44289d944e8.html"
topics: [supports, line contact, stinger, pipe lay, contact model, support geometry]
entities_referenced: [Support, Support Type, Line, Vessel, 6D Buoy]
concepts_referenced: [supports modelling, support cylinders, desired side, closest approach, contact penetration, spline contact, off-end contact, desired side for convergence, simple geometry, support path, explicit geometry, coordinate systems, support path sections]
related_pages: ["Supports,Supporttypedata.md", "Linecontact,Modelling.md"]
last_ingested: "2026-05-05"
---
# Supports: Modelling

## Summary
This page covers the modelling of line contact with rigid support cylinders (supports), a feature primarily designed for pipe lay stingers but applicable to other contact scenarios. It explains the support cylinder geometry and the "desired side" concept, which directs static convergence. The contact force calculation (single point of closest approach per cylinder-line pair, spline extrapolation at ends) is detailed. Two geometry specification methods are described: simple (for quick stinger setups along a user-defined path) and explicit (full control with user-defined coordinate systems for independent support positioning and grouping).

## Key Content

### Overview
The supports facility enables modelling of contact between lines and sets of rigid cylinders, called *supports*, fixed to vessels or 6D buoys (the *owner*). Primarily designed for pipe lay stingers, but also useful in many other contact applications.

### Supports and Support Cylinders
A single support is composed of one or more support cylinders, defined by the support type (number, geometry, physical properties). The cylinder axis lies on the support cylinder $z$-axis and in the support axes $zy$-plane. The support cylinder $x$-axis is always parallel to the support's $x$-axis. The whole geometry is symmetric about the support's $z$-axis.

Support cylinders are drawn with their finite length, but for contact purposes they are treated as being of infinite extent in the cylinder's axial dimension. The support off-end contact distance result can be used to check for contact beyond the support type length. This infinite contact length, with the desired-side property, makes convergence to the desired equilibrium very robust and efficient.

### Support Cylinder Desired Side
Each support cylinder has a *desired side*: the region of space above the $xz$-plane in the positive $y$-axis direction.

If the point of closest approach between the supported line spline and the support cylinder axis is on the desired side, contact is handled as a simple cylinder. If the point of closest approach is *not* on the desired side, the supported line is assumed to have penetrated *through* the support cylinder to its position, and will feel a reaction force along the line of penetration even though there appears to be no contact.

The desired side defines the side on which the supported line should rest, directing static convergence towards the desired equilibrium position. Supports and cylinders should be arranged so that support cylinder $y$-axes point in the direction of expected reaction forces.

### Calculating Contact Force
For each support cylinder and supported line pair, OrcaFlex calculates only a *single* point of closest approach. A supported line can contact each support cylinder only once: the line cannot be doubled back and laid over a cylinder multiple times.

Beyond the ends of the supported line, the spline is extrapolated as a straight line in the end nodes' $z$-axis directions. If the point of closest approach is within the line length, the line feels a reaction force equal to penetration depth times contact stiffness. If outwith the supported line, there is no reaction force.

(Precisely: contact is deemed not to exist if the point of closest approach is beyond either end by *more than one support cylinder radius*. If outside the line by *less than one radius*, the contact force is linearly scaled from zero to full value over that distance.)

The supports contact model shares similarities with the line contact model. The major difference: supports contact is between rigid support cylinders and supported lines, rather than between pairs of lines.

**Note:** The line contact documentation presents details of a situation in which spline contact load distribution may sometimes cause difficult simulation convergence. The same situation can affect supported lines.

### Defining Support Geometry
Support cylinder geometry is defined, relative to the support, by the support type. Support positions are defined using either simple or explicit geometry specification.

#### Simple Geometry
A quick way to set up a basic stinger model. Supports are positioned along a user-defined support path:

1. Define a **support path** starting at the support path origin (relative to owner's axes), initially in the origin $x$-axis direction.
2. The path is continued via the **support path sections table**: each row defines a section by its **length** and **bend radius**, added sequentially from the origin. The path $x$ and $z$ directions track with the curvature.
3. Supports are placed along the path according to the **supports table**, defining each support's **arc length** along the path and its **z offset** from it.

Limitations: individual support orientations cannot be specified independently and positions are restricted to the plane of the support path. Supports are referred to by number in results.

#### Explicit Geometry
Full control over positions and orientations of individual supports, defined with respect to user-defined coordinate systems. Multiple supports can be associated with a single coordinate system, allowing grouping into frames that can be moved or rotated *en bloc*.

- **Coordinate system table**: defines user coordinate systems relative to owner's axes.
- **Support coordinates table**: each support nominates a coordinate system and defines position/orientation relative to it.

## Cross-References
- [[Supports,Supporttypedata.md|Supports: Support type data]] -- support cylinder geometry and properties
- Supports,Data.htm -- supports data form (simple and explicit geometry tables)
- Supports,Data.htm#SimpleData -- simple geometry specification
- Supports,Data.htm#ExplicitData -- explicit geometry specification
- Supports,Data.htm#SupportPathOrigin -- support path origin
- Supports,Data.htm#SupportPathSections -- support path sections table
- Supports,Data.htm#SupportsTable -- supports table
- Supports,Data.htm#CoordinateSystemTable -- coordinate system table
- Supports,Data.htm#SupportCoordinatesTable -- support coordinates table
- Vesselresults.htm -- support results including off-end contact distance
- Linecontact,Modelling.htm -- line contact model and spline contact load distribution
- Frictiontheory.htm -- friction calculation for shear stiffness
- Frictioncoefficientsdata.htm -- friction coefficients for supports
