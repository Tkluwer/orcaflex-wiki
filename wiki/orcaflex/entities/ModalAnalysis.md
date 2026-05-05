---
title: "ModalAnalysis"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["modal analysis", "eigenvalue analysis", "natural frequencies", "mode shapes", "mode loads", "normalisation", "offset distribution", "Lanczos", "VIV"]
source_pages:
  - "Modalanalysis,Theory.md"
  - "Modalanalysis,Dataandresults.md"
related_entities:
  - "[[Line.md]]"
  - "[[VIVAnalysis.md]]"
  - "[[FatigueAnalysis.md]]"
related_concepts: []
---
# ModalAnalysis

## Overview
A ModalAnalysis computes the undamped natural modes (eigenmodes) of either the whole model system or a single line, oscillating about the static equilibrium position. It solves the generalised eigenproblem omega^2 M x = K x, where M is the mass matrix and K is the stiffness matrix, to find natural frequencies (eigenvalues) and mode shapes (eigenvectors). The analysis is accessed from the Results menu and requires that the static position of the model has already been calculated.

OrcaFlex uses two eigensolvers depending on problem size: the iterative Lanczos algorithm (faster, less memory) when the number of requested modes m satisfies m <= n/3 and m <= 1000, and a direct tridiagonal diagonalisation method otherwise. Mode shapes are normalised so the largest component magnitude over all nodes is 1. The eigenvectors are only unique up to a scalar multiple -- it is the relative differences between components that constitute the mode shape.

## Purpose & Typical Use
ModalAnalysis serves two primary purposes:

- **Natural frequency characterisation**: Identifying the natural periods and mode shapes of risers, mooring lines, or entire floating systems. This is essential for understanding potential resonance with wave frequencies or VIV excitation.
- **VIV input generation**: Producing mode shape files for SHEAR7 and VIVA frequency domain VIV programs. These programs require modal data (frequencies, offset distributions, curvature) that OrcaFlex generates through its fully 3D modal analysis, then converts to the 1D scalar values expected by the VIV codes.

A modal analysis can be configured as **whole system** (all free degrees of freedom) or **single line** (optionally including coupled objects). Single line analysis with coupled objects is especially important for VIV modes file generation, since isolated line modes may be unrealistic if the line interacts with connected structures.

## Key Properties / Members

### Analysis Configuration
| Parameter | Description |
|-----------|-------------|
| Analysis scope | Whole system or single line |
| Include coupled objects | Single line only: includes free DOFs coupled to the line's DOFs (via mass/stiffness matrices) plus child object DOFs |
| Mode range | All modes or specified range (calculating only a small number is much faster for large systems) |
| Calculate mode shapes | If unchecked, only natural periods are computed -- much quicker but no shape/loads data |

### Degrees of Freedom Handling
- **Whole system**: All free DOFs whose values are calculated by static analysis.
- **Single line (no coupled objects)**: Free DOFs of the selected line only.
- **Single line (with coupled objects)**: Free DOFs of the line plus all other free DOFs coupled via mass/stiffness matrices, plus child object DOFs.

### Theoretical Handling of Real-World Effects
| Effect | How Handled |
|--------|-------------|
| Seabed friction | Non-conservative friction replaced by conservative linear spring (ks x a, where ks is seabed shear stiffness and a is node contact area) |
| Fluid loading stiffness | Excluded -- undamped modal analysis omits damping and associated stiffness terms |
| Nonlinear line stiffness | Local tangent stiffness used; for hysteretic bending, depressurised uses final two-row slope, pressurised uses average; externally calculated uses nominal value |
| Vessel added mass | Excluded if frequency-dependent; constant matrix included; users should choose matrix values appropriate to the frequencies of interest |
| Line containment | Excluded to avoid cross-line inertial coupling and high computational cost (except contained line external fluid density) |

### Mode Classification (Single Line, with Current)
When a single line analysis is performed with non-zero relative current, each mode is classified by its **offset distribution** -- the percentage of modal motion in inline, transverse, axial, and (if torsion included) rotational directions. This distribution determines the **mode type**:

| Mode Type | Criterion |
|-----------|-----------|
| Transverse | >90% transverse component |
| Mostly transverse | 50-90% transverse |
| Inline | >90% inline component |
| Mostly inline | 50-90% inline |
| Axial / Mostly axial | Analogous thresholds |
| Rotational / Mostly rotational | Analogous thresholds (torsion included only) |
| Mixed | No component >50% |

The offset distribution components are calculated as root-sum-square of node offsets weighted by nodal lengths, providing discretisation-independent measures.

### Results Views
| View | Content |
|------|---------|
| Modes view | Wire frame 3D view of selected mode shape superimposed on static position; current direction shown; animation with mode period or fixed 5s cycle |
| Modes table | Spreadsheet: natural periods, frequencies, mode shapes (global or local axes), offset distribution, mode type, modal mass, modal stiffness |
| Modes graph | Range graphs of normalised mode offset versus arc length; X/Y/Z curves; arc length axis customisable (horizontal/vertical, inverted) |
| Loads table | Dynamic variations in shear force, tension, bend moment, torque per unit mode amplitude; per line end and mid-segment |
| Loads graph | Range graphs of mode loads versus arc length; separate curves for shear (x,y), tension, bend moment (x,y), torque |
| VIV page | Single line only, with current: mode type table, offset distribution, export selection for SHEAR7/VIVA modes files; default selection = transverse and mostly transverse modes |

### Mode Loads
Mode loads are the amplitudes of dynamic load variations that would arise if the system oscillated in a given single mode. They represent linearised changes ignoring all nonlinear effects and fluid damping. They are reported as per-unit-mode-amplitude values. The normalisation of the mode shape affects the magnitude of the mode loads.

## Relationships
- **Prerequisite for**: [[VIVAnalysis.md]] -- SHEAR7 and VIVA frequency domain VIV models require modes files generated by ModalAnalysis. The mode selection table on the VIV page directly feeds the modes file export.
- **Operates on**: [[Line.md]] -- single line modal analysis targets a specific line, using its mass and stiffness properties from the static equilibrium position.
- **Can include**: Vessel and other connected objects -- whole system analysis includes all free DOFs; single line analysis with coupled objects includes connected structure DOFs.

## Common Workflows
1. **Calculate statics**: Run the static analysis to establish the equilibrium position about which modes will be computed.
2. **Open modal analysis**: Via Results menu.
3. **Configure scope**: Choose whole system or single line. For VIV modes file generation, choose single line with coupled objects if the line interacts with connected structures.
4. **Select mode range**: Specify the first and last mode of interest.
5. **Calculate**: Check "calculate mode shapes" for full results. Run the analysis.
6. **Review modes**: Browse the modes view (3D wire frame animation), modes table (periods/frequencies/shapes), and modes graph (offset vs. arc length).
7. **Review mode loads**: Inspect the loads table and graph for shear force, tension, bend moment, and torque per mode.
8. **Export for VIV**: On the VIV page, verify mode type classification and offset distribution. Select which modes to include (default: transverse and mostly transverse) and export to SHEAR7 or VIVA modes file.

## Gotchas & Notes
- **Static state required**: Modal analysis cannot be performed on reset state. The model must have completed a static analysis, since modes are computed about the static equilibrium position.
- **Discretisation limits accuracy**: Accuracy is better for lower modes and progressively worse for higher modes. The highest modes (wavelengths comparable to segment length) are unlikely to be physically realistic.
- **Mode shape non-uniqueness**: Eigenvectors are unique only up to a scalar multiple. OrcaFlex normalises so the largest component magnitude over all nodes is 1.
- **Mode classification needs current**: Offset distribution and mode type classification are only available for single line analyses with non-zero relative current flow normal to the line. Without current, or if the line is entirely above water, this information is not reported.
- **VIV mode selection**: For exactly straight vertical risers, bending modes appear as twin pairs with near-identical frequencies in orthogonal directions. Export only one of each pair (the one nearest the transverse direction). OrcaFlex's default selection (transverse and mostly transverse) handles this automatically.
- **Coupled objects for realistic VIV modes**: For some systems, single line modes calculated in isolation produce unrealistic mode shapes. Including coupled objects captures the modal interaction between the line and connected structures.
- **Lanczos vs. direct**: The Lanczos algorithm is faster and uses less memory for large problems, but it finds eigenvalues sequentially. If you request modes 5-10, the solver must first find modes 1-4 internally.
- **Vessel added mass**: If vessel added mass and damping data are frequency-dependent, added mass is neglected in modal analysis. To account for it, use a single constant added mass matrix with values appropriate to the frequencies of interest. Perform multiple modal analyses with different matrices if added mass varies significantly.
- **Hysteretic stiffness approximation**: For hysteretic bend stiffness, modal analysis uses an approximation (slope of final two depressurised rows, or average for pressurised). In practice, tension often dominates bend stiffness for lateral stiffness, so the inaccuracy may not be significant.
- **Mode load linearity assumption**: Mode loads assume the system is linear. Real OrcaFlex simulations include nonlinear effects, so load variations from a simulation constrained to follow a mode shape will not exactly match mode load predictions.
- **Whole system graphs**: For whole system analyses with multiple lines, range graphs concatenate lines sequentially in model browser types view order, with cumulative arc length.

## See Also
- [[Line.md]] -- the line object whose modes are computed in single line analysis
- [[VIVAnalysis.md]] -- frequency domain VIV models (SHEAR7, VIVA) consume modes files produced by ModalAnalysis
- [[FatigueAnalysis.md]] -- SHEAR7 fatigue collation indirectly depends on modal analysis for modes file generation
