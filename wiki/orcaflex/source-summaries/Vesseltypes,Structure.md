---
title: "Vessel types: Structure"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,Structure.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "pages/4f07c0b065362bab184c6e60f128a82b6bf0685d.html"
topics: [vessel types, structure, length, mass, inertia, centre of mass, draught, Froude scaling]
entities_referenced: ["Vessel", "VesselType"]
concepts_referenced: ["vessel type length", "Froude scaling", "mass and moment of inertia tensor", "centre of mass", "added mass", "primary motion"]
related_pages: ["Vesseldata.md", "Vesseldata,Calculationdata.md", "Vesseltypes,Stiffness,addedmassanddamping.md", "Vesseltheory,Framesofreference.md"]
last_ingested: "2026-05-05"
---
# Vessel types: Structure

## Summary
This page defines the structural properties of a vessel type: the vessel type length (used for Froude scaling), the mass and moment of inertia tensor, and the centre of mass. All data except the vessel type length are draught-specific. These structural data only affect vessel motion when the primary motion is calculated (3 or 6 DOF) or externally calculated. A historical note warns that the default value `~` for vessel type length is no longer permitted.

## Key Content

### Vessel type length
The length between perpendiculars of the vessel type. If the vessel length differs from this, then the vessel length and vessel type length are used to scale all the vessel type data to the length of the vessel, using Froude scaling.

> **Note:** Some old OrcaFlex data files may contain vessels with the default value `~` for the vessel type length. This value is no longer permitted and will now cause an error if you attempt to run a simulation. In this case, you should replace the `~` with an appropriate value for the length of the vessel type. This value is only used if Froude scaling is required for any vessels of this type.

### Primary motion dependency
The remaining data on the structure page on the vessel type form are described below and are draught-specific, i.e. there are separate values for each draught. These data only affect the vessel motion if the vessel primary motion is set to **calculated (3 DOF)**, **calculated (6 DOF)** or **externally calculated**.

### Mass and moment of inertia tensor
The vessel type's mass and moment of inertia tensor with respect to axes through the centre of mass in the vessel x, y and z directions. These should include the structural and contents mass and inertia, but not the added mass, which is specified on the stiffness, added mass and damping page.

### Centre of mass
The coordinates of the vessel type's centre of mass, relative to vessel axes.

## Cross-References
- [[Vesseldata.md|Vessel data]] — vessel length (anchor `#VesselDataLength`); Froude scaling details
- [[Vesseldata,Calculationdata.md|Vessel data: Calculation data]] — primary motion settings (anchor `#VesselDataPrimaryMotion`)
- [[Vesseltypes,Stiffness,addedmassanddamping.md|Vessel types: Stiffness, added mass and damping]] — added mass specification
- [[Vesseltheory,Framesofreference.md|Vessel theory: Frames of reference]] — vessel axes definition (anchor `#V`)
