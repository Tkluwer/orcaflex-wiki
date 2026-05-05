---
title: "VesselType"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["vessel", "vessel type", "hydrodynamics", "RAO", "QTF", "diffraction", "added mass", "damping", "hydrostatic stiffness", "Froude scaling", "drag", "sea state disturbance", "multibody"]
source_pages:
  - "Vesseltypes.md"
  - "Vesseltypes,Structure.md"
  - "Vesseltypes,Conventions.md"
  - "Vesseltypes,RAOs.md"
  - "Vesseltypes,CheckingRAOs.md"
  - "Vesseltypes,HowtocheckRAOs.md"
  - "Vesseltypes,RAOdatachecklist.md"
  - "Vesseltypes,WavedriftandsumfrequencyQTFs.md"
  - "Vesseltypes,SeastatedisturbanceRAOs.md"
  - "Vesseltypes,Stiffness,addedmassanddamping.md"
  - "Vesseltypes,Otherdamping.md"
  - "Vesseltypes,Currentandwindloads.md"
  - "Vesseltypes,Drawing.md"
  - "Vesseltypes,Shadeddrawing.md"
  - "Vesseltypes,Multibodydata.md"
related_entities:
  - "[[Vessel.md]]"
  - "[[Line.md]]"
  - "[[3DBuoy.md]]"
  - "[[6DBuoy.md]]"
related_concepts:
  - "[[../concepts/froude-scaling.md]]"
  - "[[../source-summaries/Vesseltheory,RAOsandphases.md]]"
  - "[[../source-summaries/Vesseltheory,Stiffness,addedmassanddamping.md]]"
  - "[[../source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md]]"
---
# VesselType

## Overview

A VesselType defines the hydrodynamic database for a Vessel object in OrcaFlex: Response Amplitude Operators (RAOs), Quadratic Transfer Functions (QTFs) for drift and sum-frequency loads, added mass and damping matrices, hydrostatic stiffness, current and wind drag coefficients, sea state disturbance RAOs, and other damping. Each Vessel references exactly one VesselType (and one of its named draughts), while a single VesselType can be shared by any number of Vessels -- for example, two identical tugs that differ only in position and prescribed motion can both use a single "Tug" type. This avoids duplicating large datasets and ensures consistency across the model.

VesselType data are typically imported from diffraction/radiation analysis programs: OrcaWave (Orcina's own), WAMIT, AQWA, HydroStar, MOSES, WADAM, and others. The data arrive as frequency-domain output tables -- RAO amplitudes and phases, added mass and damping matrices, QTF matrices -- and OrcaFlex applies them in the time domain, interpolating as needed along wave period, wave direction, and (for sea state disturbance) spatial position.

A VesselType can define multiple named **draughts** (loading conditions), each with its own mass, RAOs, QTFs, stiffness, added mass, damping, and drag coefficients. A Vessel selects which draught to use; this choice is fixed throughout a simulation. Some data (conventions, vessel type length, drawing) apply to all draughts.

## Purpose and Typical Use

A VesselType serves as the hydrodynamic "fingerprint" of a vessel hull form. When you create a Vessel, you do not enter RAOs or added mass directly on the Vessel -- you assign a VesselType (and a draught within it) that carries all of this physics. Typical scenarios:

- **Single vessel with diffraction data:** Import RAOs, QTFs, stiffness, and added mass/damping from WAMIT or OrcaWave into a VesselType; assign it to the Vessel. This covers first-order wave loads, second-order drift, and radiation effects.
- **Library of vessel types:** A data file can define multiple VesselTypes with no Vessels at all, serving as a reusable library imported into other models. This is useful when the same hull forms appear across many projects.
- **Shared type for multiple vessels:** Two identical tugs, two barges, or a flotilla of identical FPSO shuttle tankers all point to the same VesselType. Only vessel-specific data (initial position, heading, prescribed motion) differ.
- **Multibody hydrodynamic interaction:** When vessels are close enough that their fluid interaction matters, vessel types are grouped into a **multibody group** with block $6N{\times}6N$ added mass and damping matrices and shared stiffness/QTF data.
- **Default data for preliminary studies:** OrcaFlex ships with a default VesselType representing a 103m tanker. This can be Froude-scaled to a different length for rough preliminary analysis, but only if the vessel is tanker-like and no better data are available.

## Key Properties

The VesselType data form contains nine pages, plus a multibody data facility. All substantive properties are catalogued below.

### Structure

| Property | Draught-specific | Description |
|----------|:---:|-------------|
| Vessel type length | No | Length between perpendiculars. Used for Froude scaling when the Vessel's length differs. Must be a numeric value (the legacy `~` default is no longer permitted and will error). |
| Mass | Yes | Structural and contents mass (excluding added mass). |
| Moment of inertia tensor | Yes | With respect to axes through the centre of mass, in vessel $x,y,z$ directions. Excludes added mass. |
| Centre of mass | Yes | Coordinates relative to vessel axes. |

Structural data only affect vessel motion when primary motion is set to **calculated (3 DOF)**, **calculated (6 DOF)**, or **externally calculated**.

### Conventions

All conventions apply to **all** draughts and to both RAO and QTF data (except sea state RAOs). The conventions page defines how raw diffraction data should be interpreted.

| Property | Description |
|----------|-------------|
| Translational displacement RAOs | Always non-dimensional (m/m or ft/ft). |
| Translational load RAOs | Always force per unit wave amplitude (e.g. kN/m). |
| Rotational displacement RAO convention | One of: **per unit wave amplitude** (dimensional, e.g. deg/m), **per unit maximum wave slope** (non-dimensional, $\pi h/l$), or **per unit wave steepness** (non-dimensional, $h/l$). The latter two differ by a factor of $\pi$. |
| Rotational load RAO convention | Always moment per unit length (e.g. kN.m/m) -- the amplitude/steepness/slope options do not apply to load RAOs. |
| Angle units for rotational RAOs | **Degrees** or **radians**. For non-dimensional conventions the numerical value is the same regardless. |
| Waves referred to by | **Period** (s), **angular frequency** (rad/s), or **frequency** (Hz). |
| RAO and QTF phases | **Leads** or **lags**; in **degrees** or **radians**; referenced to the time when the wave **crest**, **trough**, **zero up-crossing**, or **zero down-crossing** passes the phase origin. |
| Directions | Which direction is positive for surge, sway, heave, roll, pitch, yaw. The most common convention is a right-handed system with Z upward and clockwise rotations positive. |
| Symmetry | **None**, **xz plane**, **yz plane**, **xz and yz planes**, or **circular**. OrcaFlex derives RAO/QTF tables for reflected directions. All RAO origins, QTF origins, and phase origins must lie on all symmetry planes (or on the vertical symmetry axis for circular). Does NOT apply to sea state RAOs. |
| QTF data source conventions | Reference frame (**earth** or **body**) and rotation order used by the diffraction program. These are used only for common second order load subtraction (QTF modification). |

### Displacement and Load RAOs

Two independent types: **Displacement RAOs** define first-order vessel motion response; **Wave Load RAOs** define first-order wave forces and moments.

| Property | Description |
|----------|-------------|
| RAO origin | Point on vessel whose motion the RAOs define, relative to OrcaFlex vessel axes. Often (but need not be) the centre of mass. Draught-specific. |
| RAO phase origin | Point to which phase values are relative. Can be set to `~` meaning "same as RAO origin." Draught-specific. |
| Wave directions | Each RAO table is labelled with a wave direction (vessel-relative, positive from vessel $x$ toward vessel $y$). A circular-symmetric vessel needs data for one direction only. |
| Period/frequency table | For each direction, RAO amplitude and phase values over a range of periods (or frequencies). Need not be sorted -- OrcaFlex sorts automatically. |
| Interpolation (direction) | Linear complex-valued interpolation between supplied direction tables. Directions should be spaced 30 degrees or less. |
| Interpolation (period) | Complex-valued linear interpolation on period. Zero period assumed to give zero amplitude. Longest period value used for all longer periods; infinite period can be derived for free-floating vessels. |
| Check RAOs button | Displays complex-value, amplitude, or phase graphs for visual verification. |

**Complex-valued interpolation** uses $C(a,\phi) = a\,e^{-i\phi}$. This is superior to interpolating amplitude and phase independently.

**Displacement RAOs** are only applied when the vessel superimposed motion is set to **RAOs + harmonics** (or when QTF modification requires them). **Wave Load RAOs** only apply when first-order wave loads are included and primary motion is a calculated option.

### Wave Drift and Sum Frequency QTFs

Quadratic Transfer Functions define second-order wave loads from pairs of wave components.

| Property | Description |
|----------|-------------|
| QTF origin | Point on vessel where QTF loads are applied. Draught-specific. |
| QTF phase origin | Point to which full QTF phases are relative. Can be `~` (same as QTF origin). Does not apply to Newman approximation. |
| QTF specification method (wave drift) | **Newman's approximation** (diagonal-only mean drift QTFs, no phase, off-diagonal via geometric mean) or **full QTFs** (complete direction/period matrix). Sum frequency always requires full QTFs. |
| Newman diagonal QTF data | Signed real values for each direction and period. Positive = in-phase; negative = out-of-phase. Phase conventions do not apply. |
| Full QTF data | Amplitudes and phases for direction pairs $\beta_1, \beta_2$ and period pairs $\tau_1, \tau_2$, for all 6 DOF. A complete table has $n_\beta^2 n_\tau^2$ rows -- cannot be typed manually; must be imported. |
| Unidirectional vs bidirectional | Unidirectional: $\beta_1 = \beta_2$ only (uses mean direction for differing components). Bidirectional: all $\beta_1, \beta_2$ combinations (required if sea state has spread directions). |
| Upper/lower triangle | For full QTFs, data may be given for $\tau_2 \geq \tau_1$ (upper), $\tau_2 \leq \tau_1$ (lower), or both. OrcaFlex uses QTF symmetry/conjugate symmetry to fill in the missing triangle. If both triangles are given, they are averaged. |
| Cutoff period (wave drift) | Suppresses contributions with periods less than this value (keeps low-frequency drift contributions). |
| Cutoff period (sum frequency) | Suppresses contributions with periods greater than this value (keeps high-frequency ringing contributions). |
| Cutoff taper | Gradual scaling down over 10% beyond the cutoff period to avoid discontinuities. |

The Newman approximation uses the geometric-mean variant by Standing, Brendling and Wilson:

\begin{equation}
    Q_\mathrm{d}(\beta_1,\beta_2,\tau_1,\tau_2) = \begin{cases}
        \sgn(Q_{\!\textrm{diag}}(\beta_1,\tau_1))\ \lvert Q_{\!\textrm{diag}}(\beta_1,\tau_1)\ Q_{\!\textrm{diag}}(\beta_2,\tau_2)\rvert^{1/2}
            &\text{ if signs equal} \\
        0 &\text{ if signs differ}
    \end{cases}
\end{equation}

Newman's approximation reduces computation from $O(n^2)$ to $O(n)$ in the number of wave components, but can be poor in shallow water or with spread wave directions.

### Sea State Disturbance RAOs

These model how a large vessel disturbs the surrounding wave field (wave shielding, radiation, diffraction), affecting nearby 3D buoys, 6D buoys, lines, and line attachments.

| Property | Description |
|----------|-------------|
| Velocity potential disturbance RAO table | Columns: direction $\theta$, period $T$, position $(x, y, Z)$, RAO amplitude and phase, optional spatial gradients. |
| RAO gradients | **Specified** (from diffraction program, better accuracy) or **calculated** (finite-difference from amplitude data). |
| Interpolation method | **5D** (position, direction, period -- updates disturbance as objects move; requires a complete grid of $n_\theta \cdot n_T \cdot n_x \cdot n_y \cdot n_Z$ rows) or **2D** (direction and period only, using the closest position at simulation start; faster but static). |
| Missing data placeholder `?` | For 5D interpolation only: rows inside the vessel hull can have all dependent variables set to `?`. OrcaFlex computes a representative value. Not permitted for 2D. |
| Out-of-range treatment | No extrapolation -- edge values are used for periods/directions/positions outside the grid. |
| Conventions | Only the waves-referred-to and phase conventions apply. Other VesselType conventions do NOT apply to sea state RAOs. |

Sea state disturbance is **not valid** with nonlinear wave theories.

### Stiffness, Added Mass and Damping

| Property | Description |
|----------|-------------|
| Reference origin | Origin to which stiffness, added mass, and damping matrices refer. Draught-specific. |
| Reference origin datum position | Z height above mean water level, heel, and trim of the reference origin in the datum configuration. |
| Stiffness method | **Displacement** (most vessels; uses Archimedes' principle, requires closed wet hull) or **sectional** (open-ended hulls, more general). |
| Displaced volume | Volume of water displaced. Can be `~` if the datum position is a free-floating equilibrium. |
| Centre of buoyancy | Relative to vessel axes at datum position. Can be `(~,~,~)` for free-floating equilibrium (assumed vertically aligned with centre of mass). Explicit values enable nonlinear moment-arm tracking. |
| Hydrostatic stiffness matrix | Displacement method: Heave, roll, pitch rows only (surge/sway/yaw rows are zero). Sectional method: all 6 rows. Given in conventions directions. |
| Datum buoyancy load | (Sectional method only) Force and moment due to water pressure at the reference origin in the datum position. |
| Added mass and damping method | **Constant** (single matrix pair) or **frequency dependent** (multiple matrix pairs at specified periods/frequencies). Must be symmetric. Multibody groups must use frequency-dependent. |
| Frequency-dependent parameters | Time step, cutoff time, cutoff tolerance. The convolution integral via impulse response functions (IRF) is truncated at the cutoff time. |
| Impulse response graphs | Show idealised vs realised IRF and added mass / damping curves. Used to verify data consistency and assess cutoff effects. |

The hydrostatic stiffness only affects static analysis if **include in static analysis** is set to **6 DOF**, and only affects dynamics if primary motion is a calculated option.

For the displacement method with explicit centre of buoyancy, OrcaFlex removes the linearised moment-arm contribution from the user's stiffness matrix and applies weight and buoyancy forces at the instantaneous centre of mass and centre of buoyancy respectively, capturing nonlinear moment-arm effects exactly. Waterplane area effects remain linearised.

### Other Damping

Models damping sources not covered by current/wind drag, wave radiation damping, or wave drift damping (e.g. viscous roll damping).

| Property | Description |
|----------|-------------|
| Reference origin | Point where damping coefficients refer -- velocity is evaluated here and load applied here. Should be near the overall centre of damping. |
| Calculated from primary | **Wave frequency motion**, **low frequency motion**, or **total motion**. |
| Frame of reference | **Primary low frequency heading**, **diffraction**, or **matching calculation mode** (auto-selects based on vessel calculation mode). |
| Linear damping coefficients | Diagonal terms for all 6 DOF. No coupling effects at the reference origin. |
| Quadratic damping coefficients | Diagonal terms for all 6 DOF. For **circular** symmetry: cross-flow drag model with a vertical axis. For other symmetries: independent-direction drag model. |

### Current and Wind Loads

Modelled using the OCIMF method for translational drag and yaw rate drag factors for yaw. These loads are important for modelling vessel slow drift.

| Property | Description |
|----------|-------------|
| Load origin | Point on vessel where loads are evaluated and applied. Draught-specific. |
| Load symmetry | **None**, **xz plane**, **yz plane**, or **circular**. Independently configurable for current and wind (separate from RAO symmetry). |
| Areas | Surge, sway, heave areas. Draught-specific. |
| Area moments | Roll, pitch, yaw area moments. Draught-specific. |
| Load coefficients | For all 6 DOF, as functions of relative fluid direction. Interpolated linearly; viewable via the **view coefficients** button. |
| Yaw rate drag factors | (Current load only) Yaw drag moment and surge/sway drag forces due to low-frequency vessel yaw. For a slender ship with origin at centre, surge/sway factors are usually zero. |

The velocity used is the **low frequency** fluid velocity relative to the vessel. Current velocity at the load origin uses the water surface value if the origin is above water. Wind velocity follows the OCIMF convention: measured at 10m above mean water level.

Current and wind loads are not suitable for submerged vessels.

### Drawing

| Property | Description |
|----------|-------------|
| Wire frame origin | Relative to vessel axes. Defines the coordinate system for vertices. |
| Wire frame symmetry | **None**, **xz plane**, **yz plane**, or **xz and yz planes**. Generates additional vertices/edges/panels by reflection. |
| Wire frame type | **Edges** (pairs of vertex indices), **panels** (quadrilaterals by 4 indices; duplicate one for triangle), or **panels, external file** (panel mesh file read at load time). |
| Pen data | Colour, thickness, style for wire frame views. Edge diameter (ignored in wire frame mode). |
| Shaded drawing file | Optional imported 3D model (.x, .obj, Wamit .gdf, Aqwa .dat, Hydrostar .hst, etc.) for shaded views. Supports draw size, culling mode, mirror-in-plane, panel mesh settings. |
| Vessel length scaling | If vessel length differs from vessel type length, the drawing is scaled accordingly (in addition to draw size scaling). |

Drawing data are purely cosmetic -- they do not affect the mathematical model in any way.

### Multibody Groups

When multiple vessels are hydrodynamically interacting, their vessel types (and draughts) can be assigned to a **multibody group**. This affects displacement RAOs, load RAOs, QTFs, sea state disturbance RAOs, and the stiffness/added mass/damping data.

Additional properties for multibody groups:

| Property | Description |
|----------|-------------|
| Group name | User-defined. Multiple groups can exist in one model. |
| Interacting bodies | List of vessel type/draught pairs in the group. Each must have exactly one Vessel in the model. Vessel type/draught combinations must all be distinct. |
| Added mass and damping | $6N{\times}6N$ block matrices ($N$ = number of bodies). Each $6{\times}6$ block $M_{rc}$ specifies the effect of motion of body $c$ on the load on body $r$. Frequency-dependent only (constant method not available). |
| Stiffness | Per-body stiffness data (same as single vessel). Interaction does not affect hydrostatic stiffness (only relevant for enclosed water volumes). |
| Constraints | No Froude scaling. All vessels in a group must share the same include setting for added mass and damping and the same **waves are referred to** convention. QTFs must include second-order loads from all bodies; relative positions/headings in OrcaFlex must match the diffraction analysis. |

## Relationships

- **Referenced by [[Vessel.md]]**: Each Vessel holds a reference to one VesselType (and one of its named draughts). The Vessel supplies its own length (for Froude scaling), initial position, heading, and prescribed motion -- everything else comes from the VesselType.
- **Many-to-one**: Multiple Vessels can share one VesselType. This is the primary motivation for the VesselType abstraction.
- **Import from diffraction analysis**: VesselType data are typically imported from OrcaWave, WAMIT, AQWA, HydroStar, MOSES, WADAM, or generic text files with OrcaFlex markers. The conventions page ensures that data from any of these sources can be used directly without manual conversion.
- **Library usage**: A data file containing only VesselTypes (no Vessels) can be imported into other models as a hydrodynamic library.
- **Disturbance source**: A VesselType's sea state disturbance RAOs define how nearby [[3DBuoy.md]] objects, [[6DBuoy.md]] objects, and [[Line.md]] sections/attachments experience the disturbed wave field.
- **Multibody groups**: Multiple vessel types can be linked into a multibody group for hydrodynamic interaction. This creates block added mass/damping matrices and shared RAO/QTF data.
- **Default VesselType**: OrcaFlex ships with a default 103m tanker VesselType. Its data come from an NMIWave diffraction analysis (with OCIMF drag coefficients) and include an 8% roll damping contribution modelled via other damping.

## Common Workflows

### 1. Importing Diffraction Data into a New VesselType

1. Create a new VesselType via the vessel types form. It initialises with the default 103m tanker data.
2. On the Structure page, set the vessel type length and (for each draught) the mass, inertia, and centre of mass.
3. On the Conventions page, set all conventions to match the diffraction program's output: direction signs, rotational RAO form (amplitude/steepness/slope), phase leads/lags, phase reference (crest/trough/crossing), waves referred to by, symmetry, and QTF data source conventions.
4. Import RAO, QTF, stiffness, added mass, and damping data using OrcaFlex's import facility for your diffraction program (OrcaWave, WAMIT, AQWA, etc.) or from generic text files.
5. If using displacement RAOs, verify the import set QTF data source conventions and rotation conventions correctly (WAMIT does this automatically).
6. Run the **check RAOs** visualisation for each draught and direction to verify smooth curves approaching the expected long-wave limit.
7. Verify added mass and damping consistency via the impulse response / added mass / damping graphs. Check that the realised IRF matches the idealised IRF and that cutoff effects are acceptable.
8. Set current/wind drag coefficients (OCIMF method), areas, and load symmetry. Use the **view coefficients** button to inspect the interpolated curves.

### 2. Sharing a VesselType Across Multiple Vessels

1. Create a VesselType and populate it with hydrodynamic data as above.
2. Create multiple Vessels. On each Vessel's data form, select the VesselType and the desired draught.
3. Set vessel-specific data: initial position, heading, vessel length (for Froude scaling), prescribed motion if any.
4. If the Vessel length differs from the VesselType length, all VesselType data (RAO periods, QTF periods, stiffness, added mass, damping, drag) are automatically Froude-scaled.

### 3. Creating a VesselType Library

1. Create a data file with one or more VesselTypes fully defined.
2. Include no Vessels at all (or vessels can be present -- the file will still work as a library).
3. Save the file. In other models, import it to bring in the VesselType definitions.

### 4. Setting Up a Multibody Group

1. On the VesselType form, define one vessel type/draught for each interacting vessel. For identical vessels, create a copy of the draught with a distinct name.
2. Click **multibody data**, specify the number of groups and their names.
3. On the **interacting bodies** page, list bodies and map each to its vessel type/draught. Set the stiffness/added mass/damping reference origin for each.
4. Import the $6N{\times}6N$ added mass and damping matrices from a multibody diffraction analysis.
5. Ensure all vessels in the group use identical added mass and damping include settings and wave reference convention. Froude scaling must be disabled (vessel length must equal vessel type length, or be `~`).
6. Place vessels at the relative positions and headings that match the diffraction analysis, and ensure these are satisfied after static analysis.
7. For sea state disturbance from the group, specify sea state RAO data on one vessel type; assign that vessel as the disturbance vessel for downstream objects.

## Gotchas and Notes

### Froude scaling
- When vessel length differs from vessel type length, **all** vessel type data are Froude-scaled, including RAO periods. You must ensure the Froude-scaled periods still cover the actual wave periods.
- Froude scaling is **not permitted** for vessels in a multibody group. The vessel length must match the vessel type length or be `~`.
- Historical data files with `~` as the vessel type length value will error -- this must be replaced with a numeric value.

### RAOs
- **Zero-period RAO**: OrcaFlex enforces zero amplitude at zero period. If your data contain a non-zero value there, it is overridden and a warning is issued. Include a zero-amplitude row at zero period to suppress the warning.
- **Long-period extrapolation**: For periods beyond the longest in the table, OrcaFlex uses the longest-period value (constant extrapolation). Define the infinite-period RAO for free-floating vessels to avoid warnings about uncovered wave components.
- **Direction spacing**: RAO directions should be spaced 30 degrees or less. Sparse direction coverage leads to poor complex-valued interpolation.
- **Convention mismatches are the dominant source of RAO errors**: the direction being measured clockwise vs anticlockwise, waves coming from vs going to, phases as leads vs lags -- all of these can flip signs or shift phases by 180 degrees. The complex-value checking graphs are designed to catch these, but multiple problems can have identical symptoms. Always get the convention documentation from the data supplier.
- **Symmetry constraints**: All RAO origins, QTF origins, and phase origins must lie on all symmetry planes (or on the vertical axis for circular symmetry). Sea state RAOs are exempt from symmetry.
- **Displacement RAOs are required for QTF modification**: Even if you are using wave load RAOs and calculated primary motion, displacement RAOs must be present for OrcaFlex to subtract common second-order loads from input QTFs. Without them, no QTF modification is performed.

### QTFs
- **Newman approximation limitations**: Poor in shallow water and with spread wave directions. In these cases the full QTF method is preferable despite higher computational cost.
- **Full QTF data volume**: A complete full QTF table has $n_\beta^2 n_\tau^2$ rows (e.g., 12 directions x 26 periods = 97,344 rows). These data cannot be typed manually -- they must be imported.
- **Bidirectional QTFs and symmetry**: If the vessel type has a symmetry plane, bidirectional full QTFs must still cover the full 360-degree range of directions. Symmetry-based reduction only works for unidirectional QTFs.
- **QTF sign convention**: For Newman QTFs, positive values = in-phase contribution, negative = out-of-phase. This is independent of the RAO phase conventions.
- **Relative positions in multibody groups**: QTFs for multibody groups assume relative positions and headings match the diffraction analysis. The static analysis must produce these same relative positions.

### Stiffness, Added Mass, and Damping
- **Symmetric matrices required**: OrcaFlex enforces symmetric added mass and damping matrices. For vessels with zero forward speed this is theoretically required anyway.
- **Constant vs frequency-dependent**: The constant method uses a single matrix pair suitable for one frequency. If vessel motion spans a wide frequency range, use frequency-dependent with appropriate cutoff tolerance.
- **Centre of buoyancy explicit vs `~`**: Explicit centre of buoyancy enables nonlinear moment-arm tracking (important for spars). The `~` form assumes it lies vertically aligned with the centre of mass, which limits accuracy at large angles.
- **Sectional method**: Required for open-ended hulls. All 6 rows of the stiffness matrix must be specified (unlike the displacement method). The datum buoyancy load is generally non-zero.

### Other Damping
- **Diagonal terms only**: No coupling effects (surge-pitch, sway-roll) are included at the reference origin. Place the reference origin near the overall centre of damping.
- **Circular symmetry and quadratic damping**: With circular symmetry, a cross-flow drag model is applied; otherwise each direction is treated independently.
- **No specific physical model**: Other damping is a catch-all for unmodelled damping. In the absence of guidance, use a single consistent frame of reference.

### Current and Wind Loads
- **Not suitable for submerged vessels**: The OCIMF formulation assumes a surface vessel.
- **Wind reference height**: OCIMF convention is wind speed at 10m above mean water level.
- **Yaw rate drag factors**: Current load only; not applied to wind load. For slender ships with load origin at centre, surge and sway factors are typically zero.

### Sea State Disturbance
- **Nonlinear waves incompatible**: A warning is issued if a nonlinear wave train is present.
- **5D grid completeness**: Full 5D interpolation requires a complete Cartesian grid of $n_\theta \cdot n_T \cdot n_x \cdot n_y \cdot n_Z$ rows. Missing combinations cause errors.
- **Line section boundaries**: Neighbouring line sections cannot specify different disturbance vessels (unless one is "(none)"). Insert an intervening section to work around this.
- **Position relative to vessel**: The coordinate frame for sea state positions follows low-frequency yaw only, not the full vessel rotation.

### Default Data Caveats
- The default 103m tanker has a **significant heave resonance in beam seas at 7s period**.
- Default data have limited significant figures (from NMIWave output). Some derived values show many digits but are no more accurate.
- Default data should only be used for rough preliminary analysis of tanker-like vessels when no better data are available.

### Primary Motion Dependency
- Structure data (mass, inertia, centre of mass) only affect motion for calculated primary motion.
- Displacement RAOs only apply when superimposed motion = **RAOs + harmonics** (or for QTF modification).
- Wave load RAOs, QTFs, added mass, and damping only affect motion when primary motion is a calculated option and the corresponding effect is included.
- Stiffness only affects dynamics for calculated primary motion, and static analysis only if **include in static analysis** is set to **6 DOF**.

## See Also

- [[Vessel.md]] -- the Vessel object that references a VesselType. Vessels supply position, heading, and length; VesselTypes supply the hydrodynamic database.
- [[Line.md]] -- lines can be disturbed by sea state disturbance RAOs defined on a VesselType.
- [[3DBuoy.md]] -- 3D buoys can experience disturbed sea state from a VesselType.
- [[6DBuoy.md]] -- 6D buoys can experience disturbed sea state from a VesselType.
- [[../source-summaries/Vesseltheory,RAOsandphases.md|RAOs and phases]] -- theory of displacement RAOs and wave load RAOs.
- [[../source-summaries/Vesseltheory,Stiffness,addedmassanddamping.md|Stiffness, added mass and damping]] -- theory of hydrostatic stiffness, radiation damping, and added mass.
- [[../source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md|Wave drift and sum frequency loads]] -- theory of second-order wave loads, Newman's approximation, and wave drift damping.
