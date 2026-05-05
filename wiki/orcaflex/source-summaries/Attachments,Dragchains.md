---
title: "Attachments: Drag chains"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Attachments,Dragchains.htm"
toc_path: "Modelling, data and results|Lines|Attachments"
source_hash: "0f5b85d1b2a55dc4c5fb5d65eefd134eb1f51273.html"
topics: [attachments, drag-chains, lines, drag-chain-type, drag-coefficients, seabed-interaction, towed-systems]
entities_referenced: [Drag chain, Line]
concepts_referenced: [drag-chain-length, effective-diameter, drag-chain-mass, friction-coefficient, incidence-angle, normal-drag, axial-drag, seabed-interaction, towed-systems]
related_pages: ["Linedata,Attachments.md", "Attachmenttypes.md", "Attachments,Dragchaintypepropertiesreport.md", "Dragchainresults.md", "Linetheory,Dragchains.md"]
last_ingested: "2026-05-05"
---
# Attachments: Drag chains

## Summary

Drag chains are attachments to a line that model straight chains hanging down from the line. They apply weight, buoyancy, and drag forces (but not added mass) to the connecting node. Two facilities make them important for towed systems: (1) drag coefficients can vary with the incidence angle of relative flow, enabling modelling of variable chain angle effects, and (2) drag chains interact with the seabed through a simple support reaction and friction model when the node is closer to the seabed than the chain length. Each drag chain inherits properties from a named drag chain type defined on the attachment types form.

## Key Content

### Overview

Drag chains are attachments to a line which model straight chains that hang down from the line. They apply weight, buoyancy and drag forces to the node to which they are attached, but not any added mass effects, as described in detail under drag chain theory.

Drag chains include two facilities that can be important in modelling towed systems. Firstly, the chain's drag coefficients can vary with the incidence angle of the relative flow; this enables modelling the effect that as the relative flow increases the chain hangs at a greater angle to the vertical and so fluid drag generates more lift, which is applied to the line. Secondly, drag chains interact with the seabed (in a simple manner); if the node comes closer to the seabed than the chain length, then the seabed provides a supporting reaction force and a friction force, both of which are applied to the node.

Each drag chain attachment is of a named drag chain type, from which it inherits all its properties. The drag chain types are specified on the attachment types form and have the following data.

### Name

Used to refer to the drag chain type.

### Length

Length of the drag chain.

### Effective diameter

The effective diameter of the drag chain is the diameter of the cylinder which has the same displaced mass per unit length.

### Mass

Mass per unit length. Mass is assumed to be uniformly distributed along the length of the drag chain.

### Friction coefficient

Coefficient of friction for contact with the seabed. This coefficient is used for all directions of friction. The value can be set to '~', in which case the drag chain will instead use the *axial* friction coefficient of the node to which the drag chain is attached.

### Drawing

Defines the pen used for drawing drag chains of this type.

### Drag coefficients

The fluid drag forces on the chain are determined from a table of the normal and axial drag coefficients, as a function of the incidence angle $\alpha$ between the relative velocity vector and the drag chain. So $\alpha{=}0°$ means flow axially along the drag chain and $\alpha{=}90°$ means flow normal to the drag chain.

Coefficients are given for a range of incidence angles between 0° and 90°, and linear interpolation is used to obtain coefficients for intermediate angles. The **graph** button shows the resulting coefficient variation. Symmetry is used to obtain coefficients for angles outside the range 0° to 90°.

> **Note:** To be realistic, the normal drag force should increase monotonically as the incidence angle $\alpha$ increases from 0 to 90. This requires that the gradient of the normal drag coefficient curve $\C{Dn}(\alpha)$ is greater than $-2.\C{Dn}(\alpha) / \tan(\alpha)$ for all $\alpha$. OrcaFlex warns if the drag coefficient data do not satisfy this condition.

## Cross-References

- [[Linedata,Attachments.md|Line data: Attachments]] -- attachment system for lines
- [[Attachmenttypes.md|Attachment types]] -- the attachment types data form
- [[Attachments,Dragchaintypepropertiesreport.md|Drag chain type properties report]] -- derived values
- [[Dragchainresults.md|Drag chain results]] -- results available for drag chains
- [[Linetheory,Dragchains.md|Drag chain theory]] -- detailed theory of drag chain forces and seabed interaction
- Howobjectsaredrawn.htm -- drawing reference
