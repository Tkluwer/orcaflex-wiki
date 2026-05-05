---
title: "Attachments: Flex joints"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Attachments,Flexjoints.htm"
toc_path: "Modelling, data and results|Lines|Attachments"
source_hash: "230abaaaef1da00b52678b04faba9ade267ef6c8.html"
topics: [attachments, flex-joints, lines, bend-stiffness, pin-joint]
entities_referenced: [Flex joint, Line]
concepts_referenced: [bend-stiffness, flex-joint-stiffness, moment-per-degree, line-type-bend-stiffness, attachment-position]
related_pages: ["Linedata,Attachments.md", "Attachmenttypes.md", "Flexjointresults.md", "Linetypes,Structuredata.md", "Linedata,Endconnections.md"]
last_ingested: "2026-05-05"
---
# Attachments: Flex joints

## Summary

Flex joints are attachments to a line that add additional bending stiffness to a particular node (determined by the attachment's z-position). This additional local stiffness acts in series with the underlying line type bend stiffness. Setting the flex joint stiffness to zero effectively makes that node pin-jointed. Each flex joint inherits its properties from a named flex joint type defined on the attachment types form.

## Key Content

### Overview

Flex joints are attachments to a line that add additional bending stiffness to a particular node (determined by the attachment's z-position). This additional local stiffness acts in series with the underlying line type bend stiffness. If, for example, you set the stiffness for the flex joint to zero, then you effectively make that node pin-jointed.

Each flex joint has properties determined by a named flex joint type. The flex joint types are defined on the attachment types form and have the following data:

### Name

Used to refer to the flex joint type.

### Bend stiffness

The bend stiffness of the flex joint type. You can give differing values for bending about the $x$ and $y$-directions; alternatively, a $y$-bend stiffness value of ~ is interpreted as 'same as $x$-bend stiffness'.

Similarly to line end connection stiffness, the bend stiffness is specified in terms of moment per degree of deflection.

### Drawing

Defines the pen used for drawing flex joints of this type.

## Cross-References

- [[Linedata,Attachments.md|Line data: Attachments]] -- attachment system for lines, including z-position
- [[Attachmenttypes.md|Attachment types]] -- the attachment types data form
- [[Flexjointresults.md|Flex joint results]] -- bend moment results for flex joints
- [[Linetypes,Structuredata.md|Line types: Structure data]] -- underlying line type bend stiffness
- [[Linedata,Endconnections.md|Line data: End connections]] -- similar stiffness specification convention (moment per degree)
- Howobjectsaredrawn.htm -- drawing reference
