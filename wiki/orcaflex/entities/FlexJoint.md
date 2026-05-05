---
title: "Flex Joint"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["attachment", "flex-joint", "bend-stiffness", "rotational-stiffness", "pin-joint", "moment-per-degree"]
source_pages:
  - "orcaflex/source-summaries/Attachments,Flexjoints.md"
  - "orcaflex/source-summaries/Flexjointresults.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/Stiffener.md"
  - "orcaflex/entities/BendRestrictor.md"
  - "orcaflex/entities/StressJoint.md"
related_concepts:
  - "orcaflex/concepts/line-end-connection-stiffness.md"
---
# Flex Joint

## Overview

A flex joint is an attachment to a [[Line.md|Line]] in OrcaFlex that adds additional bending stiffness at a particular node, determined by the attachment's arc length position along the line. This additional local stiffness acts **in series** with the underlying line type bend stiffness. The flex joint therefore provides a means of locally increasing (or decreasing) the rotational resistance between two adjacent line segments.

The defining characteristic of a flex joint is that its stiffness and the line type's stiffness combine in series:

$$\frac{1}{EI_\text{total}} = \frac{1}{EI_\text{line}} + \frac{1}{EI_\text{joint}}$$

This means that the softer of the two stiffnesses dominates the combined behaviour. A flex joint with zero stiffness effectively makes the node pin-jointed, regardless of the underlying line type stiffness. A flex joint with very high stiffness has negligible effect -- the line type stiffness controls.

Each flex joint inherits its properties from a named flex joint type defined on the attachment types form.

## Purpose and Typical Use

Flex joints are used to model localised rotational connections and joints in lines. Common applications include:

- **Pin joints**: Setting bend stiffness to zero creates a pinned connection at that node, useful for modelling articulated connections or hinge points in towed arrays.
- **Rotational bearings**: Modelling mechanical bearings or swivels that allow free rotation in one or both bending planes.
- **Flexible couplings**: Representing elastomeric flex elements or universal joints with known rotational stiffness.
- **End connection stiffness**: Providing a localised stiffness reduction at a line end connection where the physical connector has lower bending capacity than the line itself.

For tapered elements that distribute bending over a length (rather than a single node), see [[Stiffener.md|Stiffener]] and [[StressJoint.md|Stress Joint]]. For the broader class of bending control devices, see [[BendRestrictor.md|Bend Restrictor]].

## Key Properties

All properties are defined on the flex joint type and inherited by each flex joint attachment instance.

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | String | Identifier for the flex joint type | Yes | -- |
| $x$ bend stiffness | Real | Bending stiffness about the line local $x$-direction, in moment per degree of deflection | Yes | -- |
| $y$ bend stiffness | Real or `~` | Bending stiffness about the line local $y$-direction; `~` means same as $x$ bend stiffness | Yes | `~` |
| Pen | Pen reference | Drawing pen used to render flex joints of this type | Yes | -- |

The bend stiffness specification follows the same convention as line end connection stiffness: moment per degree of deflection, not $EI$ (bend stiffness in $N \cdot m^2$).

## Results

| Result | Description |
|--------|-------------|
| Bend moment (magnitude) | Total bending moment magnitude at the flex joint node |
| $x$ bend moment | Component of bending moment about the line local $x$-direction |
| $y$ bend moment | Component of bending moment about the line local $y$-direction |

## Relationships

- **Contains / is contained by**: Each flex joint attachment is placed on a line at a specified arc length position. The attachment belongs to the line.
- **References**: Each flex joint references a flex joint type defined on the attachment types form. Multiple attachments can reference the same type.
- **Acts in series with**: The flex joint stiffness combines in series with the line type's bend stiffness at the node where the attachment is placed.

## Gotchas and Notes

- **Series combination**: This is the most important conceptual point. Adding a flex joint does not simply add stiffness -- it combines in series. A flex joint with stiffness $k$ at a node with line type stiffness $K$ gives total stiffness $kK/(k+K)$. If $k \ll K$, the joint dominates and the node becomes nearly pinned.
- **Pin-jointed by default**: Setting bend stiffness to zero creates a pin joint. This is a deliberate design choice, not a limitation.
- **Moment per degree, not $EI$**: The stiffness is specified as moment per degree of relative rotation between the two segments meeting at the node, not as $EI$. This is the same convention used for line end connection stiffness.
- **Asymmetric stiffness**: Different values can be specified for bending about $x$ and $y$ local line axes, allowing anisotropic rotational joints.
- **Single node scope**: The flex joint affects only the node where the attachment is placed. Unlike a [[Stiffener.md|Stiffener]], it does not extend over a length of line.
- **Type-based inheritance**: Changing a flex joint type definition affects all attachments that reference it.

## See Also

- [[Line.md|Line]] -- the line object to which flex joint attachments are connected
- [[Stiffener.md|Stiffener]] -- bend stiffener attachment that distributes stiffness over a length
- [[BendRestrictor.md|Bend Restrictor]] -- umbrella concept for bend control devices
- [[StressJoint.md|Stress Joint]] -- tapered steel element for riser connections
- [[Clump.md|Clump]] -- concentrated mass attachment
- [[DragChain.md|Drag Chain]] -- distributed chain attachment
