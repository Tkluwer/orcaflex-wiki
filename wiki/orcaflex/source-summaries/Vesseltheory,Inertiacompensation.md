---
title: "Vessel theory: Inertia compensation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltheory,Inertiacompensation.htm"
toc_path: "Theory|Vessel theory"
source_hash: "d3ec486446202797d07c6130772df24c955c573d.html"
topics: ["vessel theory", "inertia compensation", "mass compensation", "centre of mass", "centre of buoyancy", "hydrostatic stiffness"]
entities_referenced: ["Vessel", "Vessel type"]
concepts_referenced: ["inertia compensation", "compensating mass", "compensating inertia", "centre of mass reduction", "hydrostatic stiffness modification", "moment arm contributions"]
related_pages: ["Vesseltheory,Stiffness,addedmassanddamping.md", "Vesseldata,Inertiacompensation.md", "Vesseltypes.md"]
last_ingested: "2026-05-05"
---
# Vessel theory: Inertia compensation

## Summary

This page details how inertia compensation data affects a vessel's mass, inertia tensor, and hydrostatic stiffness in OrcaFlex. Compensating mass is subtracted from the vessel type's mass to produce a reduced mass with a new centre of mass. The compensating inertia tensor is properly shifted to a common origin before subtraction. The compensation also alters the hydrostatic stiffness by subtracting moment arm contributions.

## Key Content

The inertia of an OrcaFlex vessel is initially defined by the vessel type it uses. The vessel inertia used in simulation can be reduced from this initial value if inertia compensation data are specified. Here we provide details of how the compensating inertia affects the vessel.

As would be expected, the mass considered for the vessel is found by subtracting the compensating mass from the mass provided by the vessel type. A new centre of mass is considered for the vessel reduced mass.

The subtraction of compensating moments of inertia away from the values provided by the vessel type requires that the two inertia tensors are both defined using a common origin. OrcaFlex will shift the compensating inertia tensor as necessary to ensure a correct subtraction.

The compensating inertia will also affect the hydrostatic stiffness applied to this vessel. Moment arm contributions corresponding to the calculations described for a vessel type with centre of buoyancy specified will *always* be subtracted from the original hydrostatic stiffness. This calculation will use the compensating mass at the centre of compensating mass.

After this, if the vessel type does have an explicit centre of buoyancy, then the usual moment arm contributions that OrcaFlex removes from the hydrostatic stiffness will also be calculated. This calculation will use the reduced vessel mass at the new centre of mass.

## Cross-References

- [[Vesseldata,Inertiacompensation.md|Vessel data: Inertia compensation]] — where compensation data are specified
- [[Vesseltypes.md|Vessel types]] — vessel type definition including mass and inertia
- Source page not yet in wiki: Vesseltheory,Stiffness,addedmassanddamping.htm — hydrostatic stiffness and centre of buoyancy details
