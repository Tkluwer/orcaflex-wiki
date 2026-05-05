---
title: "Line Type"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["line-type", "structural-properties", "hydrodynamic-properties", "material", "line-categories", "line-type-wizard"]
source_pages:
  - "orcaflex/source-summaries/Linetypes,Data.md"
  - "orcaflex/source-summaries/Linetypes,Structuredata.md"
  - "orcaflex/source-summaries/Linetypes,Dragliftdata.md"
  - "orcaflex/source-summaries/Linetypes,Frictiondata.md"
  - "orcaflex/source-summaries/Linetypes,Contactdata.md"
  - "orcaflex/source-summaries/Linetypes,Addedmass,inertia,slamdata.md"
  - "orcaflex/source-summaries/Linetypes,Geometry,massexpansiondata.md"
  - "orcaflex/source-summaries/Linetypes,Stressdata.md"
  - "orcaflex/source-summaries/Linetypes,Limitsdata.md"
  - "orcaflex/source-summaries/Linetypes,Structuraldampingdata.md"
  - "orcaflex/source-summaries/Linetypes,Coatingsliningsdata.md"
  - "orcaflex/source-summaries/Linetypes,Equivalentlinedata.md"
  - "orcaflex/source-summaries/Linetypewizard.md"
  - "orcaflex/source-summaries/Linetypes,Propertiesreport.md"
  - "orcaflex/source-summaries/Chain.md"
  - "orcaflex/source-summaries/Ropewire.md"
  - "orcaflex/source-summaries/Hosesandumbilicals.md"
  - "orcaflex/source-summaries/Homogeneouspipe.md"
  - "orcaflex/source-summaries/Linewithfloats.md"
  - "orcaflex/source-summaries/Covertypes.md"
  - "orcaflex/source-summaries/Linetypes,Plasticitywizard.md"
  - "orcaflex/source-summaries/Linetypes,Drawing.md"
related_entities:
  - "../entities/Line.md"
  - "../entities/Chain.md"
  - "../entities/Ropewire.md"
  - "../entities/HoseAndUmbilical.md"
  - "../entities/HomogeneousPipe.md"
  - "../entities/LineWithFloats.md"
  - "../entities/CoverType.md"
related_concepts: []
---
# Line Type

## Overview

A **Line Type** is the data object that defines all structural, hydrodynamic, and mechanical properties referenced by the segments of a Line in OrcaFlex. It is the property template that determines how a length of flexible line behaves under tension, bending, torsion, and environmental loads. Every line in an OrcaFlex model is divided into sections, and each section references one LineType -- this is how OrcaFlex knows the mass, stiffness, drag characteristics, stress limits, and contact behaviour of that part of the line.

Line types are defined on the line types data form. This form can hold more line types than are actively used, allowing you to maintain a library of standard line types for quick re-use across projects. One line type can be referenced by multiple line sections across different lines.

At the highest level, all line types fall into one of three **categories**:

1. **General** -- the most flexible category. Axial, bending, and torsional stiffnesses are entered directly (as $EA$, $EI$, $GJ$ values); mass is given per unit length. This gives complete manual control and is used for chains, ropes, umbilicals, hoses, flexible risers, bundles, seismic arrays, power cables, nets, and more.

2. **Homogeneous Pipe** -- appropriate for a pipe constructed from a single homogeneous material (e.g., a steel riser or a stress joint). Structural properties are derived from Young's modulus $E$, material density, and inner and outer diameters. Both diameters can vary with arc length (profiled line types), enabling stress joints and bend stiffeners. The Poisson ratio is available to model pressure-induced length changes. Coatings and linings can be added to model concrete weight coatings or plastic linings without altering the structural load path.

3. **Equivalent Line** -- used to simplify pipe-in-pipe and pipe-on-pipe systems. OrcaFlex combines the properties of a carrier line type and one or more secondary line types (internal or external) into a single equivalent line type. Geometry, mass, and stiffnesses are derived; drag, lift, and added mass must be specified explicitly. Stress results are reported for the carrier line.

## Purpose and Typical Use

Line types are the building blocks that give physical meaning to lines. Without a line type, a line section has no mass, no stiffness, and no interaction with the environment. The purpose of a line type is to capture -- in a single named data set -- all the properties that govern how a section of line resists deformation and interacts with fluid and seabed.

Typical scenarios:

- **Mooring analysis**: Define a chain line type (zero bend stiffness, compression limited, studlink or studless geometry) and a rope line type (synthetic fibre stiffness, axial static-dynamic stiffness).
- **Riser design**: Use a homogeneous pipe line type to model a steel catenary riser, or a general line type with hysteretic bending for a flexible riser's inter-layer friction behaviour.
- **Pipe-in-pipe flowlines**: Use an equivalent line type to combine the inner flowline and outer carrier pipe into one line for simplified modelling.
- **Buoyant sections**: Use a line-with-floats derived type (smeared buoyancy) to model distributed buoyancy modules without attaching discrete clumps.
- **Umbilical analysis**: Derive line type properties from empirical relationships based on outer diameter, using the wizard's umbilical category.
- **Buried pipelines**: Combine a line type with a cover type to model uplift resistance, downward stiffness, and ratcheting behaviour of buried lines.

The **Line Type Wizard** accelerates creation by deriving approximate properties from basic geometric inputs. Six structure types are supported in the wizard: chain, rope/wire, line with floats, homogeneous pipe, hose, and umbilical. The wizard produces General-category line type data (except for the homogeneous pipe structure, for which using the Homogeneous Pipe category directly is recommended instead).

## Key Properties

The line type data form organises properties across several pages. The properties visible depend on the line type category.

### Geometry, Mass, and Expansion

**Outer diameter (OD)** determines the displacement volume for buoyancy calculations. It also serves as the fallback for stress diameters, contact diameters, and drag/lift diameters when those are set to `~`.

**Inner diameter (ID)** defines the bore area used to calculate the mass of contents. Like OD, it falls back as the inner contact diameter.

For homogeneous pipes, OD and ID can be **profiled** -- varying with arc length through a variable data source. This enables modelling of stress joints and bend stiffeners where the cross-section changes along the line section.

**Centre of mass** $(x, y)$ defines an offset from the centreline, only used when torsion is included in the analysis. The contents centre of mass is always assumed to be at the centreline regardless of this offset.

**Bulk modulus** specifies compressibility. For incompressible line types, set to infinity. Compressibility affects buoyancy variation with depth.

**Material density** (homogeneous pipe only) is used to derive mass per unit length from the cross-sectional area.

**Mass per unit length** is the mass of the line structure per unit length excluding contents. Editable for General and Equivalent categories; derived from material density for Homogeneous Pipe.

**Expansion table** defines a grid of temperature $T$ and pressure $P$ versus expansion factor $\epsilon$. This determines how the material expands or contracts due to changes in contents temperature and pressure. The grid must be complete ($M \times N$ rows for $M$ temperatures and $N$ pressures). Interpolation is barycentric; extrapolation is by truncation to the nearest boundary value. Either $T$ or $P$ dependence can be eliminated by setting that column to `N/A`. Ditto (`"`) values are supported for readability. A line may use either an expansion table (via its line type) or a direct expansion factor, but not both.

### Structure (Axial, Bending, Torsional Stiffness)

**Young's modulus** (homogeneous pipe only) determines axial, bending, and torsional stiffnesses. It can be constant (linear) or variable (defining a nonlinear stress-strain relationship that produces nonlinear elastic bending stiffness -- note that axial and torsional stiffness remain linear even when $E$ is variable).

**Bend stiffness** -- the slope of the bend moment-curvature relationship, equivalent to $EI$. Can be specified as:

- **Linear**: a constant slope.
- **Elastic nonlinear**: a variable data table of bend moment magnitude against curvature magnitude, interpolated linearly. Zero moment at zero curvature is required.
- **Hysteretic nonlinear**: like elastic nonlinear but includes hysteresis effects from yield or inter-layer slippage. The line must include torsion. The **plasticity wizard** can generate this table from a stress-strain relationship (Ramberg-Osgood curve or direct table). The **statics model** sub-option (pressurised vs. depressurised) controls whether the nonlinear table or a linear post-slip stiffness is used during statics; the depressurised model is for risers installed without internal pressure.
- **Externally calculated**: bend moment computed by a user-defined external function. Torsion must be included.

**Axial stiffness** -- the slope of wall tension vs. strain, equivalent to $EA$. Supports:

- **Linear**: constant slope.
- **Nonlinear (elastic or hysteretic)**: variable data table of wall tension against axial strain. The hysteretic model is analogous to hysteretic bending. When hysteretic, data must be single-sided.
- **Axial static-dynamic stiffness**: different stiffness for static and dynamic analyses. The static stiffness can be linear or nonlinear (non-hysteretic). The dynamic stiffness $k_\mathrm{dyn} = \Delta {T_\mathrm{w}}^\textrm{air} / \Delta \epsilon$ can be specified via:
  - **Coefficient method**: $k_\mathrm{dyn} = a + b \times \max\{{T_\mathrm{w}}^\textrm{air}_\textrm{static}, 0\}$ (the SYROPE model). At least one of $a$ or $b$ must be non-zero.
  - **Tabular method**: $k_\mathrm{dyn} = f(\max\{{T_\mathrm{w}}^\textrm{air}_\textrm{static}, 0\})$ as a piecewise linear function.

  The dynamic axial stiffness is also used for modal analysis, mooring stiffness matrices, and explicit integration time step calculations.
- **Externally calculated**: wall tension from an external function.

**Note on axial strain definition**: Strain is defined as $(l - l_0) / l_0$, where $l_0$ is the unpressured, unstressed length.

**Poisson ratio** models length changes due to radial and circumferential stresses from internal and external pressure. Typical values: steel ~0.3, polyethylene ~0.4, range 0.0 to 0.5. The calculation assumes a homogeneous material; for complex structures like flexibles, an effective Poisson ratio can be used as an approximation.

**Torsional stiffness** -- the slope of torque vs. twist per unit length, equivalent to $GJ$. Supports linear, nonlinear (elastic or hysteretic), and externally calculated options. For nonlinear elastic, values for both positive and negative twist must be specified (no automatic reflection). For hysteretic, only positive twist data is needed. Torsion must be included for torsional stiffness to be active.

**Tension/torque coupling** defines a direct coupling where axial strain induces torque and twist induces tension. Only used when torsion is included.

**Additional bending stiffness** (homogeneous pipe only) increases the overall bending stiffness to represent coatings or linings (e.g., concrete coating on a steel flowline). OrcaFlex automatically adjusts stress and strain results to reflect load sharing between the original pipe structure and the additional stiffness.

**Warning**: Nonlinear stiffness behaviour (bending, axial, or torsional) breaks the assumptions of OrcaFlex's stress results and fatigue analysis. These facilities should not be used when there are significant nonlinear effects. The same warning applies to tension/torque coupling.

### Drag and Lift

**Drag coefficients** are defined for normal ($x$ and $y$) and axial ($z$) directions. The $z$ coefficient is constant. The $x$ and $y$ coefficients may independently be constant, or variable with Reynolds number, height above seabed, or both. A value of `~` for $y$ means "same as $x$".

For circular cylinders, the normal drag coefficient depends on Reynolds number $\Reyn$ and surface roughness. Below $\Reyn \approx 2\times10^4$, drag is approximately 1.2; above $3\times10^5$ it drops sharply for smooth cylinders (to ~0.28 at $\Reyn \approx 6\times10^5$, recovering to ~0.5 above $2\times10^6$). Rough cylinders show a less pronounced drop. Variable data is strongly recommended so OrcaFlex uses the instantaneous local Reynolds number. VIV can significantly increase drag coefficients.

For *axial* drag (skin friction only), typical values from ESDU data: 0.008 (smooth) or 0.011 (rough) in subcritical flow ($\Reyn < 3.8\times10^5$); negligible ($\Ct = 0$) at higher $\Reyn$. In practice, axial drag is often set to zero.

**Lift coefficient** acts normal to the line axis in the plane of the axis and seabed normal. Supports constant or variable (Reynolds number, height above seabed, or both).

**Drag/lift diameters** control reference areas. Normal area is $d_\mathrm{n} l$ and axial area is $\pi d_\mathrm{a} l$, where $d_\mathrm{n}$ is the normal diameter, $d_\mathrm{a}$ the axial diameter, and $l$ the element length. A value of `~` uses the outer diameter. Care is needed when transferring data between programs, as different software handles these calculations differently (some omit the factor of $\pi$ in axial area, some use a single diameter for both directions).

### Added Mass, Inertia, and Slam

**Added mass coefficients $C_\mathrm{a}$** are defined for normal ($x$, $y$) and axial ($z$) flow. The $x$ and $y$ coefficients can independently be constant or variable (close to sea surface or close to seabed); the $z$ coefficient must be constant. `~` for $y$ means "same as $x$".

**Inertia coefficients $C_\mathrm{m}$** follow the same directional pattern but only constant values are allowed. A value of `~` invokes the Froude-Krylov plus added mass formulation: for constant $C_\mathrm{a}$, this is equivalent to $C_\mathrm{m} = 1 + C_\mathrm{a}$. For homogeneous pipes, inertia coefficients are not user-specified and are internally set to `~`.

**Slam force data** determines the force applied as a line enters or exits the water surface. Separate values are required for water entry and exit, each configurable as a constant slam coefficient or variable with submergence. Setting a slam coefficient to zero disables slam forces for that direction.

### Friction

Seabed friction follows Coulomb's law: the friction force never exceeds $\mu R$, where $\mu$ is the friction coefficient and $R$ is the seabed normal reaction. Separate coefficients are defined for lateral and axial motion, with linear interpolation for intermediate directions. Setting the axial coefficient to `~` uses the lateral value for all directions.

Published friction data distinguish between *starting* friction (higher, representing breakout) and *sliding* friction (lower, representing steady motion). OrcaFlex does not support this distinction -- the sliding friction coefficient should be used, which is generally conservative. Typical values from Taylor and Valent (1984):

| Line type | Seabed type | Sliding coefficient |
|-----------|-------------|---------------------|
| Chain | Sand | 0.74 |
| Chain | Mud/clay | 0.56 |
| Wire rope | Sand | 0.25 |
| Wire rope | Mud/clay | 0.18 |

These are assumed to be axial values; transverse coefficients may be 50-100% higher. These coefficients apply to seabed contact only; friction with elastic solids is specified separately on the friction coefficients data form.

### Contact

**Outer contact diameter** governs contact with the seabed, elastic solids, and line-to-line clashing. When set to `~`, the line outer diameter is used. At line section boundaries, the *larger* of the two adjacent line types' contact diameters is used for seabed/elastic solid contact.

**Inner contact diameter** describes the bore for inside/around line contact models (one line placed within another). When set to `~`, the line inner diameter is used. At section boundaries, the *smaller* of the two adjacent types' diameters is used.

For homogeneous pipe line types, contact diameters are not directly editable but automatically account for applied coatings and linings.

**Clash stiffness and clash damping** control the clashing algorithm. Damping is only active under the explicit integration scheme.

### Stress and Limits

**Stress outer and inner diameters** define the load-bearing cylinder for wall tension and stress calculations. When set to `~`, they default to the pipe diameters. For complex cases (e.g., non-load-bearing buoyancy modules), stress diameters can be set explicitly to a smaller load-bearing cross-section.

**Allowable stress** is used solely to draw limit curves on stress range graphs. It does not constrain the actual stress. Set to `~` to suppress the curve.

**Stress loading factors** ($C_1$ for tension, $C_2$ for bending, $C_3$ for shear, $C_4$ for torque) define what proportion of each load component contributes to stress and code check results. Each factor multiplies the corresponding load. Default value is 1 (the line carries all loads). Values less than 1 are appropriate for composite structures where loads are shared. The tensile stress loading factor $C_1$ also scales the effective tension used in code checks:
$$\Te = C_1 \Tw - (\peei\ai - \po\ao)$$

Stress loading factors only affect post-simulation results (wall tension, stress, fatigue, code checks); they do not influence the simulation itself. This means they can be modified after a simulation has run.

**Compression is limited** controls how OrcaFlex handles slack segments. When *not* limited, segments act as struts supporting unlimited compression (preferred when bend stiffness is significant). When limited, segments behave as elastic Euler struts -- compression is capped at the segment Euler load $\pi^2 EI / l_0^2$. For chains and soft ropes with zero bend stiffness, the Euler load is zero, so this correctly prevents any compression. Euler load warnings indicate that segment lengths may be too long for the bending occurring -- shorter segments should be used.

**Allowable tension** draws a limit curve on range graphs and is used in normalised tension results. It does not constrain the actual tension.

**Minimum bend radii (MBR)** draw allowable curves on curvature and bend moment range graphs, and are used in normalised curvature results. Separate values can be set for $x$ and $y$ directions ($y$ can be `~` for "same as $x$"). MBR can be defined as variable data (MBR as a function of wall tension or effective tension), e.g., for steel core umbilicals where the minimum bend radius increases with tension. MBR does not constrain the actual curvature.

### Coatings and Linings

Available for homogeneous pipe line types only. Coatings and linings model additional mass and displacement from concrete coatings, plastic linings, etc. They contribute mass, weight, and displacement, and modify the pipe's inner and outer diameters, contact diameters, and drag diameters -- but they add no structural strength and are assumed non-load-bearing. Stress results use the underlying pipe's stress diameters.

Each coating/lining is defined by a **thickness** and **material density**. Single layers can be specified directly on the data form; multiple layers require a coatings/linings variable data source listing layers in application order (first layer adjacent to the pipe, etc.).

### Structural Damping

A reference to a **Rayleigh damping coefficient data set**, providing mass- and stiffness-proportional structural damping. May be set to "(no damping)" to disable. Not available when using the explicit integration scheme.

### Drawing

Each line type has a **pen** definition (colour, line style, thickness) for graphical display. Lines can override this with a line-specific pen.

## The Line Type Wizard

The line type wizard is a tool that derives line type data for common structures from basic geometric and material inputs. It operates on a single selected line type and requires the model to be in reset state to create or modify data.

### Wizard Structure Types

The wizard supports six structure types, each with its own input parameters:

1. **Chain** -- requires nominal bar diameter $d$. Derives geometry ($OD = 1.80d$ studless, $1.89d$ studlink), mass per unit length, axial stiffness, drag and added mass coefficients, and contact diameters. Produces a General category line type with zero bend stiffness and compression-is-limited enabled.

2. **Rope/Wire** -- supports five constructions: nylon (8-strand multiplait), polyester (8-strand multiplait), polypropylene (8-strand multiplait), 6x19 wire rope with fibre core, and 6x19 wire rope with wire core. Based on Marlow Ropes Ltd (1995) catalogue data. Input: nominal diameter $d$.

3. **Homogeneous Pipe** -- derives properties from material density $\rho$, Young's modulus $E$, Poisson ratio $\nu$, outer diameter $OD$, and wall thickness $t$. Calculates $ID = OD - 2t$, then derives axial stiffness $EA$, bending stiffness $EI$, and torsional stiffness $GJ = \frac{E}{2(1+\nu)}\frac{\pi}{32}(OD^4 - ID^4)$. Produces a General category line type, though Orcina recommends using the Homogeneous Pipe category directly instead, as it supports profiled diameters and stress-strain relationships natively.

4. **Hose** -- three categories: high pressure (unbonded, ID 2-15 inches), low pressure (bonded rubber, ID 2-20 inches), and fold-flat (steel reinforced, ID ~6 inches). Properties derived from empirical power-law relationships $y = a d^b$ fitted to project data. Significant spread exists between observed and fitted values.

5. **Umbilical** -- assumes steel wire armour and thermoplastic hose construction, OD up to 250 mm. Properties from empirical power-law fits.

6. **Line With Floats** -- smears distributed buoyancy modules evenly along the line. Inputs: base line type and float properties (diameter, drag, added mass, pitch). The wizard derives combined mass, diameter, drag, and added mass coefficients. Stiffness properties remain those of the base line type. Also works for regularly weighted sections (floats can have negative buoyancy).

### Three-Stage Flow

**Stage 1**: Select the structure category.
**Stage 2**: Enter the basic structure data (e.g., bar diameter, material properties). The wizard displays derived values for review, plus additional calculated properties (which may depend on a user-specified contents density).
**Stage 3**: Review all line type data. Bold text indicates wizard-derived values; non-bold values were not set by the wizard. You can manually adjust any value before clicking finish.

The wizard remembers your inputs for each line type. Re-opening in reset state allows editing; re-opening after reset is view-only.

### Important Warnings

Values generated by the wizard are approximate first estimates. Due to variations in properties between products, Orcina recommends using suppliers' data where available. For hoses and umbilicals, the empirical relationships are based on limited data sets with considerable spread; departing significantly from the indicative size ranges can produce misleading results.

## Relationships

A **Line** is divided into sections, and each section references one **LineType**. This is a many-to-one relationship: one line type can be used by many line sections across multiple lines. A line type not currently used by any line can still exist in the model as a library entry.

The three line type categories (General, Homogeneous Pipe, Equivalent Line) are not separate object types in OrcaFlex -- they are selectable categories within a single LineType data form. However, they represent different modelling philosophies:

- **Homogeneous Pipe** derives stiffness from material science ($E$, $A$, $I$, $J$).
- **Equivalent Line** derives stiffness by combining other line types.
- **General** gives the user full manual control over every stiffness and mass value.

The wizard's six structure types (Chain, Rope/Wire, Homogeneous Pipe, Hose, Umbilical, Line With Floats) generate General category data, except the Homogeneous Pipe wizard which produces a General type (with the native Homogeneous Pipe category recommended as a better alternative).

**CoverType** objects define buried-line cover material properties and are referenced by lines independently of line types. The line type's outer contact diameter influences how the cover interacts with the line.

External functions can be referenced for bend stiffness, axial stiffness, torsional stiffness, and stiffness result tracking. Rayleigh damping data sets are also referenced by name. Expansion tables, coatings/linings variable data, and all variable data sources for coefficients (drag, added mass, MBR) are referenced through the variable data system.

## Common Workflows

### 1. Creating a Line Type via the Wizard

1. Open the line types data form and create a new, named line type.
2. Ensure the model is in reset state.
3. Open the wizard via the wizard button.
4. Select the structure category (Stage 1).
5. Enter the basic data (e.g., chain bar diameter, pipe wall thickness) (Stage 2).
6. Review derived values -- check that diameters, mass, and stiffness are physically reasonable.
7. In Stage 3, review all data. Bold items are wizard-derived. Adjust any values as needed, or go back to modify wizard inputs.
8. Click finish to apply. Manually set remaining values the wizard could not derive (friction coefficients, allowable tension, MBR, etc.).

### 2. Assigning a Line Type to Line Segments

1. On the line data form, navigate to the structure page.
2. Define line sections by specifying their lengths and the line type each section uses.
3. For profiled homogeneous pipes, define the diameter profile variable data and reference it in the line type. Arc length is measured from the start of the section, increasing from end A toward end B.

### 3. Understanding the General Category (Full Manual Control)

For complex structures (flexible risers, umbilicals, hoses), use the General category:
- Set $EA$, $EI$, $GJ$ directly (either from supplier data or from first-principles calculations).
- Set mass per unit length directly.
- If the line exhibits hysteretic bending (e.g., flexible risers with inter-layer friction), set up a nonlinear bend stiffness table. The plasticity wizard can generate this from a stress-strain curve if the cross-section is uniform and homogeneous.
- Consider using axial static-dynamic stiffness for synthetic ropes where stiffness depends on mean tension.

### 4. Switching Between Categories

Be aware that switching the category of an existing line type can cause data loss. For example, switching from Homogeneous Pipe to General will convert derived stiffnesses into direct $EA$, $EI$, $GJ$ values -- but may discard category-specific data (profiled diameters, coatings, stress-strain relationships). Conversely, switching from General to Homogeneous Pipe requires entering material properties that may not correspond to the pre-existing stiffness values.

## Gotchas and Notes

**Category switching can silently lose data.** When switching between categories, data items specific to the old category may be discarded. Review all properties after switching.

**Wizard re-derivation overwrites manual edits.** If you re-open the wizard and click finish, all wizard-derived data is regenerated, overwriting any post-wizard manual adjustments. Re-apply manual edits after re-running the wizard.

**The homogeneous pipe wizard creates a General type, not a Homogeneous Pipe type.** Orcina recommends using the Homogeneous Pipe category directly when modelling homogeneous pipes, as it provides profiled diameters, native stress-strain relationships, and coatings/linings support.

**Nonlinear stiffness disables stress and fatigue results.** Any nonlinearity in bending, axial, or torsional stiffness (including hysteretic models, tension/torque coupling) breaks the assumptions underlying OrcaFlex's stress calculations and fatigue analysis. Use nonlinear stiffness only when the nonlinear effects are essential, and forego stress/fatigue results.

**Direct tensile strain is unavailable for certain axial stiffness modes.** When using hysteretic axial stiffness, static-dynamic stiffness, or externally calculated wall tension, the direct tensile strain result (and all derived results) cannot be produced because there is no unique tension-to-strain mapping.

**Axial drag area includes a factor of $\pi$.** OrcaFlex calculates axial drag area as $\pi d_\mathrm{a} l$, while some other programs omit the $\pi$ factor. This is a common source of error when transferring drag data between software.

**Drag/lift diameters vs. stress diameters vs. contact diameters vs. geometric diameters.** These are four independent sets of diameters, each serving different purposes. OD/ID define buoyancy and contents mass. Stress diameters define the load-bearing cylinder. Contact diameters define the collision envelope. Drag/lift diameters define reference areas for fluid loading. All default to OD (~) when not explicitly set, but can differ significantly in real structures.

**The equivalent line derivation has limitations.** Drag, lift, added mass, inertia, centre of mass, and allowable tension must be set explicitly -- OrcaFlex cannot derive these from the constituent line types. Stress results are reported for the carrier line only, with stress loading factors automatically scaled by the stiffness ratios.

**Expansion table requires a complete grid.** If you specify $M$ temperatures and $N$ pressures, you must provide exactly $M \times N$ rows. OrcaFlex will raise an error otherwise. Use `N/A` to eliminate dependence on one variable, and ditto (`"`) for readability in repeated values.

**Depressurised statics model for flexible risers.** When a riser is installed unpressurised, its bending stiffness is low (post-slip). After pressurisation, inter-layer friction increases the apparent bending stiffness. The depressurised statics model uses the linear post-slip stiffness (final two rows of the table) during statics, then transitions to the full hysteretic model during dynamics with continuity enforced.

**Plasticity wizard requires a pre-existing bend stiffness variable data source.** Before opening the plasticity wizard, you must create and select the variable data source that will hold the generated bend moment-curvature table. The wizard initialises it as hysteretic.

**Seabed friction does not distinguish starting from sliding friction.** Use the sliding friction coefficient (the lower value), which is generally conservative. Transverse friction may be 50-100% higher than the axial values published by Taylor and Valent.

**Stress loading factors can be changed post-simulation.** Unlike most data items, stress loading factors only affect derived results -- they do not influence the simulation dynamics. This means they can be adjusted after running a simulation to explore different load-sharing assumptions.

## See Also

- [[../entities/Line.md]] -- the line object whose sections reference line types
- [[../entities/Chain.md]] -- chain category details: geometry, drag, and stiffness derivations
- [[../entities/Ropewire.md]] -- rope/wire category details for synthetic and wire rope constructions
- [[../entities/HomogeneousPipe.md]] -- homogeneous pipe category: direct material-based property derivation
- [[../entities/LineWithFloats.md]] -- line-with-floats smeared buoyancy approach
- [[../entities/CoverType.md]] -- cover types for modelling buried lines
