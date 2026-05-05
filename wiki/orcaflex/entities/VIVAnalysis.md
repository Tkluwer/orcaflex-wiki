---
title: "VIVAnalysis"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["VIV", "vortex induced vibration", "frequency domain", "time domain", "SHEAR7", "VIVA", "wake oscillator", "vortex tracking", "drag amplification", "mode selection"]
source_pages:
  - "VIVanalysis.md"
  - "SHEAR7.md"
  - "SHEAR7datafile.md"
  - "SHEAR7modesfile.md"
  - "VIVA.md"
  - "VIVAdata.md"
  - "VIVAmodesfiles.md"
  - "VIVAresults.md"
  - "Wakeoscillatormodels.md"
  - "Vortextrackingmodels.md"
  - "Vortextrackingmodels,Dataandresults.md"
  - "Vortextracking(1)model.md"
  - "Vortextracking(2)model.md"
  - "Milanwakeoscillatormodel.md"
  - "IwanandBlevinswakeoscillatormodel.md"
related_entities:
  - "[[Line.md]]"
  - "[[ModalAnalysis.md]]"
  - "[[FatigueAnalysis.md]]"
related_concepts: []
---
# VIVAnalysis

## Overview
A VIVAnalysis controls how vortex induced vibration (VIV) is modelled on a line in OrcaFlex. It is configured on the VIV page of the line data form and offers a choice between frequency domain models and time domain models, with separate selections for static analysis and dynamic analysis. VIV is the oscillation of a bluff body (such as a riser or pipeline) caused by alternating vortex shedding in a current, which creates oscillating lift and (in some models) amplified drag forces.

The frequency domain models -- SHEAR7 and VIVA -- are industry-standard third-party programs that require separate licensing. They analyse steady-state conditions and interact with OrcaFlex through a coupled, iterative static analysis where VIV-calculated drag coefficients replace user-specified values. OrcaFlex can export input files for both programs or call them directly.

The time domain models are built into OrcaFlex and require no additional software. They are not limited to steady-state conditions and can model time-varying currents and wave effects. Two categories are available: wake oscillator models (Milan, Iwan and Blevins), which are heuristic inverse-method models using a hidden wake degree of freedom; and vortex tracking models (1 and 2), which are CFD-based, physically derived models solving boundary layer theory and the inviscid Navier-Stokes equations.

## Purpose & Typical Use
VIVAnalysis is used to predict VIV response, fatigue damage, and drag amplification on lines subject to current. Typical scenarios include:

- **Riser VIV screening**: Using SHEAR7 or VIVA to perform frequency domain VIV analysis across a range of current profiles, identifying modes likely to be excited and estimating fatigue damage rates.
- **Drag amplification analysis**: Using SHEAR7 or VIVA coupling to update drag coefficients in the static analysis, capturing the increased drag due to VIV (typically 2-3 coupling iterations to convergence).
- **Time domain VIV in unsteady flow**: Using wake oscillator or vortex tracking models to assess VIV response with time-varying current or combined wave/current loading.
- **Inline VIV studies**: Using vortex tracking models for qualitative investigations of inline VIV in low to moderate shear conditions (SHEAR7 and VIVA are limited to transverse or inline analysis, not both simultaneously).
- **Towed system VIV**: Using time domain models where VIV excitation arises from line motion rather than (or in addition to) fluid velocity.

## Key Properties / Members

### Model Selection (Line Data VIV Page)
| Setting | Options | Scope |
|---------|---------|-------|
| Statics VIV | None, SHEAR7, VIVA | Frequency domain only; applied during static analysis |
| Dynamics VIV | None, Milan, Iwan & Blevins, vortex tracking (1), vortex tracking (2) | Time domain only; applied during dynamic analysis |

### Frequency Domain Models

#### SHEAR7
Developed by Prof. K Vandiver at MIT, distributed by AMOG. Requires separate license.

| Parameter | Description |
|-----------|-------------|
| SHEAR7 executable location | Path to SHEAR7 program |
| Lift file location | Path to common.cl lift coefficient file |
| Coupling method | Full, partial (automatic modes), partial (user modes), user specified drag amplification |
| Convergence tolerance | Convergence criterion for coupled statics iteration (node displacement tolerance x nodal length) |
| First/last modes | Which modes to include in automatically generated modes file |
| Include coupled objects | Whether coupled degrees of freedom are included in modal analysis for modes file |
| User modes file / .plt file | For partial/user specified coupling methods |
| SHEAR7 version | Controls data file format compatibility |
| Output options | Controls which SHEAR7 output files are generated (anm, dmg, fat, str, curv, etc.) |
| Current profile discretisation | One per node or regular spacing |
| S-N curves | With endurance limit; per-section selection for v4.6+ |
| Stress concentration factors | Global and local SCFs |
| VIV diameter | Per section; ~ means same as normal drag diameter |
| Strouhal type/number | Rough cylinder or user specified |
| Lift coefficient table/factor | Which table in common.cl and reduction factor |
| Hydrodynamic damping coefficients | SHEAR7 damping parameters |
| Structural damping ratio | Global structural damping |
| Reduced velocity bandwidths | Single-mode and multi-mode (version dependent) |
| Stick-slip hysteresis | For umbilicals, power cables, unbonded flexibles (v4.11+) |

SHEAR7 automatically exports output files when run in batch mode or Distributed OrcaFlex. The coupled statics iteration (2-3 cycles typically) converges when no node moves more than tol x nodalLength. Drag coefficients from SHEAR7 replace user-specified values from the line type form.

#### VIVA
Developed by Prof. M Triantafyllou at MIT, distributed by JD Marine. Requires separate license. Uses an energy balance approach.

| Parameter | Description |
|-----------|-------------|
| VIVA executable location | Path to viva.exe |
| Coupling method | Full, partial (automatic modes), partial (user modes) |
| Convergence tolerance | Same interpretation as SHEAR7 |
| Target mode | Mode number for single-mode results, or ~ for multi-mode results |
| Number of points (NP) | Equally-spaced discretisation for VIVA input data |
| Damping type | Modal or constant (VIVA's G_M parameter) |
| Transverse damping ratio | Structural damping ratio (VIVA's ZETA parameter) |
| Use relative fluid velocity | Includes line velocity in flow velocity calculation |
| Fatigue data | S-N curve (log10(a), m) and stress concentration factor |
| Section type | Smooth, staggered buoyancy/bare, strake (general / P/D=17 h/D=0.2), fairing, Vetco (0-150 deg) |
| VIV diameter | Per section; ~ means same as normal drag diameter |
| Strake height/diameter ratio | For strake (general) section type |
| Fairing chord length, thickness | For fairing section type |

VIVA results appear as extra worksheets in the summary results: one per excited single mode plus a multi-mode sheet. Each reports max amplitude, max bend moment, max stress, drag coefficient, and fatigue life versus arc length. Amplitudes are single amplitudes (mean to peak).

### Time Domain Models

#### Wake Oscillator Models (Common)
Both Milan and Iwan-Blevins models share:
- **Strouhal number**: Default 0.2; calibrated with other default parameters.
- **Initial value**: Non-zero value to help start wake oscillation; sign randomised per node.
- **Model parameters**: Default (from published papers) or user-specified (for calibration).
- **Inline drag amplification**: Optional table relating amplification factor to transverse A/D.
- **Lift direction**: Transverse direction only; rotates with changing line orientation or flow direction.
- **Node steady motion**: Flow velocity uses fluid velocity minus filtered node velocity (filter period must be set appropriately).
- **Current and waves**: Both contribute to input flow velocity. Models were calibrated for steady state; unsteady flow is outside their intended application domain.

#### Milan Wake Oscillator (Falco, Fossati, Resta)
- Developed by a group in Italy.
- The wake oscillator force does NOT include the transverse Morison drag force. OrcaFlex adds standard drag separately.
- Calibrated assuming transverse Cd = 1.2 and Ca = 1.0; using other values takes the model outside its calibration domain.
- Uses filtered node position as mean position for relative offset calculation.
- Fixed line end nodes: wake oscillation does not develop, so vortex force decays to zero.
- Performs reasonably for uniform flow velocity along the riser; less satisfactory with strongly varying velocity.

#### Iwan and Blevins Wake Oscillator
- Derived from momentum conservation; wake degree of freedom obeys a Van der Pol equation.
- The model-generated force INCLUDES the standard Morison transverse drag force. OrcaFlex suppresses the transverse component of normal drag when this model is used, so the user-specified transverse Cd is not applied.
- Calibrated against experimental results for fixed, forced, and spring-mounted cylinders.

#### Vortex Tracking Models (Common)
Both vortex tracking models are CFD-based, solving boundary layer theory (Thwaites' method) near the cylinder surface and tracking discrete vortices in the inviscid wake. Key features:
- **Vortex tracking plane**: A 2D slice normal to the line axis, one per node. Each node handles its own fluid interaction.
- **Boundary layer**: Calculates separation point positions and vorticity shed per time step.
- **Strouhal number**: NOT built in -- emerges from the physics of vortex dynamics and boundary layer.
- **Smeared vortex points**: OrcaFlex uses smeared (not singular) vortex points for numerical stability.
- **Drag handling**: Both models include drag effects in transverse and inline directions (not axial). OrcaFlex suppresses normal Morison drag components but retains axial drag.
- **Maximum vortices logged**: Controls simulation file size and 3D view drawing speed. 0 = no logging; ~ = log all.
- **Vortex smear factor**: Default 0.1; values above 0.2 trigger a warning.
- **Vortex decay**: DecayConstant (per-step strength reduction), DecayThreshold1 (start distance), DecayThreshold2 (end distance). Decay is distance-dependent between thresholds, full rate below Threshold1, zero above Threshold2.
- **Validation**: Tend to substantially over-predict VIV amplitudes. Useful for qualitative investigations, especially inline VIV in low to moderate shear.

#### Vortex Tracking (1) (Sarpkaya and Shoaff)
The more detailed model:
- **Variable time step**: delta_t = 0.2 r/v = 1/50th of instantaneous Strouhal period.
- **Sheet management**: Detects sheet detachment points. Two attached sheets + most recent detached sheet modelled in detail as linked vortex sequences.
- **Sheet re-discretisation**: At each step, sheets are re-discretised to equally spaced arc lengths.
- **Coalescing**: Older detached sheets are coalesced to single vortex points. When sufficiently distant, vorticity transfers to nearest coalesced sheet of opposite sign (total vorticity preserved).
- **Wake line and entrainment**: Calculates tangent line between attached sheets; vortex points trailing into wake region are entrained into the opposite-sign attached sheet.

#### Vortex Tracking (2)
The simplified model:
- **Constant time step**: Equal to simulation outer time step.
- **No sheet management**: No sheet detachment, no entrainment, no re-discretisation.
- **Coalescing by mutual nearest neighbours**: At each step, finds mutually nearest neighbour pairs. Pair coalesced if separation < s_c, where s_c depends on distance d from disc: constant within 2r, increases quadratically with d beyond 2r. Separate thresholds for same-sign and opposite-sign pairs.
- **Creation clearance**: Controls distance (lambda x r) from disc surface for newly created vortices. ~ uses model 1 algorithm (cancel tangential velocity at separation point).

### Results (Time Domain Models)
| Result | Description |
|--------|-------------|
| Vortex force | Total lift + drag force from VIV model + axial Morison drag |
| Transverse VIV offset | Line position result for transverse motion |
| Stagnation point | Line angle result (vortex tracking only) |
| Separation points | Line angle result (vortex tracking only) |

## Relationships
- **Operates on**: [[Line.md]] -- VIV models are selected per line on the line data form's VIV page.
- **Requires**: [[ModalAnalysis.md]] -- both SHEAR7 and VIVA depend on modal analysis to generate modes files describing the line's natural frequencies and mode shapes.
- **Feeds into**: [[FatigueAnalysis.md]] -- SHEAR7 .plt output files produced during VIV analysis serve as load cases for SHEAR7 fatigue collation in the FatigueAnalysis tool.

## Common Workflows
1. **Select VIV model**: On the line data VIV page, choose statics VIV (SHEAR7 or VIVA) and/or dynamics VIV (Milan, Iwan-Blevins, or vortex tracking).
2. **Configure model-specific data**: Open the SHEAR7 data form or VIVA data form to set program locations, coupling method, convergence tolerance, hydrodynamic parameters, and section types.
3. **Run statics**: For SHEAR7/VIVA, the static analysis runs coupled iterations (2-3 typically) until drag coefficients converge. Results (enhanced Cd, VIV amplitudes, fatigue life) appear in summary results.
4. **Export for external use**: Export SHEAR7 .dat/.plt files or VIVA input files for standalone analysis.
5. **Run dynamics**: For time domain models, run a time domain simulation. VIV forces are calculated at each time step. View vortex force, transverse offset, and (for vortex tracking) vortex patterns in the 3D view.
6. **Feed into fatigue**: Use SHEAR7 .plt files as load cases in a FatigueAnalysis to collate VIV fatigue damage across multiple current conditions.

## Gotchas & Notes
- **Separate licensing**: SHEAR7 and VIVA are not Orcina products. They must be purchased and installed separately. Contact AMOG for SHEAR7 and JD Marine for VIVA.
- **Frequency domain = statics only**: SHEAR7 and VIVA analyse only steady-state conditions. They are available only for static analysis, not dynamics.
- **Time domain = dynamics only**: Wake oscillator and vortex tracking models are available only for dynamic analysis. They are not available for statics.
- **SHEAR7 version compatibility**: Orcina developed and tested the interface with specific SHEAR7 versions listed on the data form. Other versions may not be compatible.
- **SHEAR7 v4.11+ file extensions**: All file extensions are prefixed with `s7` (e.g. .s7dat, .s7mds). The interface handles this automatically.
- **Modes file generation is slow**: Full coupling regenerates modes files each iteration, which can be significantly slower than partial coupling for complex models.
- **One-to-one structural zones**: SHEAR7 assumes a one-to-one mapping between OrcaFlex line sections and SHEAR7 structural zones. Introduce section boundaries where SHEAR7 structural zone data must change.
- **Profiled line types**: OrcaFlex outputs a single structural zone for profiled line type sections. The SHEAR7 manual strongly recommends not using many structural zones for profiled types.
- **Free-flooding lines**: A free-flooding section spanning the water surface will have its mass smeared across the section in the SHEAR7 data file. Add a section boundary at the water surface to avoid this.
- **Vertical riser mode selection**: For a straight vertical riser, bending modes appear as twin pairs. Export only one of each pair (the one nearest the transverse direction) to SHEAR7.
- **No simultaneous transverse + inline**: SHEAR7 analyses either transverse or inline VIV, not both. Modes in the modes file must all be for the same direction.
- **VIVA target mode**: If set to a mode number VIVA does not predict will be excited, OrcaFlex reports a warning and uses the original line type Cd values.
- **Wake oscillator calibration limits**: Wake oscillator models are heavily tied to their calibration data sets. They are calibrated for steady-state conditions. Applying them to rapidly varying flow is outside their intended domain.
- **Milan model fixed ends**: The Milan model cannot predict VIV at fixed line end nodes -- the wake oscillation does not develop there.
- **Iwan-Blevins suppresses transverse drag**: Do not rely on the user-specified transverse drag coefficient when using Iwan-Blevins; the model includes its own transverse drag.
- **Milan does NOT suppress transverse drag**: The transverse drag coefficient still matters with Milan. The model was calibrated with Cd=1.2 and Ca=1.0.
- **Vortex tracking over-predicts**: Validation showed substantial amplitude over-prediction. Use for qualitative studies rather than quantitative design.
- **Vortex tracking large files**: Tracking hundreds of vortices per node produces very large simulation files. Set maximum vortices logged to control file size and 3D view performance.
- **Vortex smear factor**: Default 0.1. Values above 0.2 may be unrealistic. OrcaFlex issues a warning for high values.
- **Vortex decay constants**: Carefully consider default values; they are as given in Sarpkaya and Shoaff's report. Orcina recommends using defaults unless calibrating.

## See Also
- [[Line.md]] -- the line object that VIV models are applied to
- [[ModalAnalysis.md]] -- modal analysis provides modes files required by SHEAR7 and VIVA
- [[FatigueAnalysis.md]] -- SHEAR7 .plt files serve as load cases for VIV fatigue collation
