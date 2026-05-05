---
title: "Stiffener"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["attachment", "bend-stiffener", "bend-stiffening", "protected-line", "profiled-pipe", "polyurethane", "cumberland-grip", "axial-load-transfer"]
source_pages:
  - "orcaflex/source-summaries/Attachments,Stiffeners.md"
  - "orcaflex/source-summaries/Modellingbendrestrictors.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/LineType.md"
  - "orcaflex/entities/BendRestrictor.md"
  - "orcaflex/entities/FlexJoint.md"
  - "orcaflex/entities/StressJoint.md"
related_concepts:
  - "orcaflex/concepts/bend-stiffener-design.md"
---
# Stiffener

## Overview

A stiffener is a line attachment in OrcaFlex that models a bend stiffener -- a tapered, typically polyurethane element fitted over a [[Line.md|Line]] at its end connection to reduce peak bending stresses by distributing curvature over a longer distance. The stiffener is modelled as a separate line object that is automatically created by OrcaFlex as an attachment to the **protected line** (the line being stiffened).

The stiffener's physical properties are defined by a nominated [[LineType.md|Line Type]], usually a profiled homogeneous pipe whose outer diameter tapers from a thick root at the connection point to a thin tip. The stiffener properties are added in addition to the protected line properties -- both contribute to the total structural response. However, results for the protected line and stiffener are reported separately, which makes fatigue analysis of the protected line straightforward since reported loads and stresses exclude stiffener contributions.

The stiffener is one of three sub-types of [[BendRestrictor.md|Bend Restrictor]] (alongside bellmouths and bend limiters), and represents the case where additional bend stiffness actively distributes bending rather than merely limiting curvature.

## Purpose and Typical Use

Bend stiffeners are used wherever a flexible line (riser, umbilical, power cable) exits a rigid structure and needs protection from over-bending. Typical applications include:

- **Riser hang-off**: At the top connection of a riser to a floating platform or vessel.
- **Subsea connections**: At pipeline end terminations (PLETs) or flowline connections on the seabed.
- **Dynamic cable exits**: Protecting power cables or umbilicals at their exit from a subsea structure or floating unit.
- **Touchdown point reinforcement**: Where a steel catenary riser contacts the seabed, though [[StressJoint.md|Stress Joints]] are more common for this in steel risers.

## Key Properties

All properties are defined on the stiffener type and inherited by each stiffener attachment instance.

### Core Definition

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | String | Identifier for the stiffener type | Yes | -- |
| Line type | Line type reference | The line type defining material, structural, and hydrodynamic properties; typically a profiled homogeneous pipe | Yes | -- |
| Length | Real | Length of the stiffener; non-editable if the line type is profiled (determined by profile data) | Yes | -- |

### Connection Mapping

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Connection arc length | Real | The point on the stiffener that corresponds to the protected line attachment position | Yes | -- |
| Relative to | End reference | **End A** or **End B** of the stiffener line, relative to which connection arc length is measured | Yes | End A |

The connection arc length defines how the stiffener maps onto the protected line. For example, a stiffener of length 10 with connection arc length 0 relative to End A means the stiffener extends from the attachment point over a protected arc length range of 0--10. Setting connection arc length to 5 relative to End A means the stiffener covers protected arc length 5--15.

For a bend stiffener at End A of a line, set connection arc length to 0 relative to End A. For a stiffener at End B, set connection arc length to 0 relative to End B.

### Axial Load Transfer

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Axial load/inertia transfer | Choice | **At connection point**: axial loads and inertia transferred to the protected line at the connection node only; or **Over full length**: axial loads and inertia shared along the full stiffener length | Yes | At connection point |

- **At connection point**: Suitable when axial friction between stiffener and protected line can be neglected. Other stiffener nodes have one free translational DOF (sliding axially) and, if torsion is included, one free rotational DOF.
- **Over full length**: Appropriate when contact friction is sufficient to prevent axial slipping (e.g., a Cumberland Grip connection). Each stiffener node is effectively clamped to its associated protected line node.

## Modelling Requirements

### Segmentation

The stiffener line is modelled with uniform segment length, determined by the protected line's segment length in the protected region. Two rules must be satisfied:

1. The protected region must have uniform segment length.
2. The stiffener length must be an exact multiple of that segment length.

A simple way to satisfy both is to model the protected region as a single line section with length equal to the stiffener length.

### Fluid Loading

Because the protected line is shielded from the fluid by the stiffener, OrcaFlex suppresses drag, lift, added mass, and fluid inertia loading on the protected line within the protected region. Buoyancy forces continue to be applied to both lines. The protected line's displacement is calculated from its outer diameter; the stiffener line's displacement is determined by its annulus (outer diameter minus inner diameter).

### Results Decomposition

OrcaFlex reports separate results for the protected line and stiffener line. For bend moment with linear stiffnesses:

$$BM_\text{total} = c(EI_p + EI_s)$$

where $c$ is the curvature. The protected line reports $BM_p = c \cdot EI_p$ and the stiffener reports $BM_s = c \cdot EI_s$, so $BM_\text{total} = BM_p + BM_s$. The same decomposition applies to effective tension, wall tension, shear force, torque, and stress results.

## Gotchas and Notes

- **Profile direction convention**: Stiffener profile arc length increases from End A towards End B. For a stiffener at End B, the profile must be defined with the tip at arc length 0 and the root at the maximum arc length. Use the profile graph to verify.
- **Automatic line creation**: The stiffener line is not created manually by the user. It is generated automatically by OrcaFlex when a stiffener attachment is placed on a protected line.
- **Inherited properties**: The stiffener line inherits several properties from the protected line: include torsion, segment length, statics friction, contact force application, drag formulation and wake interference, VIV data, drawing data, and results data.
- **Protected region segmentation**: Failure to satisfy the uniform segment length and exact multiple requirements will prevent the stiffener from being created.
- **Axial stiffness sharing**: With "over full length" transfer, axial load is shared between the protected line and stiffener according to their relative axial stiffnesses ($EA$). If the stiffener is much softer axially than the protected line, most axial load remains in the protected line.
- **Sensitivity to segment length**: As with any profiled line type, the straight-segment representation of the taper requires sufficiently short segments for accurate modelling. Perform segment length sensitivity studies.
- **Type re-use**: A single stiffener type can be re-used across multiple protected lines that use identical stiffeners.

## See Also

- [[Line.md|Line]] -- the protected line to which the stiffener is attached
- [[LineType.md|Line Type]] -- defines the stiffener's physical properties
- [[BendRestrictor.md|Bend Restrictor]] -- umbrella concept covering stiffeners, bend limiters, and bellmouths
- [[FlexJoint.md|Flex Joint]] -- single-node rotational stiffness attachment
- [[StressJoint.md|Stress Joint]] -- tapered steel riser element, modelled directly as a line section
- [[Clump.md|Clump]] -- concentrated mass attachment
- [[DragChain.md|Drag Chain]] -- distributed chain attachment
