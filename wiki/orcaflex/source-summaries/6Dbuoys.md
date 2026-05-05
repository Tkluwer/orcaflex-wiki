---
title: "6D buoys"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "8ed8df3fb4e2bb3b393d4c0e2c8015c12b51199b.html"
topics: [6d-buoy, rigid-body, degrees-of-freedom, morisons-equation, buoy-types, lumped-buoy, spar-buoy, towed-fish, surface-piercing, drag-inertia-regime, hydrodynamics]
entities_referenced: ["6D Buoy", "Vessel", "Line", "Link", "Winch", "Shape"]
concepts_referenced: ["Morison's equation", "diffraction effects", "slam forces", "wing loads", "applied loads", "contact loads", "surface-piercing effects", "drag/inertia regime", "line clashing", "added mass", "damping", "buoyancy"]
related_pages: ["6Dbuoys,Commondata.md", "6Dbuoys,Lumpedbuoyproperties.md", "6Dbuoys,Sparbuoyandtowedfishproperties.md", "6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md", "6Dbuoytheory,Slamforce.md", "6Dbuoys,Wings.md", "6Dbuoys,Appliedloads.md", "6Dbuoytheory,Contactforces.md", "6Dbuoys,Results.md"]
last_ingested: "2026-05-05"
---
# 6D buoys

## Summary
6D buoys are rigid-body objects in OrcaFlex possessing all six degrees of freedom -- three translational $(X, Y, Z)$ and three rotational $(\text{Rotation } 1, 2, 3)$. They are intended for use in the drag/inertia regime where Morison's equation applies, requiring their diameter to be much smaller than the wavelength they experience. Three types are available: lumped buoys (simplest, abstract geometry), spar buoys (axisymmetric, cylinder-stack geometry for surface-piercing applications), and towed fish (similar to spar buoys but with the cylinder stack laid along the $x$-axis). Buoys support connections to lines, links, and winches, and can model a wide range of forces including weight, buoyancy, added mass, damping, drag, slam, wing loads, applied loads, and contact.

## Key Content

### Overview

**6D buoys** are rigid bodies having all six degrees of freedom -- three translational $(X, Y, Z)$ and three rotational $(\text{Rotation } 1, 2, 3)$. Broadly speaking, buoys are intended for use in the drag/inertia regime in which Morison's equation applies, requiring that their diameter be much smaller than the wavelength they experience; if this is not the case, then diffraction effects tend to dominate and an OrcaFlex vessel object may be more suitable (though spar buoys do have some limited diffraction capability).

Buoys have both mass and moments of inertia, and forces and moments from many different effects can be modelled, including:

1. Weight and inertial loads
2. Buoyancy, added mass, damping and drag, proportioned appropriately for a surface-piercing buoy
3. Slam forces as the buoy passes through the sea surface.
4. Connection loads from parent objects to which the buoy is connected (e.g. lines, links or winches)
5. Wing loads: a wing is a rectangular surface attached to the buoy at a specified position and orientation, which experiences lift and drag forces and a moment, due to the relative flow of the sea past the wing
6. Applied loads, which may be used to model thrusters for instance
7. Contact loads, including friction, from the vertices of the buoy contacting the seabed or elastic solids

Lines connected to a 6D buoy can experience both moment effects and translations as the buoy rotates. Lines can be connected to an offset position on a buoy -- this allows the direct study of line clashing, including the separation introduced by spaced connection points.

### Buoy Types

Three types of 6D buoy are available: lumped buoys, spar buoys and towed fish. These share some common data, but they differ in the ways in which the buoy geometry is defined and the fluid loads and surface-piercing effects are calculated. These differences are summarised below.

### Lumped Buoys

These are the simplest type, and have an abstract geometry: their shape is not defined. This necessarily restricts the accuracy with which interactions with the water surface are modelled. When a lumped buoy pierces the surface it is treated for buoyancy purposes as a simple vertical stick with a length equal to its specified height. Its buoyancy therefore changes linearly with vertical position, without regard to orientation, neglecting the rotational stiffness that would be experienced by most surface-piercing buoys. See lumped buoy properties for more details of this buoy type.

### Spar Buoys

These are intended for modelling axisymmetric buoys whose axis is normally vertical and where surface-piercing effects are important (such as for a CALM buoy).

Spar buoys are modelled as a series of co-axial cylinders placed end to end along the local $z$-axis (see spar buoy and towed fish properties). This allows you to define their shape by building up a number of cylinders of appropriate lengths and diameters. A conical or spherical shape can be approximated as a series of short cylinders of gradually increasing or diminishing diameter.

Spar buoys model surface-piercing effects in a more sophisticated way than lumped buoys. Effects such as heave stiffness and righting moments in pitch and roll are calculated based on the intersection of the water surface with each of the cylinders making up the buoy, allowing for the instantaneous position and orientation of each individual cylinder in the wave. Slam forces are also calculated and applied separately for each individual cylinder.

Hydrodynamic loads on spar buoys are calculated from Morison's equation. Added mass and drag forces are applied only to those parts of the buoy which are instantaneously in the water. For partly-immersed cylinders, added mass and drag are scaled according to the proportion of the individual cylinder volume that is submerged.

### Towed Fish

These are intended for modelling bodies whose principal axis is normally horizontal. Towed fish are identical to spar buoys except that, for convenience, the stack of cylinders representing the buoy is laid out along the $x$-axis of the buoy, rather than along the $z$-axis.

For further details see spar buoy and towed fish properties.

## Cross-References

- [[6Dbuoys,Commondata.md|6D buoys: Common data]] -- shared data items for all buoy types
- [[6Dbuoys,Lumpedbuoyproperties.md|Lumped buoy properties]] -- geometry and data specific to lumped buoys
- [[6Dbuoys,Sparbuoyandtowedfishproperties.md|Spar buoy and towed fish properties]] -- geometry and data for spar buoys and towed fish
- [[6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md|Spar buoy and towed fish added mass and damping]] -- includes limited diffraction capability (Section: StackedBuoyRAOsAndMatricesForBuoy)
- [[6Dbuoys,Wings.md|Wing loads]] -- wing modelling on 6D buoys
- [[6Dbuoys,Appliedloads.md|Applied loads]] -- thruster and other applied load modelling
- [[6Dbuoys,Results.md|6D buoys: Results]] -- all output results for 6D buoys
- Morison'sequation.htm -- Morison's equation theory (not yet ingested)
- Useofdiffractionanalysisdata.htm -- diffraction effects (not yet ingested)
- Vessels.htm -- vessel objects as an alternative when diffraction dominates (not yet ingested)
- Lines.htm -- line objects that can connect to buoys (not yet ingested)
- Links.htm -- link objects that can connect to buoys (not yet ingested)
- Winches.htm -- winch objects that can connect to buoys (not yet ingested)
- 6Dbuoytheory,Slamforce.htm -- slam force theory (not yet ingested)
- 6Dbuoytheory,Contactforces.htm -- contact force theory (not yet ingested)
- Environment,Seabeddata.htm -- seabed data for contact modelling (not yet ingested)
- Shapes.htm -- elastic solids for contact modelling (not yet ingested)
- Linetheory,Clashing.htm -- line clashing theory (not yet ingested)
