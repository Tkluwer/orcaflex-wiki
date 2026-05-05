---
title: "Vessel data: Drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Drawing.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "pages/5b4800321e118b9e4d835bc4851f735e73bfd261.html"
topics: ["vessel", "drawing", "visualization", "vessel type", "pen", "override"]
entities_referenced: ["Vessel", "Vessel Type"]
concepts_referenced: ["vessel drawing", "Froude scaling", "vessel length"]
related_pages: ["Vesseldata.md", "Vesseltypes,Drawing.md", "Vesseltypes,Structure.md"]
last_ingested: "2026-05-05"
---
# Vessel data: Drawing

## Summary
This short page describes the vessel drawing data controls, which are identical to those for vessel type drawing. Vessels are drawn by first rendering their type data using the vessel type pen, then superimposing vessel-specific data using the vessel pen. This layered approach allows optional differentiation of vessel-specific equipment or superstructure from the basic vessel type, with Froude scaling applied when vessel length differs from vessel type length.

## Key Content

### Drawing controls
The vessel drawing data controls are the same as those for vessel type drawing. Vessels are drawn by first drawing their type data, using the properties of the vessel type pen, and then superimposing on this their vessel-specific data using the vessel pen.

This enables you to define a drawing of the basic vessel type, and then optionally add to it (possibly in a different colour) a drawing of some equipment or superstructure that is particular to that vessel. If the vessel length differs from the vessel type length, then the vessel type drawing is scaled accordingly. Note that either, or even both, of these drawings can be empty if desired.

### Vessel type drawing
You may override the pen used for the vessel type and to instead use the one specified for the vessel instead. This might be useful, for instance, if you wish to distinguish between multiple vessels which use the same vessel type.

## Cross-References
- [[Vesseldata.md|Vessel data]] — main vessel data form
- [[Vesseltypes,Drawing.md|Vessel type drawing]] — same drawing controls at the vessel type level
- [[Vesseltypes,Structure.md|Vessel type structure]] — where vessel type length is defined, relevant for Froude scaling of drawings
