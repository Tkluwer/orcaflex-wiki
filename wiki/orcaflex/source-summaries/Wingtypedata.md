---
title: "Wing type data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Wingtypedata.htm"
toc_path: "Modelling, data and results"
source_hash: "fa5beca844def40b82800b1bfde7ea9f542766cd.html"
topics: [wing-type, aerofoil, lift-coefficient, drag-coefficient, moment-coefficient, unsteady-aerodynamics, UA, dynamic-stall, 6d-buoys, turbines, shaded-drawing, 3d-models]
entities_referenced: [Wing Type, 6D Buoy, Turbine]
concepts_referenced: [wing type coefficients, lift coefficient, drag coefficient, moment coefficient, incidence angle, unsteady aerodynamics, dynamic stall, UA model, Strouhal number, cutout angle, low pass filter, wing drawing, 3D model import]
related_pages: ["6Dbuoys.md", "6Dbuoys,Wings.md", "6Dbuoys,Wingdata.md", "Turbines.md", "Turbinedata,Blades.md", "Turbinetheory,Aerodynamicload.md", "Turbinedata,BEMandUA.md", "Turbinedata,Drawing.md", "3Dviews.md", "Shadedgraphics.md", "Importing3Dmodels.md", "Generaldata.md"]
last_ingested: "2026-05-05"
---
# Wing type data

## Summary
This page covers the shared wing type data used by both 6D buoys (with attached wings) and wind turbines (with blade segments). It describes the table of steady lift, drag, and moment coefficients as a function of incidence angle, the unsteady aerodynamics (UA) model parameters for turbines, and the drawing options specific to wings on buoys. The page also covers the imported 3D model options for shaded drawing of wings, paralleling the shaded drawing options available for buoys and turbines.

## Key Content

Both 6D buoys and wind turbines can use wing type data. 6D buoys can have wings attached, each with its own wing type, while turbine blades are made up of a number of segments, each of which has its own wing type.

### Name

Used to refer to the wing type.

### Coefficients

The properties of each wing type are represented by a table of lift, drag and moment coefficients as a function of the incidence angle of the flow relative to the wing.

The **graph** button displays these coefficients graphically for visual checking.

**Incidence angle** ($\alpha$): The angle the relative flow vector makes with the wing surface. Linear interpolation is used between given values. The precise interpretation differs for wings attached to 6D buoys and those attached to turbines.

**Lift, drag and moment coefficients**: These steady coefficients of lift $(\C{l})$, drag $(\C{d})$, and moment $(\C{m})$ define the hydrodynamic and aerodynamic loads applied to the wing for each given incidence angle $\alpha$.

### Unsteady aerodynamics

Data to control and parametrise the UA model for turbines.

**UA enabled**: If checked, unsteady aerofoil aerodynamics will be calculated for any turbine blade segments that use this wing type, if the turbine has a UA model selected.

**alpha0**: The zero lift angle of attack in degrees.

**Cd0**: The drag force coefficient at alpha0.

**Cm0**: The pitching moment coefficient at alpha0.

**Cn1 and Cn2**: Lagged components of the normal force coefficient at leading edge separation. Cn1 and Cn2 are the values for positive and negative angles of attack respectively. Damiani and Hayman suggest they can be calculated from static values of the normal force coefficient at either the break in the pitching moment or the loss of chord force at the onset of stall. These values are aerofoil specific and must be provided.

**Cn_alpha**: Gradient of the normal force coefficient in the linear region, given per radian. To use this wing type with a UA model, a value greater than zero must be specified. If the gradient is zero (e.g. at a cylindrical root section), then unsteady aerodynamics are not appropriate and UA should not be enabled for this wing type.

**UA aerofoil constants**: Constants used to parametrise UA models. In most cases, the default values are appropriate. For information, see Damiani and Hayman.

**UA time constants**: Time constants used to parametrise UA models. The default values are consistent with those used by AeroDyn; however, these values should be user specified if possible. They can be sensitive to Reynolds number, Mach number and aerofoil shape.

**Strouhal number**: Strouhal's shedding frequency.

**Cutout**: UA cutout angle in degrees. If the magnitude of the angle of attack is within 5 degrees of the cutout angle, the steady and unsteady aerofoil models will be blended. If above the cutout angle, the steady values are used.

**Filter cutoff**: Cutoff reduced frequency for low pass filtering of the angle of attack and its first two derivatives in the UA model. The filter cutoff frequency, in Hertz, is calculated from:

\begin{equation}
    \frac{\textrm{filter cutoff} \times U }{\pi \times \textrm{chord}}
\end{equation}

where $U$ is the magnitude of the inflow velocity.

### Drawing

The drawing data apply only to wings attached to buoys. Turbines have their own drawing data.

**Wing type pen**: Controls which pen is used to draw wings of this type on buoys. **Use buoy pen** means the wing is drawn with the pen of its parent 6D buoy. **Use wing pen** allows defining a different pen for all wings of this type.

#### Shaded drawing

By default, for shaded 3D views, wings on 6D buoys are drawn as plates with the specified span and chord.

Alternatively the object can be represented by an imported 3D model by specifying the **shaded drawing file**. Supported formats:

1. Microsoft's DirectX .x file format
2. Wavefront .obj format
3. Wamit .gdf, .fdf or .csf panel mesh
4. Aqwa .dat panel mesh
5. Hydrostar .hst panel mesh
6. Sesam .fem panel mesh
7. Nemoh .dat panel mesh
8. Gmsh .msh panel mesh

Relative paths are taken as relative to the folder containing the OrcaFlex file.

**Draw size** (.x, .obj): Scales the drawing equally. Longest side is calculated from the minimum cuboid. Set to '~' to use absolute coordinates. If '~' is used and coordinates use different units, define them in `AdditionalInformation.txt`:
```
Units: m # possible values m, mm, ft, in, km, cm
```

**Culling mode** (.x, .obj): Only faces towards the viewer are drawn. User must determine correct winding convention by trial and error. If face directions are incorrect, sections will be missing -- disabling culling usually resolves this.

**Mirror in plane** (.x, .obj): Mirror the 3D model about the specified plane (using 3D drawing axes). OrcaFlex assumes left-handed convention for .x files and right-handed for .obj files. Mirroring switches between conventions.

**Panel mesh files** require: mesh length units, mesh symmetry (none, xz plane, yz plane, or xz and yz planes), body number (for multi-body formats), and import dry panels option.

**Shaded drawing origin**: Defines the origin of the shaded drawing with respect to the wing's local axis system.

**Shaded drawing orientation**: Allows reorienting the shaded drawing to match the wing's axis system.

## Cross-References

- [[6Dbuoys.md|6D buoys]] -- buoys that can have wings
- [[6Dbuoys,Wings.md|6D buoy wings]] -- wing attachment to 6D buoys
- [[6Dbuoys,Wingdata.md|Wing data]] -- individual wing data (span, chord)
- [[Turbines.md|Turbines]] -- turbines that use wing types for blade segments
- [[Turbinedata,Blades.md|Turbine blade data]] -- wing type assignment per blade section
- [[Turbinetheory,Aerodynamicload.md|Theory: aerodynamic load]] -- wing load equations and UA model
- [[Turbinedata,BEMandUA.md|BEM and UA data]] -- UA model selection
- [[Turbinedata,Drawing.md|Turbine drawing]] -- turbine-specific drawing data
- [[3Dviews.md|3D views]] -- graphics mode settings
- [[Shadedgraphics.md|Shaded graphics]] -- importing 3D models
- [[Importing3Dmodels.md|Importing 3D models]] -- Wavefront .obj details
- [[Generaldata.md|General data]] -- OrcaFlex units
