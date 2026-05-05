---
title: "Lines"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lines.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "04acb964152cf3770b05efa897d5c95cd8e03925.html"
topics: ["lines", "lumped mass model", "nodes and segments", "sections", "attachments", "end connections"]
entities_referenced: ["Line", "Line Type", "Attachment", "Vessel", "Buoy", "Clump", "Drag Chain"]
concepts_referenced: ["lumped-mass-model", "nodes-and-segments", "line-sections", "line-attachments", "end-connections"]
related_pages: ["Linedata.md", "Lineresults.md", "Linetypes,Data.md", "Attachmenttypes.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Lines

## Summary
Lines are flexible linear elements in OrcaFlex used to model cables, hoses, chains, moorings, risers, and similar slender structures. They are represented by a lumped mass model in which masses ("nodes") are connected by massless springs ("segments"), analogous to beads on a necklace. Lines are configured by dividing them into sections, each assigned a line type that defines its physical properties. Attachments such as clump weights, drag chains, or buoyancy bags can be added at specified arc lengths. Each line end (A and B) can be independently connected to a vessel, buoy, other line, seabed (anchored), or left free/fixed.

## Key Content

### Lumped Mass Model
Lines are represented in OrcaFlex by a lumped mass model. The line is modelled as a series of "lumps" of mass joined together by massless springs, rather like beads on a necklace. The lumps of mass are called **nodes** and the springs joining them are called **segments**. Each segment represents a short piece of the line, whose properties (mass, buoyancy, drag etc.) have been lumped, for modelling purposes, at the nodes at its ends.

The figure below shows an example of a line spanning from a vessel to a buoy.

![Line model diagram]

*Figure: Line model*

### Sections and Line Types
The properties of a line are specified by dividing it up into a number of consecutive user-defined **sections**. For each section you must define:

- Its **length**
- The **line type** of which it is made
- The **number of segments** into which it should be divided for modelling purposes

A line type is essentially a collection of properties (for example diameter, mass per unit length, bend stiffness), given a name to which it can be referred. The line types are defined separately, on the line types data form. This allows the same set of line properties to be used for a number of different sections of the line, or for different lines. There is also a line type wizard tool to help you set up line types representing common structures like chains, ropes, etc.

### Attachments
Attachments may be defined to represent items connected to the line. For example, attachments may be used to model clump weights, drag chains, or buoyancy bags attached to the line. Two types of attachment are available:

- **Clumps** (buoyant or heavy)
- **Drag chains**

Each attachment on the line is defined by its **attachment type** and the arc length at which it should be attached. The attachment is actually made at the node nearest to that arc length. Attachment types are analogous to line types -- they are simply named sets of attachment properties. The properties themselves are given separately, on the attachment types data form, allowing the same set of attachment properties to be used for a number of different attachments.

### End Connections
The two ends of a line are referred to as **end A** and **end B** and each end can be independently:

- Free
- Fixed
- Anchored
- Connected to a vessel, buoy, line, etc.

The two ends of a line are treated in essentially the same way, but some aspects of the line are dependent on which end is which. In particular, the numbering of parts of a line is always done starting at end A.

## Cross-References
- [[Linedata.md|Line data]] -- input data form for configuring a line
- [[Lineresults.md|Line results]] -- available results for static and dynamic analyses
- Linetypes,Data.htm -- line type definition data form (not yet ingested)
- Attachmenttypes.htm -- attachment types data form (not yet ingested)
- Linetypewizard.htm -- line type wizard tool (not yet ingested)
