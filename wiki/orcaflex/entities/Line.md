---
title: "Line"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["line", "riser", "mooring", "cable", "pipeline", "flexible-line", "finite-element", "lumped-mass", "catenary", "torsion", "seabed-interaction", "pipe-stress", "code-checks", "wake-interference", "line-contact", "line-feeding"]
source_pages:
  - "orcaflex/source-summaries/Lines.md"
  - "orcaflex/source-summaries/Linedata.md"
  - "orcaflex/source-summaries/Lineresults.md"
  - "orcaflex/source-summaries/Linetheory,Overview.md"
  - "orcaflex/source-summaries/Linetheory,Structuralmodeldetails.md"
  - "orcaflex/source-summaries/Linestatics.md"
  - "orcaflex/source-summaries/Linecontact,Data.md"
  - "orcaflex/source-summaries/Linecontact,Modelling.md"
  - "orcaflex/source-summaries/Linesetupwizard.md"
  - "orcaflex/source-summaries/Linedata,Structure.md"
  - "orcaflex/source-summaries/Linedata,Seabed.md"
  - "orcaflex/source-summaries/Linedata,Endconnections.md"
  - "orcaflex/source-summaries/Linedata,Statics.md"
  - "orcaflex/source-summaries/Linedata,Contents.md"
  - "orcaflex/source-summaries/Linestatics,Whichmethodtouse.md"
  - "orcaflex/source-summaries/Linedata,Appliedloads.md"
  - "orcaflex/source-summaries/Linedata,Fluidloads.md"
  - "orcaflex/source-summaries/Linedata,Attachments.md"
  - "orcaflex/source-summaries/Linedata,Results.md"
  - "orcaflex/source-summaries/Linedata,Feeding.md"
  - "orcaflex/source-summaries/Linedata,Mid-lineconnections.md"
  - "orcaflex/source-summaries/Lineresults,Forces.md"
  - "orcaflex/source-summaries/Lineresults,Stressstrain.md"
  - "orcaflex/source-summaries/Lineresults,Codechecks.md"
  - "orcaflex/source-summaries/Codechecks.md"
related_entities:
  - "../entities/Vessel.md"
  - "../entities/6DBuoy.md"
  - "../entities/LineType.md"
  - "../entities/Constraint.md"
  - "../entities/3DBuoy.md"
  - "../entities/Winch.md"
  - "../entities/Link.md"
  - "../entities/Shape.md"
related_concepts:
  - "../concepts/line-structural-model.md"
  - "../concepts/line-statics.md"
---

# Line

## Overview

The Line is the most important entity in OrcaFlex. It is a flexible linear element that uses a **lumped mass finite element model** to represent slender marine structures: mooring lines, flexible and steel catenary risers (SCRs), pipelines, cables, hoses, umbilicals, and truss members. A line spans from **end A** to **end B** and is modelled as a series of mass lumps (**nodes**) connected by massless springs (**segments**), analogous to beads on a necklace.

Each segment is a straight massless element that models only the **axial and torsional** properties of the line. All other properties -- mass, weight, buoyancy, drag, added mass -- are lumped to the nodes. Each node represents the two half-segments on either side of it (with end nodes representing only one half-segment). The bending properties are represented by rotational spring-dampers at each end of each segment, between the segment and the node. Where a segment pierces the sea surface, all fluid-related forces are calculated allowing for the varying wetted length up to the instantaneous water surface.

Nodes and segments are numbered 1, 2, 3, ... sequentially from end A. Segment $n$ joins nodes $n$ and $n+1$.

The line's physical properties are defined by dividing it into consecutive **sections**, each assigned a **Line Type** that holds the diameter, mass, stiffness, drag coefficients, and all other physical properties. The same Line Type can be shared across multiple sections or multiple lines.

Internally, OrcaFlex calculates forces and moments on each mid-line node using a five-stage process:
1. **Tension forces** (axial spring-damper at segment centre)
2. **Bend moments** (rotational spring-dampers between node and segment)
3. **Shear forces** (derived from bend moment gradients)
4. **Torsion moments** (torsional spring-damper, only if torsion is included)
5. **Total load** (summation of all contributions)

## Purpose & Typical Use

The Line is used for virtually every slender marine structure simulation:

- **Mooring analysis**: catenary, taut, and semi-taut mooring systems for floating platforms
- **Riser design**: steel catenary risers (SCRs), flexible risers, hybrid risers, drilling risers
- **Pipeline analysis**: in-place assessment, expansion analysis, lateral buckling, upheaval buckling
- **Pipeline installation**: S-lay, J-lay, and reel-lay analysis, pull-in operations through J-tubes
- **Cable and umbilical analysis**: power cables, control umbilicals, guide wires
- **Pipe-in-pipe systems**: inner and outer pipe contact modelling
- **Piggyback riser systems**: clamped lines modelled with offset penetrators
- **Truss structures**: structural members modelled by calculating lengths and orientations from end positions
- **Wake interference**: riser array interference with Huse, Blevins, or user-specified wake models
- **Line feeding**: payout and haul-in during installation or emergency disconnect

Lines complement rigid-body objects (Vessels, 6D Buoys, 3D Buoys) by providing the compliant, distributed-mass connections between them. Where a Line is not appropriate -- for example, a short rigid connection -- a Link or Tether may be used instead.

## Key Properties

### Model Data

| Property | Description | Options / Default |
|----------|-------------|-------------------|
| Name | Identifies the line in the model | User-defined string |
| Include Torsion | Whether torsional effects are modelled | On/Off (default: Off) |
| Top End | Which end (A or B) is the top; defines line sense and arc length measurement convention | End A / End B |
| Representation | Finite element (full lumped-mass model) or analytic catenary (lightweight analytical solver) | Finite element (default) / Analytic catenary |
| Length and End Orientations | Explicit (user-defined section lengths) or calculated from end positions (useful for truss structures) | Explicit (default) / Calculated from end positions |
| P-y Model | Horizontal soil load model for vertical lines extending beneath seabed | None (default) or named P-y model |
| Wave Calculation Method | Which kinematics method applies to this line | Specified by environment (default) or per-line override |
| Characteristic Scales | Characteristic length and force for iterative solver convergence criteria | Per-line (on all objects data form) |

### Structure

Each line is composed of one or more sections defined sequentially from end A to end B.

| Property | Description |
|----------|-------------|
| Line Type | Named set of physical properties (diameter, mass, stiffness, drag coefficients) |
| Section Weighting | Relative length allocation when length is calculated from end positions |
| Section Length | Unstretched length of the section (at zero wall tension, atmospheric pressure inside and out) |
| Expansion Factor | Multiplicative factor for thermal expansion/contraction; may be constant or time-varying via variable data. Cannot be used alongside an expansion table on the Line Type. Does NOT model payout/haul-in -- use line feeding for that. |
| Target Segment Length | Preferred segment length; segmentation is automatic (~ means use Number of Segments instead) |
| Number of Segments | Fixed segment count for the section (only when target segment length is ~) |
| Clash Check | Enables line clashing for this section (dynamic analysis only, computationally expensive) |

**Profiled line types**: If the line type is profiled, the section length is determined by the profile data. If length is calculated from end positions and differs from the profile length, the profile is truncated or extended using the last diameter entry.

### Seabed

Controls how the line interacts with the seabed. Properties can be specified globally or per arc length range via **seabed sections**.

| Property | Description |
|----------|-------------|
| Decouple Lateral and Axial Friction | Uses the decoupled friction model (otherwise coupled model) |
| Apply Contact Forces at Centreline | If off, friction forces generate a moment about the centreline. Only available when torsion is included. |
| Seabed Sections | Table of arc-length-specific overrides for normal stiffness, lateral stiffness, axial stiffness, damping, lateral friction coefficient, axial friction coefficient, and lateral/axial resistance profiles |
| Normal Stiffness | Elastic seabed normal stiffness (constant or variable data). Nonlinear soil model from environment data is NOT available per-section -- only elastic stiffness. |
| Lateral Stiffness | Seabed shear stiffness for lateral friction. ~ means use normal stiffness. |
| Axial Stiffness | Seabed shear stiffness for axial friction. ~ means use lateral stiffness. |
| Damping | Proportional damping (% of critical). Always zero under implicit integration. |
| Friction Coefficients | Lateral and axial friction coefficients per arc length. N/A means use line type values. |
| Resistance Profiles | Variable data tables of normalised resistance vs displacement, with unloading stiffness. Zero at zero displacement is mandatory. Coulomb friction can be disabled by setting friction coefficients to zero. |
| Covered Sections | Models buried lines with cover resistance against upheaval buckling. Defines as-buried seabed penetration, cover type, cover height (constant, variable data, or Python cover height model), and warn-if-leaves-cover option. |

**Key seabed warnings**:
- Arc length boundaries for seabed sections and covered sections should NOT lie exactly on a node (numerical precision issues)
- Each node can have at most one bespoke value per property
- Bespoke friction coefficients are not applied in analytic catenary calculations
- For a standard (non-restart) analysis, as-buried seabed penetration of ~ should be used with care -- the reset position may not be appropriate

### Contents

Defines the internal fluid within the line. Four methods are available.

| Property | Description |
|----------|-------------|
| Contents Method | **Uniform**: entire line filled with constant-density fluid. **Free-flooding**: filled with seawater to instantaneous water surface. **Slug flow**: spatial and temporal density variation with flowing patterns. **Tabular**: general function of time and/or arc length for density, temperature, pressure, flow rate, flow velocity. |
| Include Axial Contents Inertia | Excludes axial translational contents inertia when off (e.g., drilling riser in emergency disconnect). Lateral and rotational contents inertia are always included. |
| Contents Temperature | Used with line type expansion tables; set to ~ if not needed. |
| Contents Pressure | Gauge pressure at the reference Z level. All pressures in OrcaFlex are gauge pressures (relative to atmospheric, minimum -101.3 kPa). |
| Reference Z Level | Z coordinate where pressure is specified. ~ means top end Z in reset state. Only for uniform and slug flow methods. |

**Uniform contents** further defines contents density and mass flow rate (positive = A to B).

**Slug flow** defines flow velocity (constant or time-varying), density between slugs, and a contents pattern table specifying groups of slugs (number, density, length, distance between slugs, reference point, and reference time).

**Tabular contents** requires a complete $(t, s)$ grid over all independent variables. Ditto (") values propagate from the row above. Interpolation uses a sophisticated "propagated" scheme that correctly handles propagating slug patterns between time slices. A nominal contents density is required for reset-state visualisation.

### Statics

Per-line settings controlling the line statics calculation, which feeds into whole system statics.

| Property | Description |
|----------|-------------|
| Included in Statics | Exclude a problematic line during model building. Lines excluded from statics have no results and prevent dynamics from running. |
| Step 1 Method | **Quick** (simple approximation, neglects seabed/buoyancy). **Analytic catenary** (accounts for seabed and buoyancy). **Catenary** (most common; equilibrium allowing weight, buoyancy, drag; ignores bend stiffness and shapes). **Spline** (3D spline through user-defined control points; good for slack/neutrally buoyant lines). **Prescribed** (straight/curved track on seabed; for pull-in analysis). **User specified** (explicit node positions). |
| Step 2 Method | **None** (leave at step 1 position) or **Full statics** (iterative equilibrium with full bend stiffness and solid contact). |
| Seabed Friction Policy | **None** (no friction in statics). **As laid** (friction acts towards assumed originally-laid position, defined by lay azimuth and as-laid tension). **Restart** (initialise from parent simulation history). |
| Lay Azimuth | Direction the line was originally laid, from bottom end towards top end. The popup menu has a "set lay azimuth" shortcut. Convergence degrades as the angle between lay azimuth and the vertical plane through the line ends increases. |
| As Laid Tension | Effective tension during original lay, used to determine as-laid node positions for friction. |

### Fluid Loads (Drag and Wake)

| Property | Description |
|----------|-------------|
| Drag Formulation | **Standard**, **Pode**, or **Eames** -- determines how drag force varies with incidence angle. Applies to the whole line. |
| Disturbance Vessel | Applies sea state disturbance from a particular vessel to this line section. |
| Wake Generated | Upstream section generating wake (uses a defined wake model: Huse, Blevins, or user-specified) |
| Reacts to Wake | Downstream section subject to wake from upstream lines |
| Wake Models | Named models defining drag reduction and lift effects as a function of downstream position. Huse models velocity and drag reduction only. Blevins adds wake lift force. User-specified defines custom drag/lift coefficient factor tables with optional symmetry reflection. |

**Wake key notes**:
- Wake modelling does NOT include same-line wake effects; split the line into two distinct lines to model wake across a sag bend
- OrcaFlex does NOT model combined wake effects; the strongest single upstream wake dominates at each downstream node
- Wake is based on the undisturbed steady relative velocity -- a wake-generating section's own wake does not account for velocity reduction from wakes further upstream
- Wake effects are steady-state; no convection time delay, no wave motion effects

### Applied Loads

| Property | Description |
|----------|-------------|
| Position (x, y, z) | x and y are relative to node axes, z is the arc length measured from either end A or end B. Load applies at the node whose reference arc length is closest to z. |
| Load Type | Global axes or local node axes |
| Applied Force | Components may be constant, tabular variable data, Python applied load, or external function |
| Applied Moment | Same sources as force; ignored unless torsion is included |

### End Connections

Each line end (A and B) can be independently connected.

| Property | Description |
|----------|-------------|
| Connect to Object | **Free**, **Fixed**, **Anchored**, or connected to a Vessel, 6D Buoy, 3D Buoy, Constraint, Winch, Link, another Line, or Turbine blade |
| Position (x, y, z) | Connection coordinates in the parent object's axes |
| End Offset | Only when length is calculated from end positions. Offsets the line end from connection coordinates along the A-B direction. Positive = into the line. |
| Height Above Seabed | For anchored connections only (non-profiled line types). Coupled to connection z-coordinate. Setting to 0 avoids unrealistic seabed reaction forces by positioning the node centreline at $d/2$ above seabed. |
| Orientation | Azimuth and declination define Ez (the no-moment direction). Gamma defines Ex and Ey (rotation about Ez). Ez convention: **into** the line at end A, **out of** the line at end B. |
| Connection Stiffness | Modelled as a ball-joint. Bending stiffness (x and y): zero (free), finite (flex joint), infinity (rigid), or variable data (nonlinear). x and y equal (~) = isotropic; different = non-isotropic (requires torsion). Twisting stiffness: linear only, requires torsion. **Use infinity for rigid connections, not large finite values** (numerical instability). |
| Connection Damping | Damping moment $-C\omega$ where $\omega$ is angular velocity in deg/s. Only available with torsion. |
| Release at Start of Stage | Disconnects the line end at a given simulation stage |

### Mid-Line Connections

Connect mid-line nodes (not end nodes) to parent objects. Key differences from end connections:
- Multiple connections per line; each node at most one
- Always **rigid** connections (no stiffness/damping)
- Use intermediate Constraints for flexibility at mid-line points
- When torsion is included, all rotational DOF determined by parent; without torsion, only bending DOF
- Not compatible with: length calculated from end positions, spline/prescribed step 1 statics methods
- A line with mid-line connections can only be a supported/splined line in line contact if it includes torsion

| Property | Description |
|----------|-------------|
| Arc Length | Measured from end A or end B; connects node nearest this arc length |
| Connection | The parent object (can be another line) |
| Position | In parent object axes, or global axes for fixed/anchored |
| Orientation | Azimuth, declination, gamma as per end connections |
| Release at Start of Stage | Optional disconnection |

### Attachments

Items connected along the line: clumps (buoyant or heavy), drag chains, flex joints, stiffeners, and cloned 6D buoys.

| Property | Description |
|----------|-------------|
| Attachment Type | A clump type, drag chain type, flex joint type, stiffener type, or an existing 6D buoy |
| Position (z) | Arc length; attached at the nearest node |
| Node Arc Length | Reference arc length of the connection node |
| Orientation | For 6D buoy attachments only: rotation 1, 2, 3 |
| Name | For result selection (not available for clumps) |

**6D buoy attachments**: Cloned from an existing 6D buoy. The parent buoy cannot be deleted while clones exist. Requires torsion on the line. Efficient for many identical buoys.

### Line Feeding

Dynamically introduces or removes line from the active model during simulation. Defined independently for end A and end B.

| Property | Description |
|----------|-------------|
| Initial Arc Length | Arc length of the active line end in reset state. ~ means coincident with the full line end. |
| Payout Rate | Positive = payout, negative = haul-in. May be constant or time-varying. |
| Apply Ramp | Ramp the payout rate during build-up (recommended to avoid statics-dynamics discontinuities). |
| Shortest Viable Segment Factor | Fraction of reference unstretched length for new segments. Balance between minimising discontinuous behaviour and maintaining convergence. |
| Use Smooth Growth | Slow node introduction/removal to minimise noise. Recommended unless it causes convergence problems. |

### Results / Logging

| Property | Description |
|----------|-------------|
| Log Results | Enables/disables simulation results for this line (default: enabled) |
| Log Velocity | Direct logging (more accurate, larger files) vs numerical differentiation from position |
| Log Acceleration | Direct logging or numerical differentiation from velocity or position |
| Arc Length Axis | Horizontal (default) or vertical (typically for vertical risers) |
| Axis Inverted | Reverse axis directions on range graphs (match physical layout) |

**Recommendation**: Log at least velocity when line feeding is active, to avoid repeated-value artefacts in acceleration when derived from twice-differentiated position.

## Results Categories

Line results are organised into eleven categories:

1. **Positions** -- node coordinates, arc lengths
2. **Motions** -- velocities, accelerations
3. **Angles** -- node orientations, relative angles
4. **Forces** -- effective tension, wall tension, normalised tension, shear force, sidewall pressure ($T_\mathrm{e}|\vec{c}|$), VIV vortex forces, inline drag amplification factor
5. **Moments** -- bend moments, torsion moments
6. **Contact** -- seabed contact, line contact, clearance
7. **Pipe stress / strain** -- von Mises stress, hoop stress, bending stress, axial strain, ZZ strain, max pipelay von Mises strain
8. **Code checks** -- API RP 2RD, API STD 2RD, API RP 1111, DNV ST F101, DNV OS F201, PD 8010
9. **Fluid loads** -- drag, added mass, buoyancy forces
10. **End loads** -- connection forces and moments at line ends
11. **User defined** -- custom results

Results are specified by arc length (or node number) and, for stress/strain variables, polar coordinates $(r, \theta)$ within the cross section. Radial position can be inner, outer, mid, or user-specified. Special rows are dedicated to end A, end B, and the touchdown point (first node on seabed from the top end). Results are reported at the nearest appropriate **result point** (node, mid-segment point, or line end).

When line feeding is active, the arc length specified is the **reference arc length** (invariant label), not the **actual arc length** (which may vary with time).

### Stress Calculation Limitations

Stress results are meaningful only for **steel or titanium risers**, not composite flexible risers, ropes, or chains. Nonlinear axial stiffness generally prevents accurate stress calculation (the exception is a homogeneous pipe with nonlinear stress-strain where stresses follow the stress-strain curve, provided tension remains linear-elastic). Stress concentrations at joints, connectors, and end fittings are not accounted for.

## Relationships

- **[[../entities/Vessel.md]]** -- most common end-connection parent; provides motions, disturbance, and connection point
- **[[../entities/6DBuoy.md]]** -- alternative end connection or cloned attachment; provides 6-DOF boundary conditions
- **[[../entities/3DBuoy.md]]** -- alternative end connection with 3-DOF motion
- **[[../entities/LineType.md]]** -- defines all physical properties (diameter, mass, stiffness, drag, friction, stress, limits, contact) per section; a line has no properties without at least one line type
- **[[../entities/Constraint.md]]** -- connected at line ends or via mid-line connections to provide flexible degrees of freedom; free constraints are especially useful for truss structure nodes
- **[[../entities/Winch.md]]** -- can connect to line ends for active tension control
- **[[../entities/Link.md]]** -- can connect to line ends; short rigid alternative to a line segment
- **[[../entities/Shape.md]]** -- elastic solids that lines contact (modelled similarly to line contact penetrators)
- **Cover Types** -- define material properties for buried line cover resistance (upheaval buckling)
- **P-y Models** -- define horizontal soil resistance for vertical lines extending below seabed

Internally, the Line depends on its sections' Line Types for all structural, hydrodynamic, and contact properties. The five-stage calculation process uses segment-level spring-dampers and node-lumped properties.

## Common Workflows

### 1. Creating a Line
Use the **Line Setup Wizard** (Calculation menu, available in reset state) to iteratively adjust line length (modifying a specified section length) or anchor position (along the lay azimuth) to achieve target values. Define a target variable, target value, tolerance, and measurement point for each included line. The wizard uses multi-dimensional Newton's method. Alternatively, build the line manually by defining sections, line types, end connections, and statics settings.

### 2. Configuring Line Type and Structure
Create or select a Line Type for each section. Define the section lengths, target segment lengths (preferred over fixed segment counts -- allows length changes without altering segment size), and any expansion factors. Use the profile graph to check inner/outer radii variation.

### 3. Setting End Connections
Define how each end connects (to a vessel, buoy, anchored, etc.), the connection position, and the orientation using azimuth/declination/gamma angles. For anchored connections, set height above seabed to 0 to avoid unrealistic seabed reaction forces. Choose between rigid (infinity), free (zero), or flex-joint (finite) stiffness. Include torsion if non-isotropic bending stiffness or twisting stiffness is needed.

### 4. Choosing the Statics Method
The default is **catenary** for step 1 followed by **full statics** for step 2. This gives a fast initial estimate then refines it with full bend stiffness and solid contact. Switch to **spline** for slack or neutrally buoyant lines. Use **prescribed** for pull-in analysis. When setting up spline control points, temporarily set step 2 to none to refine the spline shape before enabling full statics. If full statics fails to converge, adjust statics convergence parameters or improve the step 1 starting shape.

### 5. Running Analysis and Interpreting Results
After statics and dynamics, select results by category and specify positions on the line. Use range graphs to check for curvature spikes indicating unstable equilibrium. Use XY graphs and time histories for detailed assessment. For stress results, verify the cross-section position $(r, \theta)$ is correctly specified.

### 6. Setting Up Code Checks
Six design codes are supported. Input data for code checks do not affect the simulation and can be edited post-hoc. Data is either model-wide (single value) or per line type. Results are available through the code checks result category.

### 7. Modelling Line Contact
Create a line contact relationship selecting a penetrating line and splined line. Choose inside (pipe-in-pipe), around (constraining), or outside (clashing) configuration. Use penetrator discretisation when diameters are very similar. Enable containment for automatic fluid load shielding of inner lines. For piggyback systems, use offset penetrator locations.

### 8. Setting Up Wake Interference
Define wake models (Huse, Blevins, or user-specified). Enable wake generation on upstream sections and wake reaction on downstream sections. To model same-line wake across a sag bend, split the line into two distinct lines.

## Gotchas & Notes

**Torsion requirements**: If you include torsion, you must define gamma angles at both end connections. Always use **full statics** when torsion is included -- otherwise the simulation starts from a position not in torsional equilibrium, leading to instability. Applied moments, non-isotropic ball joints, 6D buoy attachments, and line contact as supported/splined line all require torsion.

**End orientation conventions**: The no-moment direction Ez is **into** the line at end A but **out of** the line at end B. This asymmetry is a common source of modelling errors.

**Rigid connections**: Use **infinity** for rigid end connections, not a very large finite stiffness. Large finite values can cause numerical instability; infinity is handled differently internally.

**Height above seabed**: For anchored ends, set height above seabed to 0. Otherwise the end node penetrates the seabed by $d/2$, generating unrealistic reaction forces, curvature, and bend moments at the end.

**Statics convergence**: The catenary and quick methods ignore contact with solids. A line may converge to a position on the wrong side of a solid. Use the spline method to guide the line, or use a tether. For lines on the seabed with friction, there is no unique static position -- the Seabed Friction Policy must define an as-laid history.

**Analytic catenary limitations**: Only restricted results are available. Bespoke seabed friction coefficients are ignored; only the underlying line type coefficients are used. The analytic catenary and catenary methods both fall back to the quick method on convergence failure.

**Stress calculation validity**: Stress results assume a simple homogeneous cylinder. They are not valid for composite flexible risers, ropes, or chains. Nonlinear stiffness (except homogeneous pipe with nonlinear stress-strain within linear-elastic range) prevents accurate stress calculation. Stress concentrations at joints are not captured.

**Line feeding arc length confusion**: When line feeding is active, the arc length in the results position table is the **reference arc length** (a fixed label), not the actual arc length (which varies with payout/haul-in). End A/end B result rows return data for the instantaneous active end node.

**Length calculated from end positions**: Cannot be used with mid-line connections. For profiled line types, if the calculated length differs from the profile length, the profile is truncated or extended.

**Mid-line connections restrictions**: Incompatible with spline and prescribed step 1 statics methods. The line requires torsion to be a supported or splined line in a line contact relationship.

**Expansion factor vs line feeding**: The expansion factor modifies strain and affects effective tension. It does NOT change mass, buoyancy, or drag. For actual payout/haul-in of line, use the line feeding feature instead.

**Containment modelling caveats**: Attachments (clumps, drag chains, stiffeners, 6D buoys) do NOT experience containment -- their fluid conditions ignore the outer line. When the outer line uses uniform contents, an inner line protruding from the ends is still treated as fully contained even though physically exposed. VIV modelling and lift forces are disabled on any node with any containment; this creates a force discontinuity at containment boundaries.

**Seabed section boundaries**: Do not place arc length boundaries exactly on nodes -- numerical precision may make it unpredictable which side the node falls on.

**Maximum von Mises stress**: With torsion excluded, evaluated at 4 points in the plane of bending. With torsion included, evaluated on a 36x5 grid (36 theta angles by 5 radial positions) across the pipe wall.

**Code check data**: Can be edited after a simulation has completed without re-running, since code check inputs do not influence the simulation.

## See Also

- [[../entities/Vessel.md]] -- common top-end connection providing motions and disturbance
- [[../entities/6DBuoy.md]] -- alternative end connection and attachment parent
- [[../entities/LineType.md]] -- defines all structural and hydrodynamic properties per section
- [[../entities/Constraint.md]] -- provides flexible degrees of freedom at mid-line or end connections
- [[../concepts/line-structural-model.md]] -- detailed theory of the five-stage finite element model
- [[../concepts/line-statics.md]] -- line statics calculation, policies, and convergence
- [[../entities/Linecontact,Data.md]] -- line contact data reference (penetrators, stiffness, friction)
- [[../entities/Linecontact,Modelling.md]] -- line contact modelling: pipe-in-pipe, piggyback, containment
