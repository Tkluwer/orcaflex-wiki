---
title: "Shape"
product: "OrcaFlex"
type: entity
category: "object"
topics: [shapes, modelling, elastic-solids, trapped-water, drawing, wire-frame, labels, geometric-shapes, contact, hydrodynamics, block, cylinder, curved-plate, plane]
source_pages:
  - "[[../source-summaries/Shapes.md]]"
  - "[[../source-summaries/Shapetheory.md]]"
  - "[[../source-summaries/Shapes,Data.md]]"
  - "[[../source-summaries/Shapes,Blocks.md]]"
  - "[[../source-summaries/Shapes,Cylinders.md]]"
  - "[[../source-summaries/Shapes,Curvedplates.md]]"
  - "[[../source-summaries/Shapes,Planes.md]]"
  - "[[../source-summaries/Shapes,Drawing.md]]"
  - "[[../source-summaries/Shapes,Wireframe.md]]"
  - "[[../source-summaries/Shapes,Labels.md]]"
  - "[[../source-summaries/Shapes,Results.md]]"
related_entities:
  - "[[Line.md]]"
  - "[[Vessel.md]]"
  - "[[6DBuoy.md]]"
  - "[[Constraint.md]]"
related_concepts:
  - "[[../concepts/friction-theory.md]]"
  - "[[../concepts/contact-forces.md]]"
---
# Shape

## Overview

Shapes are simple three-dimensional geometric objects in OrcaFlex that serve as contact surfaces, hydrodynamic barriers, visual references, or text annotations in the 3D view. Each shape has two fundamental properties: a **type** (elastic solid, trapped water, drawing, wire frame, or label) and a **shape** geometry (block, cylinder, curved plate, or plane). Labels and wire frames have their own distinct data forms and do not rely on the geometric shape selection.

Shapes can be fixed in place, anchored, or connected to other objects such as vessels or buoys. When used as elastic solids, they provide a simplified contact model with configurable stiffness and friction. When used as trapped water shapes, they suppress wave and current effects within their volume. Drawing, wire frame, and label shapes carry no physical effect and are purely for visualization.

## Purpose and Typical Use

Shapes are used for four broad purposes in OrcaFlex models:

1. **Physical barriers (elastic solids):** Model seabeds, structural surfaces, vessel hulls, or any rigid obstacle that lines, 3D buoys, or 6D buoys can contact and slide against. The contact model applies reaction forces normal to the surface plus friction, with optional damping during explicit integration.

2. **Hydrodynamic shielding (trapped water):** Model moonpools, spar interiors, breakwaters, or any volume where fluid motion is suppressed. Fluid inside a trapped water shape is assumed to move and rotate with the shape. A fixed trapped water shape represents a breakwater (no fluid motion inside). A shape connected to a moving vessel represents a moonpool (trapped water moving with the vessel).

3. **Structural interference and visual aids (drawing and wire frame):** Draw custom 3D geometry for visual reference without physical effect. Wire frame shapes support both internal vertex/edge/panel definitions and external panel mesh files. Drawing shapes support imported 3D models in multiple formats (.x, .obj, Wamit .gdf/.fdf/.csf, Aqwa .dat, Hydrostar .hst, Sesam .fem, Nemoh .dat, Gmsh .msh).

4. **Text annotation (labels):** Place arbitrary multi-line text labels on the 3D view for annotation, with configurable alignment and colour. Despite being called "label shapes," they have no geometric shape.

## Key Properties

### Data Common to All Shapes

All shapes share a core set of common properties on their data form.

| Name | Description |
|------|-------------|
| **Name** | Identifier used to reference the shape throughout the model. |
| **Type** | One of **elastic solid**, **trapped water**, **drawing**, **wire frame**, or **label**. Controls whether the shape has physical effect. |
| **Shape** | Geometric form: **block**, **cylinder**, **curved plate**, or **plane**. Not applicable to wire frame or label shapes. |
| **Connection** | How the shape is positioned: **fixed** (stationary in global coordinates), **anchored** (positioned relative to a fixed anchor), or **connected** to another object such as a vessel or buoy. When connected, the shape moves with the parent object. |
| **Position data** | The origin position, specified in $(x, y, z)$ connection coordinates. The data field name varies: **origin** for blocks, wire frames, and labels; **end position** for cylinders and curved plates; **point on plane** for planes. |
| **Orientation data** | Defines orientation relative to connection axes. Format varies by shape type (see per-type sections below). |

### Data for Elastic Solids

Only applicable when the shape type is **elastic solid**. These control how the shape resists penetration and generates friction. The calculations are simplistic -- they model the overall limitation a physical barrier presents, not detailed interaction.

| Property | Description |
|----------|-------------|
| **Normal stiffness** | Reaction force per unit contact area per unit depth of penetration. Can be **linear** (a single stiffness value $k$) or **nonlinear** (a variable data table of reaction force per unit area against penetration depth). |
| **Shear stiffness** | Used by the friction calculation. A value of `0` disables friction entirely. A value of `~` tells OrcaFlex to use the normal stiffness value; for nonlinear normal stiffness, the stiffness at zero penetration is used. |
| **Damping** | Percentage of critical damping for the elastic solid. Only applied when using the **explicit integration** scheme in dynamic analysis. For linear stiffness, the nominal stiffness $k_\textrm{nom}=k$; for nonlinear stiffness, $k_\textrm{nom}$ is the stiffness at zero penetration. |

The damping force (explicit integration only) applied when the object penetrates the solid is:

$$\vec{f}_\mathrm{Dn} =
    \begin{cases}
        2 \lambda (m\ k_\textrm{nom} a)^{1/2}\ v_\mathrm{n} \vec{n} & \text{for $v_\mathrm{n}\gt0$} \\
        0 & \text{for $v_\mathrm{n}\leq0$}
    \end{cases}$$

where $\lambda$ is percentage of critical damping / 100, $m$ is the mass of the penetrating object, $a$ is the contact area, and $v_\mathrm{n}$ is the component of object velocity into the solid.

### Block Shape

A rectangular cuboid. One corner is at the shape origin $(0,0,0)$ and the diagonally-opposite corner is given by the **size** vector $(x, y, z)$ components. Orientation is specified by three successive rotation angles (rotation 1, 2, 3) defining the shape axes $\Sxyz$ relative to connection axes $\Cxyz$: align with $\Cxyz$, apply rotation 1 about $\vec{S}_x$, then rotation 2 about the new $\vec{S}_y$, then rotation 3 about the final $\vec{S}_z$.

| Property | Description |
|----------|-------------|
| **Size** | Extent along local $x$, $y$, and $z$ axes. |
| **Rotation 1, 2, 3** | Successive Euler rotations defining orientation relative to connection axes. |

### Cylinder Shape

A thick-walled hollow pipe defined by inner and outer diameters, length, and axis direction. The two end faces are flat circles.

| Property | Description |
|----------|-------------|
| **Inner diameter** | Inner diameter of the hollow pipe. |
| **Outer diameter** | Outer diameter of the hollow pipe. |
| **Length** | Length along the cylinder axis. |
| **Azimuth** | Azimuth angle of the cylinder axis relative to connection axes. |
| **Declination** | Declination angle of the cylinder axis relative to connection axes. |

For elastic solid cylinders, contact reaction force direction depends on which surface is contacted: radially inwards (inner curved surface), radially outwards (outer curved surface), or axially outwards (end faces).

Drawing: Cylinders are drawn with circles for end faces and rectangular facets around the curved surface. The number of facets is controlled by the **number of lines** drawing parameter -- 2 gives a very simple wire frame profile, while a large number gives a pseudo-opaque cylinder.

### Curved Plate Shape

A solid of revolution particularly suited to modelling bellmouths, but not restricted to that application. Similar to a cylinder, but the radius can vary smoothly along the axis (using cubic Bessel interpolation) and the angle of revolution may be less than 360 degrees.

| Property | Description |
|----------|-------------|
| **Shape is hollow** | If ticked, the shape is hollow with inner and outer surfaces and a wall thickness. |
| **Azimuth** | Azimuth angle of the principal axis relative to connection axes. |
| **Declination** | Declination angle of the principal axis relative to connection axes. |
| **Gamma** | Rotation of the shape about its own axis. Only relevant when the included angle of revolution is less than 360 degrees. |
| **Included angle of revolution** | A value of 360 degrees gives a complete revolution. Smaller values model partial or cut-away curved plates (e.g., 90 degrees). |
| **Thickness** | Wall thickness, measured normal to the principal axis. Only relevant when **shape is hollow** is ticked. |
| **Profile** | Table of **diameter** (or **radius**) against distance along the principal axis or centreline. Editing one updates the other. For hollow shapes the profile defines the inner surface radius; for non-hollow shapes it defines the outer surface radius. Cubic Bessel interpolation produces a smooth profile between defined points. |

### Plane Shape

An infinite plane surface. Only a portion local to the view centre is drawn, but the plane extends infinitely for contact calculations.

| Property | Description |
|----------|-------------|
| **Slope angle** | Angle of elevation of the line of maximum slope relative to the $xy$-plane of the connection axes. 0 degrees = horizontal; 90 degrees = vertical. |
| **Slope direction** | Direction of the line of maximum upwards slope, relative to the $xy$-plane of the connection axes. |

The *inside* of the plane is on the negative $z$ side (if slope angle is between -90 and +90 degrees) and on the positive $z$ side otherwise.

### Wire Frame Shape

A purely visual shape with no physical effect. Defined by a set of vertices and either edges or panels. Can reference wire frame data stored internally in the model, or an external panel mesh file.

| Property | Description |
|----------|-------------|
| **Rotation 1, 2, 3** | Successive Euler rotations defining orientation relative to connection axes (same convention as block shapes). |
| **Wire frame type** | Specified by **edges** (pairs of vertex indices), by **panels** (four vertex indices per panel; duplicate an index for triangles), or by **panels, external file** (references an external panel mesh file). |
| **Wire frame origin** | Origin defined relative to shape axes $\Sxyz$. Vertices are defined relative to this origin. |
| **Wire frame symmetry** | **none**, **xz plane**, **yz plane**, or **xz and yz planes**. Reflects vertices, edges, and panels in the specified symmetry planes to generate additional geometry. |
| **Edge diameter** | For shaded view with edge-defined wire frames: `~` builds a convex shape from that edge; a numerical value draws the edge as a cylinder with that diameter. Can mix both for combined filled-in and framework shapes. |

Internal vs external data tradeoff: internal wire frame data stands alone (easier to share model files) but has vertex/panel limits for file format compatibility. External files avoid limits and reduce file size when the same wire frame is used across many models, but must be copied alongside the model.

### Label Shape

A purely visual shape with no geometric form, used for text annotation on the 3D view. Supports multiple text labels per shape.

| Property | Description |
|----------|-------------|
| **Rotation 1, 2, 3** | Successive Euler rotations defining orientation relative to connection axes (same convention as block shapes). |
| **Labels (per label)** | A table of text labels, each with: **position** (relative to shape local axes), **text** (with `\n` for line breaks, `\\` for literal backslash), **colour**, and **alignment** (horizontal: left/right/centred; vertical: top/bottom/centred). |

### Drawing Properties (Wire Frame and Shaded Views)

All geometric shapes have drawing configuration for both wire frame and shaded 3D views.

**Wire frame drawing:**

| Property | Description |
|----------|-------------|
| **Outside pen / Inside pen** | Pen used for drawing surfaces viewed from outside or inside the shape. |
| **Number of lines** | How many lines are used in the wire frame. Higher values give more realism but slower drawing. Minimum of 2. Affects visual only -- calculations always use precise geometry. |
| **Grid density** (planes only) | Lines per scale bar length. Higher density = finer grid. |

**Shaded drawing:**

| Property | Description |
|----------|-------------|
| **Shaded drawing file** | Optional imported 3D model replacing the default geometry. Supported formats: DirectX .x, Wavefront .obj, Wamit .gdf/.fdf/.csf, Aqwa .dat, Hydrostar .hst, Sesam .fem, Nemoh .dat, Gmsh .msh. |
| **Draw size** | (.x, .obj) Scale factor: the longest side of the fitted cuboid is drawn to this size. `~` uses absolute coordinates from the file. |
| **Culling mode** | (.x, .obj) Culls backward-facing faces. Requires correct outward-facing conventions in the file (clockwise vs anticlockwise). |
| **Mirror in plane** | (.x, .obj) Mirrors the 3D model about a specified drawing-axis plane. Used to correct coordinate convention mismatches (.x assumes left-handed, .obj assumes right-handed). |
| **Shaded drawing origin/orientation** | Defines the origin and orientation of the imported model relative to the shape's local axes. |
| **Mesh length units / Mesh symmetry / Body number / Import dry panels** | Panel mesh file options. |
| **Translucency** (planes only) | 0% = opaque, 100% = transparent. Ignored if an imported 3D model is used. |

## Relationships

### Line

Lines interact with elastic solid shapes when their **nodes** penetrate the shape surface. The reaction force is calculated from the penetration of the outer surface of the line (based on the line type outer contact diameter) and applied at that point. This means an elastic solid smaller than the **line segment length** can fall between adjacent nodes without making contact -- the line appears to pass through unhindered. Line segment length should be small compared to elastic solid dimensions.

Lines can also be **connected** to shapes, causing the shape to move with the line. If a trapped water shape is attached to a line, the single line node at the attachment point is not shielded, but all other nodes in that line are shielded when inside the shape.

### Vessel / 6D Buoy

Vessels and 6D buoys can be connected to shapes, so the shape moves with the vessel/buoy. This is how moonpools are typically modelled (trapped water shape connected to vessel).

6D buoys interact with elastic solids when any of their **vertices** penetrates the shape. Each penetrating vertex experiences its own reaction and friction forces based on its penetration and displacement from its friction target position, applied at that vertex. This models each vertex like a landing pad.

3D buoys interact when the **buoy origin** penetrates the solid; forces are calculated from the penetration of the origin and applied there.

Objects are **not** affected by trapped water shapes connected to themselves -- this prevents a feedback loop (the buoy motion determines the shape position, but the shape affects the buoy motion).

### Constraint

Shapes can be connected to other objects (including constraints) through the **connection** property. Shape-referenced connections allow a constraint to attach to or reference a shape's position and orientation.

## Common Workflows

### Modelling a Seabed

1. Create a shape with type **elastic solid** and shape **plane**.
2. Set the connection to **fixed**.
3. Define the slope angle and direction to match the seabed bathymetry.
4. Set normal stiffness: a stiff value like $10^5 \text{ to } 10^7 \text{ N/m}^3$ (depending on units) to limit penetration without introducing excessively short natural periods.
5. Set shear stiffness to `~` (use normal stiffness for friction) or to a specific value.
6. Lines will now contact and slide along this surface.

### Modelling a Moonpool

1. Create a shape with type **trapped water** and shape **cylinder**.
2. Set the connection to attach to the vessel containing the moonpool.
3. Size the cylinder to match the moonpool dimensions.
4. The trapped water will move and rotate with the vessel, suppressing wave and current effects inside.

### Adding Visual Annotations

1. Create a shape with type **label**.
2. Define one or more text labels with position relative to the shape origin.
3. Use `\n` for multi-line text. Set colour and alignment as needed.
4. Position the label shape in the model.

### Importing a 3D Model for Visualization

1. Set the shape type to **drawing** and choose an appropriate geometric shape.
2. On the drawing page, specify the **shaded drawing file** (.x, .obj, or panel mesh format).
3. Adjust **draw size** to scale the model. If the model uses different length units, create an `AdditionalInformation.txt` YAML file: `Units: m`.
4. If the model appears mirrored, toggle **mirror in plane** under the drawing axes.
5. If faces are missing, try disabling **culling** or swapping the culling convention.

## Gotchas and Notes

### Contact Stiffness and Damping

- **Stiffness tradeoff:** Too low and objects penetrate excessively. Too high and the model develops very short natural periods requiring impractically small time steps. The precise value is usually not critical; overall behaviour being reasonable matters more.
- **Damping only in explicit integration:** The damping parameter has no effect in implicit integration schemes. It is silently ignored.
- **Shear stiffness of zero disables friction entirely.** Use this deliberately or set it to `~` to inherit the normal stiffness value.

### Geometry and Interaction Limitations

- **Elastic solids are simplistic:** They are designed for modelling overall barriers, not detailed inter-object contact. Contact area and penetration depth calculations are approximate and do not account for the detailed geometric shape of the penetrating object.
- **Lines interact only through nodes:** If an elastic solid is smaller than the line segment length, it can fall between adjacent nodes and the line will appear to pass through without contact. Always use segment lengths small relative to elastic solid dimensions.
- **Curved plate hollow thickness:** You may need an artificially large thickness value to prevent objects from passing through the wall during the **statics** calculation.
- **Planes are infinite:** Contact calculations extend infinitely, even though only a local portion is drawn. Ensure plane placement doesn't create unintended interactions elsewhere in the model.

### Trapped Water

- **No self-effect:** Objects are not affected by trapped water shapes connected to themselves. A buoy inside a moonpool shape attached to that same buoy would not be shielded -- this avoids a feedback loop.
- **Surface-piercing shapes:** If a trapped water shape intersects the water surface, the wave surface appears inside the shape unaltered. This is a simplifying assumption; real moonpools attenuate and phase-shift the surface elevation.
- **Line attachment exception:** When a trapped water shape is attached to a line, the single attachment node is not shielded, but all other line nodes are.

### Wire Frame Shapes

- **Convex shape from edges can be poor:** In shaded view, edges with `~` diameter generate a convex hull, which may poorly represent the intended shape. Prefer defining panels explicitly for better shaded rendering.
- **External file limits:** Internally stored wire frame data has vertex/panel limits for file format compatibility. Use external file mode (`panels, external file`) for large meshes.
- **Mixed edge diameters:** You can combine `~` (convex fill) and numerical values (cylinders) for edges in the same wire frame, producing combined solid-and-framework shapes.

### Drawing and Imported Models

- **Culling convention mismatch:** If imported .x or .obj faces are missing in the shaded view, the culling mode likely doesn't match the file's outward-facing convention. Try the other culling option, or disable culling entirely.
- **Coordinate convention (.x vs .obj):** .x files use a left-handed coordinate convention; .obj files use right-handed. If text or asymmetric features appear mirrored, toggle the **mirror in plane** setting.
- **Number of lines is visual only:** Changing this does not affect contact calculations, which always use the precise geometric definition of the shape.
- **Translucency ignored for imported models:** The plane translucency setting only applies when using the default plane geometry, not when an imported 3D model is specified.

### Label Shapes

- **Misnomer:** Label shapes have no geometric shape despite the name. Their geometric shape selection is suppressed. This decision was made because the shape object is the one most commonly used purely for visualization.

### Results

- **Contact force results** are available only for elastic solids. They report the total force applied by the solid to all other objects, in both global $(G\urm{X}, G\urm{Y}, G\urm{Z})$ and local $(L\urm{x}, L\urm{y}, L\urm{z})$ components.
- **Rotation results:** Rotation 2 is clamped to the range -90 to +90 degrees. Range jump suppression is applied to rotation 1 and rotation 3, so values outside -360 to +360 degrees may be reported.

## See Also

- [[Line.md]] -- Lines interact with elastic solid shapes through node penetration; segment length is critical
- [[Vessel.md]] -- Vessels connect to shapes for moonpools and contact surfaces
- [[6DBuoy.md]] -- 6D buoys interact with elastic solids via vertex penetration and connect to shapes
- [[Constraint.md]] -- Constraints can reference shapes through shape-referenced connections
- [[../concepts/friction-theory.md]] -- Friction model used between objects and elastic solids
- [[../concepts/contact-forces.md]] -- Contact force calculations for elastic solid interactions
