---
title: "Line contact: Modelling"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linecontact,Modelling.htm"
toc_path: "Modelling, data and results|Lines|Line contact"
source_hash: "e48ada84a62b15766dc815b1410c874963fa316b.html"
topics: [line-contact, modelling, penetrators, spline, contact-detection, containment, piggyback, pipe-in-pipe]
entities_referenced: ["Line", "6D Buoy", "Shape"]
concepts_referenced: ["line-contact", "line-clashing", "penetrators", "splined-line", "contact-surface", "containment-scaling", "penetrator-discretisation", "fluid-load-containment", "VIV"]
related_pages: ["Linecontact,Data.md", "Linetheory,Clashing.htm", "Shapetheory.md", "Modellingnonlinearhomogeneouspipes.md", "Supports,Modelling.md"]
last_ingested: "2026-05-05"
---
# Line contact: Modelling

## Summary
This page comprehensively documents the OrcaFlex line contact facility, which models contact between pairs of lines. It compares line contact versus line clashing, explains the interaction model (penetrators on a penetrating line contacting a splined cylindrical surface), the three contact configurations (inside, around, outside), offset penetrators for piggyback systems, containment scaling, fluid load shielding, penetrator discretisation, and splined line load distribution issues.

## Key Content

### Overview
The line contact facility enables modelling of contact between pairs of lines, working by placing *penetrators* at the nodes (or other points) of one line, which then contact and *penetrate* the inside or outside surface of a curved cylinder representing the other line. Use cases include:
1. Pipe-in-pipe systems, pull-in operations
2. Constraining one line to follow another (e.g., choke and kill lines, guide wires, piggy-back risers)
3. One line striking the outer surface of another (riser interference)

### Line Contact Versus Line Clashing
OrcaFlex has two ways of modelling line-line contact: **line contact** and **line clashing**.

| Aspect | Line Contact | Line Clashing |
|--------|-------------|---------------|
| Contact type | Point-surface contact (penetrators at nodes) | Segment-segment contact |
| Internal contact | Yes (pipe-in-pipe, J-tube pull-in) | No (only outer surfaces) |
| Friction | Axial and circumferential during dynamics | Not included |
| Sliding contact | Yes, even with large relative movement | No (locking at nodes) |
| Pass-through risk | Yes if nodes spaced wider than splined line OD (mitigated by short segments or extra penetrators) | No (whole segment checked) |
| Analysis types | Static and dynamic | Dynamic only |
| Same-line contact | No (must split into separate lines) | Yes (automatic) |

### Interaction Model
The line contact model is a relationship between two distinct lines:
- **Splined line**: Has a smooth spline curve fitted between nodes, allowing representation as a smooth cylinder.
- **Penetrating line**: Has penetrators at its nodes that interact with the splined line's contact cylinder.

**Note:** The splines used for line contact modelling are distinct from splines used for a line's step 1 statics method.

By default, penetrators are coincident with line nodes, but their distribution and offset may be user-defined. When contact occurs, force and moment are applied to the penetrator, transferred to its node. An equal and opposite load is applied to the contact surface, transferred to the splined line segment nodes.

The contact model follows the same approach as contact between lines and elastic solid shapes. Friction can be applied during dynamic simulation. Relative motion leads to rolling or sliding contact; lines cannot be 'locked' together.

#### Three Contact Configurations

**Penetrating line is inside:** The contained inner line is represented by the penetrating line, the containing outer line by the splined line. Penetrators contact the inner surface (bore) of the containing line. The bore is the only contact surface, so contained nodes cannot escape other than by running off the end of the containing line.

**Penetrating line is around:** Some or all penetrating line nodes have penetrators which constrain the splined line. Lines do not interact at other points. The splined line runs within the annular constraining penetrators and can move relative to them.

**Penetrating line is outside:** Neither line is expected to be inside the other; nodes of the penetrating line contact the outer surface of the splined line cylinder. It is not usually important which line is chosen to have penetrators.

### Offset Penetrators
If specific penetrator locations are defined, penetrators may be offset from the nodes of the penetrating line. One expected use is representing piggyback riser systems, where lines are clamped together with a fixed offset rather than being inside one another. Both the "around" and "inside" models can be used with offset penetrators to represent clamp behaviour.

### Splined Line Cylindrical Solid Diameter
The elastic contact cylinder takes its diameter from the line types of the splined line segments. The **outer contact diameter** is used for outside/around contact; the **inner contact diameter** for inside contact.

At a line type boundary where diameter changes, OrcaFlex interpolates linearly over 10% of the segment length on each side of the node, to avoid a discontinuity that could cause instability.

### Splined Line Distribution of Contact Loads
When the splined line does not include torsion and uses either variable data for bend stiffness or a stress-strain relationship for Young's modulus, simulation convergence difficulties can arise. The explanation: contact with the spline occurs between segment ends, so contact load at segment end nodes should contain both force and moment. Lines without torsion cannot receive moments directly at nodes; instead, shear forces on neighbouring nodes represent the moment. When bend stiffness is discontinuous (variable data or stress-strain), these shear forces may be discontinuous, causing convergence issues.

**Solution:** Include torsion on the splined line; then nodes can receive moments directly.

### Containment Scaling
When a penetrating line is inside or around a splined line, one line may protrude from the end of the other. Scaling is applied to the line contact force in this case. Scaling may also be applied to the contained line's interaction with the seabed, elastic solids, and fluid kinematics (if containment is enabled).

Scaling for line contact depends on the proportion of contact length per penetrator that overlaps with the splined line length. Scaling for contained line seabed/solid/fluid interaction depends on the proportion of line length per node that overlaps with the containing line length. The angle between the two lines is ignored.

#### Scaled Fluid Loads (Containment Enabled)
When a penetrating line is inside or around a splined line, OrcaFlex can automatically shield the contained length of inner line from environmental fluid forces, instead applying fluid forces from the contents fluid and contents motion of the containing outer line. This depends on the containment enabled setting.

**Containment depends on the outer line contents method:**

1. Outer line contents method may NOT be **slug flow** -- must be **uniform** or **free-flooding**.
2. If **uniform**: The entire inner line is treated as fully contained at all times. External pressure and buoyancy are calculated using the outer line's internal contents pressure and density. Fluid dynamic forces use the velocity/acceleration of the containing part of the outer line.
3. If **free-flooding**: External pressure and density are as for a normal line. OrcaFlex calculates what proportion $\lambda$ of each inner node is contained. If fully contained, fluid forces use the outer line's motion. If not contained, sea current/waves are used. If part-contained (proportion $\lambda$), the external fluid velocity is $\lambda$ times outer line motion plus $1{-}\lambda$ times sea motion.

**Note on multiple containment:** A line can be an inner line in more than one relationship, but only if either (a) the outer line is the same in all, or (b) all outer lines are free-flooding and each inner node is inside at most one outer line at a time.

**Warnings:**
- Containment modelling does NOT apply to attachments to the inner line. Attached clumps, drag chains, stiffeners, or 6D buoys will experience external fluid conditions that ignore containment.
- Line results for relative velocity, Strouhal frequency, Reynolds number, seabed normal resistance, and seabed normal resistance/D do NOT take into account line containment. They report the conditions the node would have experienced if fully exposed. The actual applied conditions are scaled by each node's containment factor.
- If the outer line contents method is **uniform**, the inner line can protrude from the ends but will still not be exposed to the environment, even though physically outside the outer line length. This is a common source of error when modelling short outer lines (e.g., bend stiffeners, pull tubes, riser guides).

**VIV, Wake Interference, and Lift Considerations:**
- VIV modelling and lift forces are disabled on an inner line node whenever any amount of its modelled length is contained. Nodes entering/leaving containment experience a force discontinuity.
- Wake interference is NOT affected by containment and will continue even if the inner node is contained. Do not specify wake generation/reaction for any inner line section that will be contained.

### Penetrator Discretisation
Penetrator discretisation is used when penetrators and the spline have the same or very similar diameters (e.g., a centralised pipe with interference-fit centralisers). A single penetrator can only represent contact at a single point, creating a singularity that leads to noisy/unstable simulations. Discretising into multiple smaller penetrators around the original contact surface robustly defines the contact.

Only available for **inside** or **around** relationships.

When count is greater than one, OrcaFlex generates that many penetrators instead of one. Discretised penetrators have scaled contact diameter $d_\mathrm{d}$ and area $a_\mathrm{d}$ from the original $d_\mathrm{o}$ and $a_\mathrm{o}$ by scale $s$:

$$d_\mathrm{d} = s\, d_\mathrm{o}$$
$$a_\mathrm{d} = s\, a_\mathrm{o}$$

The contact length is not scaled. For the default '~', $l = a_\mathrm{d}/d_\mathrm{d} = a_\mathrm{o}/d_\mathrm{o}$.

#### Using Penetrator Discretisation
- For **inside** penetrators, typically choose scale less than one.
- For **around** penetrators, scale greater than one is appropriate.
- More discretised penetrators gives better representation of the true physical contact surface but at computational cost.
- If only a single point of contact is expected at a given location, discretisation is not required.
- Different count/scale values can produce quite different model behaviour because: (a) reaction force is proportional to penetrator contact area (scaled by discretisation scale), and (b) count determines how many penetrators will simultaneously contact the spline.

**Recommended approach:** Use count and scale ensuring a well-defined contact surface, then adjust the contact relationship's normal stiffness value to achieve the desired effective stiffness.

## Cross-References
- [[Linecontact,Data.md]] -- Line contact data reference
- [[Modellingnonlinearhomogeneouspipes.md]] -- Stress-strain relationships relevant to splined line load distribution
- [[Shapetheory.md]] -- Shape contact model (not yet ingested)
- Links to pages not yet ingested: Linetheory,Clashing.htm; Shapetheory.htm; Supports,Modelling.htm; Linedata,Contents.htm; Frictiontheory.htm; VIVanalysis.htm; Linedata,Fluidloads.htm; Linetypes,Contactdata.htm; Linetypes,Dragliftdata.htm; Linetypes,Structuredata.htm; Variabledata.htm
