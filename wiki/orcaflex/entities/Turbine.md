---
title: "Turbine"
product: "OrcaFlex"
type: entity
category: "object"
topics: [turbines, wind-turbines, horizontal-axis, aerodynamics, BEM, blade-element-momentum, induction-factors, blades, hub, tower, rotor, aeroelasticity, unsteady-aerodynamics, dynamic-inflow, dynamic-stall, generator, pitch-control, external-functions]
source_pages: [
  "Turbines.md",
  "Turbinedata.md",
  "Turbineresults.md",
  "Turbinetheory,Aerodynamicload.md",
  "Turbinetheory,Blades.md",
  "Turbinetheory,Towerdisturbance.md",
  "Turbinedata,BEMandUA.md",
  "Turbinedata,Bladeprofile.md",
  "Turbinedata,Blades.md",
  "Turbinedata,Drawing.md",
  "Turbinedata,Generator.md",
  "Turbinedata,Hub.md",
  "Turbinedata,Propertiesreport.md",
  "Turbinedata,Tower.md",
  "Wingtypedata.md"
]
related_entities: ["Line.md", "Vessel.md", "6DBuoy.md", "Wing.md", "Hub.md", "Generator.md"]
related_concepts: ["blade-element-momentum-theory.md", "unsteady-aerodynamics.md", "tower-disturbance.md", "dynamic-inflow.md", "induction-scaling.md", "coordinate-systems.md", "object-connections.md", "external-functions.md", "rayleigh-damping.md"]
---
# Turbine

## Overview

A **Turbine** in OrcaFlex models a horizontal axis wind turbine (HAWT). It can represent both wind and tidal energy devices. The turbine object comprises dedicated sub-models for the generator, gearbox, hub, and blades, with blade pitch and generator torque or motion control supported through external functions. Blades can be represented as rigid bodies or allowed to be flexible to capture aeroelastic coupling effects. The blade structural model is analogous to that for lines.

A turbine is defined by the relative positions and orientations of its component parts, within a hierarchy of frames of reference. The turbine frame itself may be fixed or connected to a parent object (typically a Vessel or 6D Buoy representing the support structure), but it cannot be free. The hub and main rotor shaft rotate about the turbine's $z$-axis; for a conventional turbine operating without tilt or skew, this $z$-axis points in the same direction as the wind velocity.

Aerodynamic loading is calculated in OrcaFlex using a blade element momentum (BEM) method adapted from AeroDyn. By default, a quasi-steady BEM (equilibrium wake) model is used, in which the *induction factors* for each blade segment are recalculated every time step as a function of instantaneous relative flow conditions. Optional models include the Oye dynamic inflow model to capture delayed wake response, and the Gonzalez or Minnema Pierce unsteady aerodynamics (UA) models to account for dynamic stall and flow hysteresis effects.

## Purpose and Typical Use

Turbines are used for renewable energy analysis, specifically:

- **Aerodynamic loading on turbine rotors**: Calculating thrust, torque, and power from wind inflow on spinning blades, including induction effects through the rotor disk.
- **Turbine loading on support structures**: Determining the forces and moments transmitted through the turbine connection to the support structure (floating platform, jacket, monopile), enabling coupled aero-hydro-structural analysis.
- **Controller design and testing**: Pitch control and generator torque control via external functions; the referenced GitHub repository provides example Python controllers and a means to wrap a Bladed-style control DLL.
- **Tower shadow and dam effects**: Modelling the influence of the turbine tower on the wind field experienced by blade segments, important for both upwind (tower dam) and downwind (tower wake) rotors.
- **Aeroelastic analysis**: With free blade degrees of freedom, capturing blade deformation and its coupling with the aerodynamic loading (aeroelastic effects).

The turbine replaces and extends capabilities previously only available through specialized aeroelastic codes, integrating wind turbine loads directly into OrcaFlex's full coupled dynamic analysis environment.

## Key Properties

The turbine's data is organized across several sub-forms.

### Connection and Orientation (top-level data form)

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | text | Identifies the turbine | yes | -- |
| Connection | choice | **Fixed**, **anchored**, or connected to another object | yes | -- |
| Initial position (x, y, z) | real | Connection coordinates defining turbine position | yes | -- |
| Initial orientation (azimuth, declination, gamma) | real | Angles $\phi, \theta, \gamma$ defining turbine frame orientation relative to connection axes | yes | -- |
| Rotation sense | choice | **Clockwise** (conventional) or **anticlockwise** (some downwind turbines), as seen from upwind | yes | Clockwise |
| Imposed motion consistent with solver | boolean | Whether imposed velocity/acceleration values are modified for implicit solver consistency | yes | -- |
| Characteristic length | real | Affects convergence criteria for iterative solvers (on all-objects data form) | no | '~' |
| Characteristic force | real | Affects convergence criteria for iterative solvers (on all-objects data form) | no | '~' |

### Hub

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Radius | real | Offset of blade root from turbine origin along the pre-coned blade direction | yes | -- |
| Mass | real | Hub mass | yes | -- |
| Axial moment of inertia | real | About the main shaft, through the centre of mass | yes | -- |
| Transverse moment of inertia | real | About any axis through centre of mass perpendicular to main shaft | yes | -- |
| Centre of mass | real | Offset along main shaft from turbine frame, positive in turbine $z$-direction | yes | -- |
| Main shaft stiffness | real | Rotational stiffness of main shaft; if infinity, rigid connection to gearbox output | yes | -- |
| Main shaft damping | real | Rotational damping of main shaft (unused if stiffness is infinity) | yes | -- |
| Initial rotor angle | real | Angle between blade 1 root $z$-axis (projected) and turbine $x$-axis | yes | -- |
| Initial rotor angular velocity | real | Main shaft speed in statics; non-zero enables quasi-dynamic equilibrium | yes | -- |

When the initial rotor angular velocity is non-zero, the turbine is in a **quasi-dynamic equilibrium** during statics: blade DOFs and aerodynamic loads are evaluated in the non-inertial rotating hub frame, fully capturing steady-state loads for a smooth statics-to-dynamics transition.

### Blades

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Blade count | integer | Number of blades, evenly distributed around the hub | yes | -- |
| Pre-cone angle | real | Angle of blade $z$-axis away from turbine $xy$-plane | yes | -- |
| Pitch control mode | choice | **Common** (all blades share pitch) or **Individual** (per-blade pitch) | yes | Common |
| Initial pitch | real | Initial angle between blade fitting frame and root frame | yes | -- |
| Pitch controller | external function | External function returning pitch angle and derivatives; 'none' keeps initial pitch | no | none |
| Blade DOFs | choice | **Fixed** (rigid body) or **Free** (six DOFs per node, allows deformation) | yes | Fixed |
| DOFs solved in | choice | **Rotating frame** or **Inertial frame** (only for free DOFs) | yes | Rotating |
| Rayleigh damping coefficients | named set | Damping coefficient data (free DOFs, implicit solver only; mass coefficient must be zero) | no | (no damping) |
| Blade section count | integer | Number of sections representing the blade from root to tip | yes | -- |
| Section length (per section) | real | Unstretched length of each section | yes | -- |
| Target segment length / number of segments | real / integer | Segmentation control per section | yes | -- |
| Wing type (per section) | wing type name | Aerofoil wing type for aerodynamic coefficients | yes | -- |

**Blade segmentation and Frames**: Each blade is divided into sections, subdivided into segments. The blade extends from end A (root, at the hub) to end B (tip). All blades of a given turbine have identical structure. The fitting frame, defined relative to the hub by the hub radius, pre-cone angle and blade count, is the connection reference. The root frame is initially coincident with the fitting frame, rotated about the blade $z$-axis by the blade pitch angle. Blade pitch and twist sign conventions are opposite to the usual OrcaFlex convention for clockwise rotation sense.

### Blade Profile

Blade profile data are specified at discrete arc lengths independently of segmentation. Properties are interpolated linearly to mid-segment arc lengths.

**Geometry data** (required in all cases):

| Name | Type | Description |
|------|------|-------------|
| Aerodynamic twist | real | Cumulative twist of geometry frame relative to blade root (excluding pitch) |
| Chord | real | Chord length of the profile |
| Thickness | real | Maximum thickness as percentage of chord |
| Aerodynamic centre x, y | real | Offset from leading edge, as percentage of chord. This is where lift, drag, and pitching moment are applied. |

**Inertia data**:

| Name | Type | Description |
|------|------|-------------|
| Mass per unit length | real | Linear mass density |
| Rz | real | Radius of gyration about blade $z$-axis through COM, as percentage of chord |
| Ry/Rx | real | Ratio of radii of gyration; '~' approximates as thickness/chord |
| COM offset x, y | real | Centre of mass offset from leading edge, as percentage of chord |
| Inertia twist | real | Cumulative twist of inertia frame; '~' equals aerodynamic twist |

**Structure data** (only used if blade DOFs are free):

| Name | Type | Description |
|------|------|-------------|
| EI x, y | real | Bend stiffness components (relating bend moment to curvature) |
| EA | real | Axial stiffness |
| GJ | real | Torsional stiffness |
| Pre-bend curvature x, y | real | Unstressed curvature (radians per unit length) |
| Neutral axis offset x, y | real | Offset from leading edge, as percentage of chord |
| Shear centre offset x, y | real | Offset from leading edge, as percentage of chord; '~' equals neutral axis |
| Structural twist | real | Cumulative twist of structural frame; '~' equals aerodynamic twist |

When the shear centre is offset from the neutral axis, a coupling is introduced allowing axial strain to induce bending moment and curvature to induce tension. Pre-bend curvature results are reported relative to the pre-bent state.

### Generator

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Control mode | choice | **Specified rotation** (impose angular velocity) or **Specified torque** (apply moment) | yes | -- |
| Generator angular velocity / torque | real or external function | Constant value or external function; in specified torque mode the shaft rotation is a calculated DOF | yes | -- |
| Gear ratio | real | Turns of generator shaft per main shaft turn; negative for opposite directions | yes | -- |
| Inertia | real | Mass moment of inertia about the generator shaft | yes | -- |

In specified rotation mode with a constant velocity, the shaft rotation is ramped during the build-up period for a smooth start.

### Tower

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Tower influence | choice | **None**, **Potential** (classical potential flow), or **Bak** (potential correction parametrised by drag coefficient) | yes | None |
| Tower shadow | choice | **None**, **Powles** (cos-squared deficit), or **Eames** (Gaussian deficit) | yes | None |
| End A connection | choice | **Fixed**, **anchored**, or connected to another object (not the turbine) | yes | -- |
| End B connection | choice | **Fixed**, **anchored**, or connected to another object (not the turbine) | yes | -- |
| End positions | real | Connection coordinates for each tower end | yes | -- |
| Outer diameter (profile) | real | At discrete arc lengths from end A | conditional | -- |
| Drag coefficient (profile) | real | For Bak influence or tower shadow models; used only for disturbance calculation | conditional | -- |
| Turbulence intensity (profile) | real | For Eames shadow model; must be > 0.05; used only for disturbance calculation | conditional | -- |

The tower associated with an OrcaFlex turbine exists solely to influence the wind field used in the aerodynamic calculation. The tower is modelled as a profiled cylinder free to change length but unable to bend. Structural and aerodynamic tower properties are typically modelled by a **Line** object, with the turbine tower ends connected to the corresponding line ends.

### BEM and UA

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| UA model | choice | **None**, **Gonzalez**, or **Minnema Pierce** | yes | None |
| Included induction | choice | **None**, **Axial**, or **Axial and tangential** | yes | -- |
| Monitoring start time | real | Time after which BEM non-convergence and UA validity warnings are raised; '~' for all warnings | yes | -- |
| BEM tolerance | real | Accuracy for residual function root finding | yes | -- |
| BEM lower bound TSR | real | TSR below which induction is set to zero | yes | -- |
| BEM upper bound TSR | real | TSR above which induction is unmodified | yes | -- |
| Tip loss enabled | boolean | Prandtl tip loss model | yes | -- |
| Hub loss enabled | boolean | Prandtl hub loss model | yes | -- |
| Skewed wake enabled | boolean | Pitt and Peters skewed wake correction | yes | -- |
| Skewed wake factor | real | '~' defaults to $15\pi/32$ | yes | -- |
| Dynamic inflow enabled | boolean | Oye dynamic inflow model | yes | -- |
| Dynamic inflow tau | real | Time constant; '~' is calculated each time step | conditional | -- |

### Drawing

Wire frame: pens for turbine frame, hub, blades, node axes (with separate colours for x, y, z), and tower. Shaded drawing: default solid objects (circular cylinder hub, elliptic cylinder blade segments) or imported 3D models (.x, .obj, panel mesh formats). The 3D model rotates with the main rotor shaft. Draw size, culling mode, mirror in plane, and origin/orientation adjustments are available.

### Results

The turbine produces an extensive set of time-history results at both the turbine level and per-blade level.

**Turbine-level results**: Position, orientation (azimuth/declination/gamma, plus dynamic rotations), velocity and acceleration (global and local components, angular), connection forces and moments (global and local), generator angular velocity/torque/power, high speed shaft torque, main shaft angular velocity/torque, rotor angle, disc relative velocity, skew angle, induction weight, net rotor aerodynamic forces/moments/power, rotor swept area, thrust coefficient $C_t$, power coefficient $C_p$, and hub relative velocity.

**Blade-level results** (per blade, at specified arc length): Blade pitch, root connection forces/moments (global and fitting frame components), node kinematics (position, orientation, velocity, acceleration, angular velocity/acceleration), structural results (tension, shear force, bend moment, curvature, twist, torque -- available only with free DOFs), aerodynamic results (axial/tangential/skewed axial induction factors, undisturbed/disturbed relative velocities, $C_l$/$C_d$/$C_m$ coefficients, lift/drag/pitching moment per unit length, inflow angle $\phi$, angle of attack $\alpha$), tower clearance, line clearance, in-plane/out-of-plane deflection (free DOFs), UA weight, and Mach number.

> **Warning**: Turbine blades are relatively stiff; if blade internal load results are of interest, double precision logging should be enabled.

## Theory

### Blade Element Momentum (BEM) Theory

BEM theory combines momentum conservation with classical blade sectional theory to account for induction effects from the rotor itself. The calculation operates in the **nominal rotor plane frame** for each blade segment -- a frame derived from the segment's geometry but excluding aerodynamic twist and blade pitch.

The induction factors $a$ (axial) and $a'$ (tangential) relate the quasi-steady induced velocity $\vec{v}_q$ to the instantaneous disturbed relative velocity $\vec{v}$:

\begin{align}
    v_{q,x} &= - a \, v_x \\
    v_{q,y} &= + a' \, v_y \\
    v_{q,z} &= 0
\end{align}

The BEM problem is reduced to one dimension: the local inflow angle $\phi$. A residual function $\mathcal{R}(\phi)$ is solved iteratively using a bracketed root-finding algorithm:

\begin{equation}
    \mathcal{R}(\phi) =  \frac{\sin \phi}{1-a} - \frac{v_x}{v_y} (1-\kappa') \cos \phi
\end{equation}

where $\kappa$ and $\kappa'$ are non-dimensional parameters incorporating blade solidity $\sigma$, local lift and drag coefficients, and Prandtl tip/hub loss factor $F$. The local blade solidity is

\begin{equation}
    \sigma = \frac{n_B \, c}{2\pi \, r}
\end{equation}

with $n_B$ the blade count, $c$ the local chord, and $r$ the instantaneous radius. The Prandtl loss factor $F = F_{tip} \, F_{hub}$ accounts for three-dimensional flow effects near the blade tip and hub.

The **solution region** is identified per segment: if $\phi \, v_x > 0$, the turbine operates in the momentum/empirical region, with the Glauert/Buhl empirical correction applied when $\kappa > 2/3$. Otherwise it is in the propeller brake region. Induction factors are limited to a minimum of $-1$, with maxima of $1.5$ (axial) and $1$ (tangential).

### Dynamic Inflow (Oye Model)

The equilibrium wake assumption (instantaneous wake response) can be relaxed by enabling the Oye dynamic inflow model. Two cascaded first-order filters are applied to the quasi-steady induced velocities:

\begin{equation}
    \dot{\vec{v}}_{int} = \frac{1}{\tau} \vec{v}_q + 0.6 \dot{\vec{v}}_q - \frac{1}{\tau} \vec{v}_{int}
\end{equation}

\begin{equation}
    \dot{\vec{v}}_d = \frac{1}{\tau'} \left( \vec{v}_{int} - \vec{v}_d \right)
\end{equation}

where $\tau$ is either user-specified or calculated as $\tau = \frac{1.1}{1-1.3\bar{a}}\frac{r_x}{\bar{v}_a}$, and $\tau' = \left[0.39-0.26 \left( \frac{r}{r_x} \right)^2 \right] \tau$.

### Skewed Wake Correction

The Pitt and Peters correction is applied retrospectively to the converged axial induction factor, decoupled from the BEM iteration:

\begin{equation}
    a_{skew} = a \left(1 + F_s \frac{r}{r_x} \tan{\frac{\chi}{2}} \sin{\psi} \right)
\end{equation}

where $\chi = (0.6a + 1)\chi_0$ and $\chi_0$ is the skew angle between the turbine $z$-axis and the mean disturbed flow direction.

### Induction Scaling

When the tip speed ratio $TSR = \omega r_x / \bar{v}_a$ is low, BEM theory may be invalid. Induction factors are smoothly scaled from zero to full value as a function of TSR via a cosine taper between user-specified lower and upper TSR bounds.

### Unsteady Aerodynamics

Two UA models, based on the semi-empirical Beddoes-Leishman model, modify aerofoil coefficients to account for unsteady attached flow, trailing-edge separation, dynamic stall, and flow reattachment:

\begin{equation}
    C_{l,UA}, C_{d,UA}, C_{m,UA} = f \left(\vec{w}, \alpha, c, C_l, C_d, C_m, \text{UA data} \right)
\end{equation}

The UA models are applied after induction factors are determined (steady coefficients are used in the BEM calculation). Near the UA cutout angle or at very low inflow velocities, steady and unsteady coefficients are blended via the UA weight $\gamma_{UA} = \gamma_{\alpha} \gamma_{w}$.

### Tower Disturbance

The tower modifies the wind field experienced by blades through two categories of disturbance:

- **Tower influence** (potential theory, upwind and downwind): Potential (classical cylinder) or Bak (potential with drag correction) models.
- **Tower shadow** (empirical wake deficit, downwind only): Powles (cos-squared deficit) or Eames (Gaussian deficit) models.

The total disturbance is the sum of influence and shadow contributions, calculated at each blade mid-segment's aerodynamic centre.

### Blade Structural Model

Blades use a finite element structural model analogous to lines, with massless segments connecting nodes at which inertia is lumped. Each node carries A-frames and B-frames; half-segments meet at a mid-segment frame. If blade DOFs are **fixed**, nodes are rigidly constrained and the blade is a rigid body. If **free**, each node has six degrees of freedom (three translational, three rotational), bending stiffness is represented by linear elastic rotational springs, and axial/torsional stiffness by springs at the mid-segment. Crucially, external aerodynamic loading is applied at the mid-segment frame's aerodynamic centre (unlike lines, where loading is always at nodes).

### Aerodynamic Loads

The lift force (for conventional clockwise rotation sense, in the $\vec{w} \times \vec{z}$ direction) is:

\begin{equation}
    f_L = \frac12 \rho \, A \, C_l(\alpha) \, |\vec{w}|^2
\end{equation}

Drag force (in the $\vec{w}$ direction):

\begin{equation}
    f_D = \frac12 \rho \, A \, C_d(\alpha) \, |\vec{w}|^2
\end{equation}

Pitching moment (about the $z$-axis):

\begin{equation}
    m_z = \frac12 \rho \, A \, c \, C_m(\alpha) \, |\vec{w}|^2
\end{equation}

where $\rho$ is air density, $c$ is chord, $A$ is element area (chord times unstretched segment length), and $C_l$/$C_d$/$C_m$ are the wing type coefficients (modified by UA if active).

## Relationships

- **Connected to Vessel or 6D Buoy** -- The turbine cannot be free; it must be fixed, anchored, or connected to a parent object. Typically, the parent is a Vessel or 6D Buoy representing the floating support structure (spar, semi-sub, TLP). Connection forces/moments reported at the turbine provide the loading on the support structure.
- **Contains Hub** -- Defines hub mass, inertia, radius, main shaft stiffness/damping, and initial rotor state.
- **Contains Blades** -- Each blade uses a **Wing Type** for its aerofoil coefficients. Wing types are shared with 6D Buoy wings. Blade profile data defines geometry, inertia, and structural properties.
- **Contains Generator** -- Models the generator through either specified rotation or specified torque control modes, with gear ratio and inertia.
- **References Tower (via Line)** -- The turbine's aerodynamic tower is a profiled cylinder that modifies the wind field. The physical tower structure, however, is typically modelled as a separate **Line** object whose ends connect to the same parent structure and to the turbine tower ends.
- **External Functions** -- Pitch control and generator control can be driven by external functions. A reference implementation is provided at `https://github.com/Orcina-Ltd/turbine-controllers`.
- **Child objects connected to hub or blades** -- Other objects can connect to the turbine hub frame (using the turbine name) or to a specific blade node (using `turbine_name (blade #)` syntax).

## Common Workflows

### Setting up a floating wind turbine

1. Create a **Vessel** or **6D Buoy** representing the floating platform.
2. Create the **Turbine**, connecting it to the Vessel/6D Buoy at the tower-top interface.
3. Set the turbine orientation so its $z$-axis aligns with the rotor axis (typically horizontal for HAWTs).
4. Define the **Hub** (radius, mass, inertia, initial rotor state).
5. Define the **Blades** (count, pre-cone, wing type per section, blade profile data).
6. Define the **Generator** control mode and parameters.
7. Optionally, create a **Line** to model the physical tower structure. Connect the line ends to the platform and to the turbine tower ends. Define the turbine's aerodynamic tower profiles (diameter, drag coefficient, turbulence intensity).
8. Set up **BEM and UA** parameters (included induction, Prandtl losses, skewed wake, dynamic inflow, UA model).
9. Define **External Functions** for pitch and/or generator control if needed.
10. Set up wind conditions in the environment data.
11. Run statics: if initial rotor angular velocity is non-zero, the quasi-dynamic equilibrium will capture steady-state aerodynamic loads.
12. Run dynamics: monitor convergence and watch for BEM/UA warnings.

### Debugging BEM convergence

- Check the **monitoring start time** -- early transients (low rotor speed, ramping wind) often cause BEM failures that are expected and should be suppressed.
- Inspect blade-level results for induction factors and inflow angles to identify problematic blade segments.
- Verify that wing type coefficient tables cover the full range $-180^\circ \leq \alpha \leq +180^\circ$, with matching values at the endpoints.
- Reduce the **BEM tolerance** cautiously, with sensitivity studies.

## Gotchas and Notes

### BEM Limitations

- **Low tip speed ratio**: BEM theory can be invalid at low TSR, e.g. during startup or shutdown. Configure TSR scaling bounds to smoothly suppress induction in these regimes.
- **Propeller brake region**: If $\kappa < 1$ in the propeller brake region, or $\kappa < -1$ in the momentum/empirical region, the BEM solution is invalid and induction factors are set to zero.
- **BEM non-convergence**: The iterative root-finding may fail; if it does, induction factors are zeroed and a warning is raised (after monitoring start time).
- **2D theory in 3D geometry**: BEM is a 2D rotor-plane theory. OrcaFlex generalizes it via nominal rotor plane frames per segment, but the underlying assumption of annular streamtubes independent of neighbouring elements has limitations, especially for rotors with significant pre-cone, tilt, or deflection.

### UA Model Selection

- UA must be enabled both at the **turbine level** (UA model choice) and at the **wing type level** (UA enabled checkbox). Wing type UA data (alpha0, Cd0, Cm0, Cn1, Cn2, Cn_alpha, time constants, Strouhal number, cutout angle, filter cutoff) must be populated.
- If $C_{n,\alpha}$ is zero (e.g. cylindrical root sections), UA is not appropriate for that wing type.
- **Gonzalez vs Minnema Pierce**: Both are Beddoes-Leishman semi-empirical models but differ in their approach to flow separation modelling. The choice should be guided by validation against measured data for the specific aerofoil.
- **UA validity region**: The models can become invalid at large angles of attack (near the UA cutout) or very low inflow velocities (< 1 m/s). In these regimes, steady and unsteady coefficients are automatically blended. A warning is raised if blending is active or Mach > 0.3.

### Blade Stall Behavior

- At stall, lift drops and drag rises sharply. The steady coefficient table must capture this, and the UA model (if enabled) will add dynamic stall hysteresis -- lift may temporarily exceed static values before dropping, and reattachment may be delayed.
- The angle of attack $\alpha$ is always in the range $-180^\circ \leq \alpha \leq +180^\circ$; the first and last entries of the coefficient table must be $-180^\circ$ and $+180^\circ$ with matching coefficient values.

### Sign Convention Traps

- **Blade pitch and twist**: For clockwise rotation sense, positive pitch/twist rotates anticlockwise about the blade $z$-axis (contrary to the usual OrcaFlex convention). For anticlockwise rotation sense, the conventions are consistent.
- **Generator and main shaft results**: For anticlockwise rotation sense, reported angular velocities, torques, and rotor angles do NOT obey the usual right-handed convention.
- **Inflow angle $\phi$ and angle of attack $\alpha$ results**: Same anticlockwise exception applies.
- **Blade profile geometry frame**: For anticlockwise rotation sense, forms a left-handed coordinate system.

### Tower Subtleties

- The turbine tower is purely aerodynamic -- it modifies the wind field but has no structural properties. Model the physical tower as a separate **Line**.
- The tower cannot be connected to the turbine itself.
- Tower clearance results do NOT account for the cross-sectional extent of the blade.
- Line clearance results do NOT account for the cross-sectional extent of the blade.

### Double Precision Logging

Turbine blades are relatively stiff. If internal blade structural results (tension, shear, bend moment, curvature, torque) are of interest, enable double precision logging in the general data.

### DOF Frame Choice

Solving blade DOFs in the **rotating frame** is generally recommended -- it offers more stable simulation and supports larger time steps. If the initial rotor angular velocity is non-zero, blade DOFs are always solved in the rotating frame in statics regardless of this setting, so selecting the rotating frame ensures consistency between statics and dynamics.

### Rayleigh Damping

Mass proportional Rayleigh damping acts to damp rigid body motions and is inappropriate for turbine blades. The mass proportional coefficient must be set to zero when using Rayleigh damping on blades.

### Properties Report

Use the properties report (data form popup menu) to verify rotor diameter, total mass, centre of mass, inertia tensor, and per-segment interpolated profile data before running analyses.

## See Also

- [[Line.md]] -- Physical tower structure, mooring lines; blade structural model is analogous to line theory
- [[Vessel.md]] -- Typical parent object for floating wind turbine support structures
- [[6DBuoy.md]] -- Alternative parent object; also shares Wing Type data for attached wings
- [[Wing.md]] -- Shared wing type concept: aerofoil coefficient tables used by both turbines and 6D buoys
- [[Externalfunctions.md]] -- Pitch and generator control via external functions
- [[Rayleighdamping.md]] -- Damping coefficient data for free blade DOFs
- [[../concepts/coordinate-systems.md|Coordinate Systems]] -- Frames of reference, right-handed convention
- [[../concepts/object-connections.md|Object Connections]] -- Connection axes, connection coordinates
