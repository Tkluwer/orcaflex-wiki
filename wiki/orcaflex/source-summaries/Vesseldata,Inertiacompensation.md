---
title: "Vessel data: Inertia compensation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Inertiacompensation.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "pages/8849afbf290cd2d46c873dad9b2b13996bde352c.html"
topics: [vessel, inertia compensation, superstructure, mass, moment of inertia, diffraction analysis]
entities_referenced: ["Vessel"]
concepts_referenced: ["inertia compensation", "superstructure inertia", "double-counting", "Froude scaling", "diffraction analysis", "compound properties"]
related_pages: ["Vesseltheory,Inertiacompensation.md", "Compoundobjectpropertiesreport.md", "Vesseltheory,Framesofreference.md"]
last_ingested: "2026-05-05"
---
# Vessel data: Inertia compensation

## Summary
This page describes the inertia compensation mechanism for floating bodies that carry a relatively large superstructure. When a diffraction analysis is used to define a vessel type, the superstructure inertia can become double-counted: once in the vessel type and once in the explicit OrcaFlex objects modelling the superstructure. The inertia compensation data allow subtraction of the superstructure mass and inertia from the vessel type, so that the vessel type represents only the hull. Inputs are the compensating mass and moment of inertia tensor, and the centre of compensating mass.

## Key Content

### Background

OrcaFlex models may contain floating bodies that carry a relatively large superstructure. By this general description we mean that the superstructure represents a significant proportion of the total mass and inertia of the floater. Detailed modelling of the superstructure may be a further requirement of the analysis, such as when analysing transport or installation of heavy topsides, or floating wind turbine systems.

To represent the floating body, a diffraction analysis is carried out to provide input for definition of an OrcaFlex vessel type. A typical diffraction analysis would require the total mass and inertia of both the hull and the superstructure as input.

When the diffraction analysis output is used in the OrcaFlex analysis, we see the possibility for double-counting of the superstructure inertia. The inertia is counted as part of the floater in the OrcaFlex vessel type, and that same inertia can also be explicitly represented by the OrcaFlex objects used for the detailed superstructure model.

Explicit modelling of the superstructure in OrcaFlex would then require that the mass and inertia of the superstructure are subtracted from the vessel type that represents the floating body. This should result in the vessel type representing only the hull of the floater. The data on this page are provided for input of the superstructure mass and inertia, in order to have OrcaFlex make the necessary subtractions.

A convenient method for obtaining superstructure mass and inertia values might be to make use of the OrcaFlex compound properties report. You cannot include vessels in the collection of objects that report their overall properties. However, the vessel object will still be available for use as the reporting reference origin. This arrangement is precisely what we believe is required -- reporting the overall inertia of the explicit superstructure modelling objects relative to the vessel axes.

### Compensating mass and moment of inertia tensor

The compensating mass and moment of inertia tensor with respect to axes through the centre of compensating mass in the vessel x, y and z directions.

### Centre of compensating mass

The coordinates of the centre of compensating mass, relative to vessel axes.

## Cross-References
- [[Vesseltheory,Inertiacompensation.md|Vessel theory: Inertia compensation]] — the mathematical subtractions performed by OrcaFlex
- [[Compoundobjectpropertiesreport.md|Compound object properties report]] — convenient method for obtaining superstructure mass and inertia values
- [[Vesseltheory,Framesofreference.md|Vessel theory: Frames of reference]] — vessel axes definition (anchor `#V`)
