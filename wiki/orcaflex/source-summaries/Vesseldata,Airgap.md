---
title: "Vessel data: Air gap"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Airgap.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "pages/f10ac8480033eef88e32f5eb0222ee9055e8975f.html"
topics: [vessel, air gap, clearance, sea surface, reporting points]
entities_referenced: ["Vessel"]
concepts_referenced: ["air gap", "sea surface scaling factor", "vessel local frame"]
related_pages: ["Vesselresults.md", "Results,Airgapreport.md", "Coordinatesystems.md"]
last_ingested: "2026-05-05"
---
# Vessel data: Air gap

## Summary
This page defines the air gap reporting points for a vessel. Air gap represents the vertical clearance of a point on the vessel above a scaled instantaneous sea surface. Multiple reporting points are typically used to quantify expected clearance underneath large vessels such as offshore platforms. Each reporting point is specified by its position in the vessel local frame and an associated sea surface scaling factor.

## Key Content

### Air gap reporting points
Vessels can report air gap results, representing the vertical clearance of some point $\vec{p}$ on the vessel above a scaled instantaneous sea surface. To quantify the expected air gap underneath a large vessel, such as an offshore platform, air gap results are typically taken at multiple reporting points.

The data on this page specify a set of air gap reporting points, and a summary report of minimum clearance for those points is available.

Each entry in this table provides the position of reporting point $\vec{p}$ in the vessel local frame, relative to the vessel origin. Each reporting point also has an associated sea surface scaling factor.

## Cross-References
- [[Vesselresults.md|Vessel results]] — air gap result definition (anchor `#AirGap`)
- [[Results,Airgapreport.md|Air gap report]] — summary report of minimum clearance for the defined points
- [[Coordinatesystems.md|Coordinate systems]] — vessel local frame definition
