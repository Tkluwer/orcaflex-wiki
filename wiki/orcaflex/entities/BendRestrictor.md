---
title: "Bend Restrictor"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["bend-restrictor", "bellmouth", "bend-limiter", "bend-stiffener", "curvature", "lock-out-radius", "OrcaBend"]
source_pages:
  - "orcaflex/source-summaries/Modellingbendrestrictors.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/LineType.md"
  - "orcaflex/entities/Shape.md"
  - "orcaflex/entities/Stiffener.md"
  - "orcaflex/entities/FlexJoint.md"
  - "orcaflex/entities/StressJoint.md"
related_concepts:
  - "orcaflex/concepts/bend-restrictor-design.md"
  - "orcaflex/concepts/nonlinear-bend-stiffness.md"
  - "orcaflex/concepts/end-force-angle.md"
---
# Bend Restrictor

## Overview

A bend restrictor is any device or feature that controls, restricts, or limits bending on a [[Line.md|Line]] in OrcaFlex. It is an umbrella concept covering three distinct sub-types, each with its own modelling approach:

1. **Bellmouth**: A curved surface providing support that limits the line's curvature by physically constraining it. Modelled in OrcaFlex using a curved plate (a [[Shape.md|Shape]] object).
2. **Bend limiter**: A device that has negligible effect below a certain lock-out curvature but prevents curvature from exceeding that threshold. Modelled using nonlinear bend stiffness in a line type, or using the [[Stiffener.md|Stiffener]] attachment.
3. **Bend stiffener**: A tapered element (typically polyurethane) that provides increased bend stiffness to distribute bending over a longer distance, reducing peak curvature. Modelled using the [[Stiffener.md|Stiffener]] attachment with a separate stiffener line.

The common purpose across all three is to protect a flexible line (riser, umbilical, cable) from over-bending at critical locations -- most commonly at end connections where the line exits a rigid structure.

## Purpose and Typical Use

Bend restrictors are deployed wherever a line is vulnerable to excessive bending. The choice of sub-type depends on the mechanical design of the physical device and the nature of the protection required:

| Sub-type | When to use | OrcaFlex modelling |
|----------|------------|-------------------|
| Bellmouth | A flared rigid guide at a J-tube or I-tube exit | Curved plate shape |
| Bend limiter | Mechanical interlocks that lock at a minimum bend radius | Nonlinear bend stiffness in line type, or stiffener attachment |
| Bend stiffener | Polyurethane cone that adds progressive bending resistance | Stiffener attachment with profiled homogeneous pipe line type |

## Sub-Type Modelling Details

### Bellmouth

A bellmouth is represented by a curved plate shape. The principal design criterion is that the bellmouth angle must be greater than the maximum end force Ez angle experienced by the line. For non-radially-symmetric bellmouths, OrcaFlex reports end force Ezx angle (component in the local $xz$ plane) and Ezy angle (component in the local $yz$ plane).

### Bend Limiter

Bend limiters are modelled using nonlinear bend stiffness with two regimes:
- **Low stiffness** for curvature below the lock-out curvature (ideally close to zero).
- **High stiffness** for curvature above the lock-out curvature (typically one to two orders of magnitude greater than the protected line stiffness).

A smooth transition between the two stiffness regimes is recommended to avoid numerical instability. The limiter can be modelled either by a single combined line type (accounting for both protected line and limiter properties) or by using the [[Stiffener.md|Stiffener]] attachment with a general-category line type having nonlinear bend stiffness. The stiffener approach maintains separation of protected line and limiter data, which can be helpful for QA.

**Design equations**:
- Limiter length must be at least $\theta r$, where $\theta$ is the end force Ez angle and $r$ is the lock-out radius.
- The limiter must withstand the maximum bend moment $m = r p$, where $p$ is the bend restrictor load (also called pseudo-curvature).

### Bend Stiffener

Modelled as two separate lines -- the stiffener and the protected line -- using the stiffener attachment system. See the dedicated [[Stiffener.md|Stiffener]] entity page for full details on data setup, segmentation requirements, and axial load transfer.

## Design Workflow

When the stiffener design is not yet known and analysis is needed to establish design loads, the recommended procedure is:

1. Run a preliminary analysis without any bend stiffener, modelling the line with a pinned end (zero bending stiffness at the end connection).
2. Extract an X-Y graph of end force against end force Ez angle for the first segment, covering the full range of loading conditions.
3. In practice, three points often suffice: maximum tension, maximum angle, and maximum bend restrictor load. These can be extracted as linked statistics.
4. Combine results from multiple load cases by exporting to spreadsheet, superimposing, and identifying the design envelope.
5. Pass the load envelope to the stiffener manufacturer for detailed design, or use OrcaBend (Orcina's dedicated bend stiffener design program).

**Important**: End force Ez angle is an absolute magnitude (always positive). If a signed value is needed for fatigue analysis (defining out-to-out load cycles), use end force Ezx or Ezy angle.

## Relationships

- **Contains**: The bend restrictor concept encompasses bellmouths, bend limiters, and bend stiffeners.
- **Modelled by**: [[Shape.md|Shape]] (bellmouths), line type nonlinear bend stiffness (bend limiters), or [[Stiffener.md|Stiffener]] attachment (bend stiffeners and some bend limiters).
- **Applied to**: [[Line.md|Line]] at critical locations, typically end connections.
- **Related to**: [[StressJoint.md|Stress Joint]] -- a tapered steel riser joint that also addresses bending at connections, but as an integral part of the line section rather than a separate attachment.

## Gotchas and Notes

- **Bellmouth angle must exceed end force angle**: If the bellmouth angle is too small, the line will pull out of the bellmouth under extreme loading. Always check both Ezx and Ezy components for non-symmetric bellmouths.
- **Bend limiter stiffness transition**: Avoid an abrupt stiffness step at the lock-out curvature. A sharp transition can cause numerical instability. Use a smooth ramp over a small curvature range.
- **Stiffener vs bend limiter modelling choice**: Using the stiffener attachment for a bend limiter keeps data separated, but introduces the complexity of satisfying segmentation requirements for the stiffener line. The combined line type approach is simpler but mixes concerns.
- **End force Ez angle is unsigned**: This trips up fatigue analysis. Use Ezx or Ezy components to get signed values for load cycle definition.
- **Load envelope methodology**: A single analysis case rarely captures the full design envelope. Multiple extreme load cases must be combined, typically by exporting to a spreadsheet.
- **OrcaBend**: Orcina provides the separate OrcaBend program specifically for bend stiffener design. It can automate the iterative design process that would be manual in OrcaFlex alone.

## See Also

- [[Line.md|Line]] -- the line object that bend restrictors protect
- [[Stiffener.md|Stiffener]] -- the OrcaFlex attachment for modelling bend stiffeners and some bend limiters
- [[Shape.md|Shape]] -- used for modelling bellmouths via curved plates
- [[LineType.md|Line Type]] -- nonlinear bend stiffness configuration for bend limiters
- [[FlexJoint.md|Flex Joint]] -- single-node rotational stiffness alternative
- [[StressJoint.md|Stress Joint]] -- tapered riser joint for steel catenary risers
- [[Clump.md|Clump]] -- concentrated mass attachment
- [[DragChain.md|Drag Chain]] -- distributed chain attachment
