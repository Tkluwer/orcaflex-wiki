---
title: "Stress Joint"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["stress-joint", "tapered", "riser", "profiled-line-type", "steel", "titanium", "arc-length-convention", "segment-length-sensitivity"]
source_pages:
  - "orcaflex/source-summaries/Modellingstressjoints.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/LineType.md"
  - "orcaflex/entities/Stiffener.md"
  - "orcaflex/entities/BendRestrictor.md"
  - "orcaflex/entities/FlexJoint.md"
related_concepts:
  - "orcaflex/concepts/profiled-line-types.md"
  - "orcaflex/concepts/segment-length-sensitivity.md"
---
# Stress Joint

## Overview

A stress joint is a tapered joint on a riser that spreads bending loads over a critical section, reducing peak stresses at the connection point where the riser enters a rigid structure. Typically fabricated from steel or titanium, the stress joint uses a progressively increasing cross-section (tapering from thin to thick) to shift the point of maximum curvature away from the connector and distribute it over a longer length.

In OrcaFlex, stress joints are modelled directly as part of the [[Line.md|Line]] using **profiled line types** -- specifically, a line type of the homogeneous pipe category whose outer diameter varies with arc length according to a user-defined profile. Unlike a [[Stiffener.md|Stiffener]] (which is modelled as a separate line attachment), the stress joint is an integral section of the line itself. This reflects the physical reality: a stress joint is typically welded or flanged directly into the riser, becoming part of the continuous structure.

## Purpose and Typical Use

Stress joints are used at the critical connection points of rigid or steel catenary risers (SCRs) and top-tensioned risers (TTRs). Common applications include:

- **SCR hang-off**: The top connection of a steel catenary riser to a floating platform, where vessel motions induce large bending moments.
- **SCR touchdown**: The seabed touchdown zone, though in practice flex joints or bend stiffeners are also used in this region.
- **Top-tensioned riser connections**: At the top and bottom connectors of TTRs, where tension and vessel motions combine to create high bending loads.
- **Subsea wellhead connections**: Where a rigid jumper or flowline connects to a wellhead or manifold.

Stress joints differ from bend stiffeners principally in material and modelling approach:
- **Material**: Steel or titanium (stress joint) vs polyurethane (bend stiffener).
- **Modelling**: Integral line section (stress joint) vs separate attachment line (bend stiffener).
- **Connection**: Welded/flanged (stress joint) vs clamped/sleeved (bend stiffener).

## Setup Procedure

Modelling a stress joint in OrcaFlex involves creating a profiled line type and assigning it to the appropriate line section:

1. **Create a line type** with the **homogeneous pipe** category. Set the inner diameter, material properties (Young's modulus, Poisson ratio, material density), and hydrodynamic properties ($C_d$, $C_a$, etc.) for the stress joint material.
2. **Create a variable data source** of type "line type diameter" that defines the outer diameter profile along the stress joint's arc length. The profile typically starts with the thick end (connector side) and tapers to match the riser pipe diameter.
3. **Set the line type outer diameter** to reference this variable data source.
4. **Assign the profiled line type** to the appropriate line section via the line data form structure page.

## Key Properties

Stress joints have no dedicated form or attachment type in OrcaFlex -- they are configured entirely through line type and variable data:

| Property | Source | Description |
|----------|--------|-------------|
| Outer diameter profile | Variable data source | Tapered diameter varying with arc length along the stress joint |
| Inner diameter | Line type data | Typically constant bore through the stress joint |
| Material properties | Line type data | $E$, $\nu$, density for steel or titanium |
| Hydrodynamic coefficients | Line type data | $C_d$, $C_a$, etc., for the stress joint outer surface |
| Segment length | Line structure data | Must be short enough to accurately resolve the taper |

## Arc Length Convention and the End B Trap

This is the single most common configuration error with stress joints. Profile arc length in a line section increases from End A towards End B. Since stress joints are thick at the connector end and thin at the riser end, the profile should have:

- **Thick end at arc length 0** (the connector end)
- **Thin end at the maximum arc length** (the riser side)

This works naturally for a stress joint at **End A** of a line. For a stress joint at **End B**, the default profile direction places the thick end at the wrong end --  the taper points the wrong way. The fix is to use the **reverse** button on the variable data form to flip the profile direction. Always verify correct orientation using the **line profile graph** available from the line data form.

## Segmentation

OrcaFlex line segments are straight; the outer diameter is constant over each segment, evaluated at the segment midpoint. Accurate modelling of the taper requires:

- **Short segments** in the stress joint region to capture the diameter variation.
- **Sensitivity studies** on segment length to ensure convergence of bending moment and stress results.

Since stress joints are placed in regions of concentrated stress that already demand short segments for accuracy, the straight-segment limitation is generally not a practical problem.

## Relationships

- **Part of**: A stress joint is a section of a [[Line.md|Line]], not a separate object or attachment.
- **Modelled by**: A profiled [[LineType.md|Line Type]] of the homogeneous pipe category, with a variable data source for the outer diameter profile.
- **Compared with**: [[Stiffener.md|Stiffener]] -- a separate attachment line for polyurethane bend stiffeners; [[BendRestrictor.md|Bend Restrictor]] -- the umbrella concept for bend control; [[FlexJoint.md|Flex Joint]] -- a single-node rotational stiffness attachment.

## Gotchas and Notes

- **End B orientation trap**: This is by far the most common error. A stress joint at End B will have its taper pointing the wrong way unless the profile data is explicitly reversed. Always use the profile graph to verify.
- **Segment length convergence**: Do not assume a visually smooth profile in the graph is sufficient. Run sensitivity studies: halve the segment length and check that key results (bend moment, stress) do not change materially.
- **Homogeneous pipe category required**: The line type must be homogeneous pipe, because the stress joint requires a solid cross-section with a defined bore.
- **Profile direction applies to bend stiffeners too**: The same End A to End B convention affects [[Stiffener.md|Stiffener]] profile data. The profile graph check is equally important for both.
- **Not a separate attachment**: Unlike stiffeners, stress joints are not attachments. They do not appear on the attachments data form and are not selectable as an independent result source. They report results as part of the line section to which they belong.
- **Material density matters**: Since the stress joint has a varying cross-section, the mass per unit length varies along its length. Ensure the material density in the line type data is correct to get the right mass distribution.
- **Inner diameter**: The bore is typically constant, but can vary if the stress joint includes a bore transition. Define this as a separate variable data source if needed.

## See Also

- [[Line.md|Line]] -- the riser line containing the stress joint section
- [[LineType.md|Line Type]] -- defines the stress joint's material and hydrodynamic properties
- [[Stiffener.md|Stiffener]] -- the attachment-based approach for polyurethane bend stiffeners
- [[BendRestrictor.md|Bend Restrictor]] -- umbrella concept for bend control devices
- [[FlexJoint.md|Flex Joint]] -- single-node rotational stiffness attachment
- [[Clump.md|Clump]] -- concentrated mass attachment
- [[DragChain.md|Drag Chain]] -- distributed chain attachment
