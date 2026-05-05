---
title: "Vessels"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vessels.htm"
toc_path: "Modelling, data and results|Vessels"
source_hash: "pages/a1ca1dc919b383c0305bcac6d7b5cd4d12a7fa51.html"
topics: [vessels, vessel modelling, boundary conditions, vessel types, vessel drawing, diffraction analysis, raos, qtfs, froude scaling]
entities_referenced: [Vessel, VesselType, Line]
concepts_referenced: [vessel motion, imposed motion, calculated motion, displacement RAOs, wave diffraction, diffraction analysis, Froude scaling, vessel origin, vessel axes, wire frame drawing, shaded drawing, coordinate systems, boundary condition, hydrodynamic loads]
related_pages: [Vesseldata.md, Vesseltypes.md, Vesselresults.md, Lines.md, Coordinatesystems.md]
last_ingested: "2026-05-05"
---
# Vessels

## Summary
This page introduces the Vessel entity in OrcaFlex, which represents a rigid floating body such as a ship, platform, barge, TLP, or semi-sub. Vessels serve as boundary conditions for the modelled system. Vessel motion can be imposed from simple data sources (time histories, prescribed, harmonic, externally calculated) or calculated by OrcaFlex using diffraction analysis results (RAOs, QTFs). The page distinguishes between vessel data (case-specific, such as position and calculation method) and vessel type data (reusable hydrodynamic properties such as RAOs, QTFs, added mass, etc. that can be shared across multiple vessels via Froude scaling). It also introduces vessel drawing capabilities for 3D visualisation.

## Key Content

### Overview
Offshore systems of all kinds often have the same two boundaries; the seabed and a vessel. This is also true in OrcaFlex -- vessels present a boundary condition to the model.

Vessel motion can be defined by very simple data sources, such as time histories, prescribed or harmonic motion, or may even be externally calculated. Such motions can be used for ROV operations, installation vessel manoeuvres, or to build simple test models. In all these cases, the vessel motion is **imposed** on the system.

However, OrcaFlex vessels are primarily intended to model rigid bodies that are large enough for wave diffraction to be significant, such as ships, floating platforms, barges, TLPs or semi-subs. In this situation, the vessel motion is based on RAOs, QTFs and other diffraction analysis output, which can be calculated by a separate program and then imported into OrcaFlex. Vessel motion can then be

1. imposed on the system as before, using displacement RAOs
2. calculated, including loads from any connected OrcaFlex objects, and optionally including a wide range of hydrodynamic loads

Many options are available for how the vessel position and motion may be imposed or calculated. For a summary, see vessel modelling overview; for details of the options, see vessel calculation data.

### Vessel data and vessel type data
To represent a floating body, the OrcaFlex vessel requires a lot of data to define its properties. The case-specific data, such as its position and how its motion should be calculated, are given on the vessel data form; most of the data, however (e.g. its RAOs, QTFs, added mass etc.), do not depend upon the way in which the vessel is being used, so these data are instead given for a vessel type, and for a given draught of that vessel type. The vessel itself is then set to use that vessel type and draught.

Both the vessel and the vessel type have their lengths specified, and if these differ then all the vessel type data are automatically scaled to the length of the vessel. This system allows a given vessel type to be used for similar, but not identical, vessels, or for more than one vessel. For example a pipe being towed by two similar tugs can be modelled by creating a vessel type called 'Tug' and then creating two vessels, each of type 'Tug' but possibly of different lengths. The RAOs, QTFs, drawing data (defining the tug outline) and many other properties are data of the vessel **type**, since they apply to both tugs. On the other hand the two tugs differ in their positions and the way they are driven, so these are properties of the individual vessel objects.

### Vessel drawing
The vessel is drawn in 3D views of the model, as either a wire frame or using a shaded view drawing file. The drawing allows a simple visual check that amplitudes, phases etc. are consistent with the applied wave, and can also be used to do a visual check for interference between lines and vessel structure.

Drawing data can be defined for both the vessel and for its vessel type, for both wire frame and shaded views. As with all points on the vessel, the drawing coordinates are defined relative to the vessel axes $\Vxyz$.

It is usually convenient to specify drawing data for the vessel type, rather than the vessel, since it can then be shared if that vessel type is used for another vessel, and it will also be automatically scaled if the vessel is a different length. However the vessel can also have its own drawing data, which is drawn in addition to the type data, and this allows you to set up vessel-specific drawing. For example the lead tug in the example discussed above might have a special tow-point fitting that you want to draw. When the vessel is drawn, OrcaFlex first draws the vessel type (scaled to the vessel length) and then draws the vessel. The two parts of the drawing can have different colours, so you can highlight application-specific drawing.

## Cross-References
- [[Vesseldata,Timehistory.md|Time history]] -- time history vessel motion
- [[Vesseldata,Prescribedmotion.md|Prescribed motion]] -- prescribed vessel motion
- [[Vesseldata,Harmonicmotion.md|Harmonic motion]] -- harmonic vessel motion
- [[Vesseldata,Externallycalculatedprimarymotion.md|Externally calculated primary motion]]
- [[Useofdiffractionanalysisdata.md|Use of diffraction analysis data]]
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]]
- [[Vesseltypes,RAOs.md|Displacement RAOs]]
- [[Vesseldata,Calculationdata.md|Vessel calculation data]] -- including vessel included effects
- [[Vesselmodellingoverview.md|Vessel modelling overview]]
- [[Vesseldata.md|Vessel data form]]
- [[Vesseltypes.md|Vessel types]] -- including vessel type draughts
- [[Vesseldata,Drawing.md|Vessel data: Drawing]]
- [[Vesseldata,Shadeddrawing.md|Vessel data: Shaded drawing]]
- [[Lines.md|Lines]]
- [[Coordinatesystems.md|Coordinate systems]] -- vessel axes $\Vxyz$
