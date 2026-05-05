---
title: "Constraint"
product: "OrcaFlex"
type: entity
category: "object"
topics: [constraints, connections, degrees-of-freedom, DOFs, calculated-DOFs, imposed-motion, free-constraints, compound-constraints, double-sided-connection, stiffness, damping, curvilinear-coordinates, solution-method, direct, indirect, Lagrange-multipliers, Euler-angles, release-condition, external-function, mapped-motion]
source_pages:
  - "orcaflex/source-summaries/Constraints.md"
  - "orcaflex/source-summaries/Constraints,Commondata.md"
  - "orcaflex/source-summaries/Constraints,CalculatedDOFs.md"
  - "orcaflex/source-summaries/Constraints,Curvilinearcoordinates.md"
  - "orcaflex/source-summaries/Constraints,Curvilinearexamples.md"
  - "orcaflex/source-summaries/Constraints,Drawing.md"
  - "orcaflex/source-summaries/Constraints,Externallycalculatedimposedmotion.md"
  - "orcaflex/source-summaries/Constraints,Imposedmotion.md"
  - "orcaflex/source-summaries/Constraints,Propertiesreport.md"
  - "orcaflex/source-summaries/Constraints,Results.md"
  - "orcaflex/source-summaries/Constraints,Solutionmethod.md"
  - "orcaflex/source-summaries/Constraints,Stiffnessanddamping.md"
related_entities:
  - "orcaflex/entities/Line.md"
  - "orcaflex/entities/Vessel.md"
  - "orcaflex/entities/6DBuoy.md"
  - "orcaflex/entities/Link.md"
  - "orcaflex/entities/3DBuoy.md"
  - "orcaflex/entities/Shape.md"
  - "orcaflex/entities/Turbine.md"
related_concepts:
  - "orcaflex/concepts/degrees-of-freedom.md"
  - "orcaflex/concepts/coordinate-systems.md"
  - "orcaflex/concepts/connection-coordinates.md"
  - "orcaflex/concepts/ramping.md"
  - "orcaflex/concepts/Lagrange-multipliers.md"
  - "orcaflex/concepts/Jacobian-matrix.md"
---
# Constraint

## Overview

A Constraint object models a controlled connection between two coordinate frames -- the *in-frame* and the *out-frame* -- allowing individual degrees of freedom (DOFs) to be fixed, freed, or prescribed. The out-frame can translate and rotate, independently in all six DOFs, relative to the in-frame. Children of the constraint are rigidly connected to the out-frame and therefore translate and rotate with it.

Constraint objects provide an enhanced, versatile means of connecting objects in OrcaFlex. They supersede the historical practice of using negligible 6D buoys as convenient frames of reference by providing a purpose-built mechanism for controlling relative motion between connected bodies.

There are three distinct constraint types: **calculated DOFs** (where the solver determines the equilibrium position of freed DOFs), **imposed motion** (where displacement of the out-frame relative to the in-frame is completely prescribed by time history or external function), and **free** (the in-frame has six fully independent DOFs and the out-frame remains coincident with it). Two mathematically distinct solution methods -- **direct** and **indirect** -- enforce the constraint equations; the indirect method uniquely enables double-sided connections.

## Purpose & Typical Use

Constraints are used when you need to model connections between objects with specific degrees of freedom. Common scenarios include:

- **Hinges and pivots**: Fix all translational DOFs and free a single rotational DOF to create a hinge between a line end and a vessel, or between two lines.
- **Sliding connections**: Free a single translational DOF and fix all others to model an object that can slide along a rail or guide.
- **Rigid connections with offsets**: Fix all six DOFs to rigidly connect two objects at a fixed offset.
- **Imposed motion**: Prescribe the motion of a child object (or system of objects) relative to a parent using a time history or external function, for example imposing vessel RAO motions onto a connected riser.
- **Arbitrary-curve and surface constraints**: Use curvilinear coordinates to constrain out-frame motion to a parametric curve (1 free coordinate) or surface (2 free coordinates), such as motion along a parabolic path or on a spherical surface.
- **Dynamic release**: Model the failure of a connection by releasing the out-frame from the in-frame when a user-specified condition is met (e.g. connection force exceeds a threshold).
- **Truss structures**: Use free constraints as vertices where multiple rigid lines meet, embodying the free DOFs at the junction.
- **Compound non-isotropic stiffness**: Chain multiple constraints with different stiffness/damping values to model direction-dependent behaviour.
- **Sea fastening**: Model tethers between subsystems using double-sided constraints with soft stiffnesses to extract individual connection loads.

## Key Properties

### Common Data (all constraint types)

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Name | text | Identifier used to refer to the constraint | Yes | -- |
| In-frame connection | choice | **Free**, **fixed**, **anchored**, or connected to another object | Yes | -- |
| In-frame initial position ($x$, $y$, $z$) | real | Position of the constraint in-frame in terms of connection coordinates | Yes | 0, 0, 0 |
| In-frame initial orientation ($\phi, \theta, \gamma$) | real | Azimuth $\phi$, declination $\theta$, and gamma $\gamma$ Euler angles defining the in-frame orientation $\Ixyz$ relative to connection axes $\Cxyz$ | Yes | 0, 0, 0 |
| Constraint type | choice | **Calculated DOFs** or **Imposed motion** | Yes | -- |
| Solution method | choice | **Direct** or **Indirect** | Yes | -- |
| Double-sided connection | checkbox | Available only when solution method is **indirect**; allows independent connection of the out-frame to another object | No | unchecked |
| Out-frame connection | choice | Only when double-sided; **free**, **fixed**, **anchored**, or connected to another object | Conditional | free |
| Out-frame initial position ($x$, $y$, $z$) | real | Only when double-sided; position of the constraint out-frame in terms of connection coordinates | Conditional | -- |
| Out-frame initial orientation ($\phi, \theta, \gamma$) | real | Only when double-sided; azimuth, declination, and gamma angles defining the out-frame orientation | Conditional | -- |

#### In-frame orientation (azimuth, declination, gamma)

The orientation $\Ixyz$ of the in-frame relative to the connection axes $\Cxyz$ is defined by the Euler angle sequence:

1. Start with $\Ixyz$ aligned with $\Cxyz$.
2. Rotate $\Ixyz$ by an angle $\phi$ about $I\urm{z}$ ($= C\urm{z}$ at this point).
3. Rotate by an angle $\theta$ about the resulting $I\urm{y}$ direction.
4. Rotate by an angle $\gamma$ about the resulting (and final) $I\urm{z}$ direction.

A positive angle means rotation clockwise about the positive direction along the axis of rotation; a negative angle means anti-clockwise.

> **Note:** Three-dimensional rotations are notoriously difficult to describe and visualise. It is best to check the resulting $\Ixyz$ directions by drawing the local axes on the 3D view.

### Calculated DOFs -- Cartesian

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Model type | choice | **Cartesian** or **curvilinear** | Yes | Cartesian |
| $x$ free | checkbox | Translational DOF along in-frame $x$-axis is calculated | -- | unchecked |
| $y$ free | checkbox | Translational DOF along in-frame $y$-axis is calculated | -- | unchecked |
| $z$ free | checkbox | Translational DOF along in-frame $z$-axis is calculated | -- | unchecked |
| $Rx$ free | checkbox | Rotational DOF about in-frame $x$-axis is calculated | -- | unchecked |
| $Ry$ free | checkbox | Rotational DOF about in-frame $y$-axis is calculated | -- | unchecked |
| $Rz$ free | checkbox | Rotational DOF about in-frame $z$-axis is calculated | -- | unchecked |
| Initial values | real | Initial value for each free DOF for the first static analysis iteration | Conditional | 0 |
| Out-frame release stage | text | Stage name at which the out-frame disconnects from the in-frame; '~' for no disconnection | No | ~ |

Any combination of free and fixed DOFs is permitted. A free DOF is calculated by the solver; a fixed DOF is locked at its initial offset (typically zero). The DOFs are defined relative to the in-frame axes.

If a constraint has no children connected to it other than other constraint objects, the dynamic equations for its free DOFs become singular (the constraint is effectively a massless object). In this case all free DOFs are ignored and the out-frame is assumed to remain rigidly attached to the in-frame in the position it was in when the last of its children was released.

### Calculated DOFs -- Curvilinear Coordinates

Curvilinear constraints require both **Python** and the **SymPy** module to be installed. They allow defining a bespoke set of free coordinates with user-specified mappings to the six basic DOFs ($x$, $y$, $z$, $Rx$, $Ry$, $Rz$).

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Model type | choice | **Curvilinear** | Yes | -- |
| Free coordinates | table | One row per user-specified coordinate, with name, initial value, characteristic value, and characteristic load | Yes | -- |
| Mapping | Python text | Python/SymPy expressions defining how each of the six basic DOFs ($x$, $y$, $z$, $Rx$, $Ry$, $Rz$) depends on the free coordinates | Yes | all zero |
| Out-frame release stage | text | Stage name at which the out-frame disconnects from the in-frame | No | ~ |
| Out-frame release condition | Python text | Script setting boolean `releaseCondition` based on coordinate values, connection forces, etc. | No | -- |

#### Free coordinates

Each free coordinate has:
- **Name**: used in mappings and results; may be a new name or one of the basic DOFs. The name `t` is reserved for simulation time.
- **Initial value**: value in reset state; used for first static iteration.
- **Characteristic value** and **characteristic load**: used analogously to characteristic scales for convergence measurement. A value of `~` lets OrcaFlex determine these from coupled objects.

#### Mapping

The mapping between free coordinates and the six basic DOFs is defined via Python/SymPy expressions. All six basic DOFs must be defined, either as free coordinates themselves or via mapping expressions. Examples:

```
# Single free coordinate q, straight line x=z:
x = q
y = 0
z = q
Rx = 0
Ry = 0
Rz = 0
```

```
# Parabola z = x^2, x as free coordinate:
y = 0
z = x**2
Rx = 0
Ry = 0
Rz = 0
```

```
# Spherical polar coordinates (r, theta, phi) with theta, phi in degrees:
theta_r = rad(theta)
phi_r = rad(phi)
x = r*cos(theta_r)*sin(phi_r)
y = r*sin(theta_r)*sin(phi_r)
z = r*cos(phi_r)
Rx = 0
Ry = 0
Rz = 0
```

Common mathematical functions (`sin`, `cos`, `tan`, `exp`, etc.) and constants (`pi`) are available from SymPy and act symbolically, not numerically. Reserved symbols include `t` (simulation time), `t0` (time at simulation start), `ramp`, `rampDot`, `rampDotDot`, `intRamp`, `rampStartTime`, and `rampFinishTime`.

Rotational mappings are expected in **radians**, not degrees -- this differs from the convention for Cartesian constraints.

#### Time-dependent mappings

Time-dependent mappings can constrain out-frame motion to curves or surfaces that change shape as the simulation progresses. To avoid discontinuities between statics and dynamics, it is recommended to use the ramping factor:

```python
v = 1 # velocity
y = 0
z = sin(x - ramp*v*(t - t0))
Rx = 0
Ry = 0
Rz = 0
```

> **Warning:** Time-dependent curvilinear constraints and Rayleigh damping are not fully compatible. This may lead to unrealistic tension results for connected lines using Rayleigh damping.

#### Imposed motion mappings

Time-dependent mappings can completely prescribe out-frame motion as a function of time, without needing to define any free coordinates:

```python
omega = 1.0 # rad/s
x = 0
y = 0
z = 0
Rx = 0
Ry = omega*t
Rz = 0
```

This can be more convenient than a time-history imposed motion constraint or an externally calculated one when the motion is a simple prescribed function of time.

#### Release condition

A Python boolean expression can dynamically release the out-frame based on user-specified criteria. The condition is evaluated numerically, *not* symbolically, so NumPy imports may be needed. Available pre-defined variables:

| Variable | Description |
|----------|-------------|
| `q` | Current value of the coordinate |
| `qDot` | Rate of change of the coordinate (not available for indirect method) |
| `qDotDot` | Rate of change of velocity (not available for indirect method) |
| `qHatT` | Unit vector (tuple) in the in-frame representing translation direction from incrementing the coordinate |
| `qHatR` | Unit vector (tuple) in the in-frame representing rotation axis from incrementing the coordinate |
| `F` | Connection force vector (tuple) with respect to in-frame axes |
| `M` | Connection moment vector (tuple) with respect to in-frame axes |

The release condition is only evaluated after the dynamic simulation has started; the out-frame is never released during statics. If both a release stage and a release condition are specified, the out-frame releases as soon as the first of the two criteria is satisfied.

Example -- release when connection force exceeds 1000 force units:
```python
from numpy.linalg import norm
releaseCondition = norm(F) > 1000
```

#### Coordinate singularities

Certain coordinate choices can lead to numerical instability at degeneracy points. For example, spherical polar coordinates become singular when $r \rightarrow 0$ (the in-frame and out-frame are coincident). Rotation vectors become singular when the magnitude approaches $2\pi$. Cartesian constraints use internal chart-switching logic to avoid this, but curvilinear constraints permit only a single set of coordinates. Quaternions provide a singularity-free representation of rigid body rotations (a 2:1 mapping onto SO(3)) but are far from intuitive to define and use.

Piecewise surfaces should be $C^2$ differentiable (first and second derivatives equal on either side of boundaries) to avoid discontinuities in physical velocities and accelerations.

### Imposed Motion

| Name | Type | Description | Required | Default |
|------|------|-------------|----------|---------|
| Model type | choice | **Time history** or **Externally calculated** | Yes | Time history |
| Imposed motion consistent with solver | checkbox | Whether OrcaFlex modifies imposed velocity/acceleration to be consistent with the implicit integration scheme (direct method only) | No | -- |
| Time history data | table | Translational ($x$, $y$, $z$) and rotational ($Rx$, $Ry$, $Rz$) displacement vs. time, relative to in-frame | Conditional | -- |
| Ramping mode | choice | **Full** or **Partial** | Yes | -- |
| Initial value | real | Initial displacement value; required for partial ramping mode | Conditional | 0 |

#### Imposed motion consistent with solver

Available only for constraints solved with the direct method. For the indirect method, combined imposed motion is automatically consistent with the solver by construction.

#### Ramping modes

**Full ramping**: The displacement $P$ at time $t$ is $P(t) = R \, p(t)$, where $R$ is the ramping factor and $p(t)$ is the interpolated time history. Since $R=0$ at the start of simulation, $P$ starts at zero. Displacement, velocity, and acceleration all ramp smoothly from zero during the build-up. This is usually appropriate when the time history oscillates about zero or starts near zero.

**Partial ramping**: $P(t) = p(t) + (1-R)(p\urm{i} - p(t_0))$, where $p\urm{i}$ is the specified initial value. This ramps away only the *discrepancy* between the time history data and the initial value. If $p\urm{i} = p(t_0)$, no ramping occurs. Partial ramping is more effective when time history data are not close to zero, but can introduce a velocity discontinuity between statics and dynamics.

> **Note:** An alternative strategy for time history data not close to zero is to shift the data so they oscillate about zero and offset the constraint position correspondingly, then use full ramping.

#### Externally calculated imposed motion

The out-frame motion is computed programmatically by an external function. Initial displacement ($x$, $y$, $z$, $R\urm{x}$, $R\urm{y}$, $R\urm{z}$) specifies the static state. The external function returns a `TExternallyCalculatedImposedMotionStructValue` struct (see OrcFxAPI documentation) containing position, orientation, velocity, angular velocity, acceleration, and angular acceleration. If "imposed motion consistent with solver" is checked with implicit integration, only position and orientation values are required; velocity and acceleration values are ignored and determined by the solver.

### Applied Loads

Multiple applied loads can be defined on the out-frame, specified with respect to either global axes or local out-frame axes. Each applied load is defined by:

- **Point of application**: relative to the out-frame origin.
- **Components**: each may be constant, vary with simulation time (via tabular variable data or a Python applied load), or be given by an external function.

An applied load acts as if its point of application were rigidly attached to the out-frame. Applied loads still have effect even after the out-frame has been released. Applied loads are available even for free constraints.

### Stiffness and Damping

Stiffness represents translational and rotational springs resisting out-frame displacement relative to the in-frame. Damping represents translational and rotational dampers resisting relative velocity. Three specification methods are available:

| Method | Description |
|--------|-------------|
| **Coefficients** | Translational and rotational stiffness and damping coefficients, linear or nonlinear. Model is analogous to an OrcaFlex spring-damper link. Isotropic (same in all directions). |
| **Matrices** | Full 6x6 linear stiffness ($K$) and damping ($C$) matrices. Allows coupled stiffness and damping between all DOFs. |
| **Python** | Bespoke mathematical formulae in a Python script. Loads can be general functions of relative position, velocity, and simulation time. |

For the **matrices** method, the 6x6 matrices are decomposed into four 3x3 blocks. The top-left block couples translational force to translational displacement, top-right couples translational force to rotational displacement, bottom-left couples rotational moment to translational displacement, and bottom-right couples rotational moment to rotational displacement. Stiffness and damping forces are computed as:

$$\vec{F}_\textrm{stiffness} = -K_\textrm{top-left} \, \vec{p} - K_\textrm{top-right} \vec{R}$$
$$\vec{M}_\textrm{stiffness} = -K_\textrm{bottom-left} \, \vec{p} - K_\textrm{bottom-right} \vec{R}$$
$$\vec{F}_\textrm{damping} = -C_\textrm{top-left} \, \dot{\vec{p}} - C_\textrm{top-right} \vec{\omega}$$
$$\vec{M}_\textrm{damping} = -C_\textrm{bottom-left} \, \dot{\vec{p}} - C_\textrm{bottom-right} \vec{\omega}$$

Loads act on the out-frame and induce equal and opposite reactions on the in-frame, ensuring the total internal stiffness and damping load is always zero.

For the **Python** method, outputs are force `F` and moment `M` applied to the out-frame, with inputs including position `p`, rotation `R`, velocity `v`, angular velocity `w`, simulation time `t`, and derived magnitudes (`pMag`, `RMag`, `vMag`, `wMag`).

#### Nonlinear stiffness and damping

- **Nonlinear translational stiffness**: For a Cartesian constraint with one free DOF, data are *double-sided* (positive and negative displacement). For multiple free DOFs or curvilinear constraints, data must be *single-sided* (positive displacement only) because a sign cannot be unambiguously assigned.
- **Nonlinear rotational stiffness**: Always single-sided for multiple free rotational DOFs.
- **Nonlinear translational damping**: *Double-sided* (positive and negative velocity). Damping resists the rate of change of the *magnitude* of displacement, acting along the line between the two frames -- motions perpendicular to this line are undamped. This is consistent with the spring-damper link model.
- **Nonlinear rotational damping**: *Single-sided* (positive angular velocity only). Damping moment opposes instantaneous angular velocity.

#### Hysteretic stiffness

Nonlinear stiffness data can optionally be treated as **hysteretic** (analogous to line hysteretic bending). The independent variable is displacement or angular displacement; the dependent variable is stiffness force or moment. Hysteretic data must always be *single-sided*. The hysteretic rotational stiffness model is strictly valid only for small angular displacements; values greater than approximately 30 degrees should be treated with caution.

#### Rotational winding

Available only for **directly solved Cartesian constraints with a single free rotational DOF**. When enabled, the rotation angle $\theta$ between the out-frame and in-frame is treated as unbounded (e.g. $\theta = 720$ degrees, $1080$ degrees, etc.). When disabled, $\theta$ is confined to $-180^\circ < \theta \leq 180^\circ$. Winding is **not** permitted for indirect constraints, non-Cartesian constraints, or when there is more than one free rotational DOF.

#### Values at zero

Stiffness and damping data should usually specify zero load at zero displacement (stiffness) and zero relative velocity (damping). The sole exception is Cartesian constraints with at most one translational DOF and one rotational DOF, for which a non-zero stiffness force at zero displacement is unambiguous. Damping force must always be zero at zero relative velocity in all cases, without exception.

#### Non-isotropic stiffness via chaining

Non-isotropic models can be constructed by connecting multiple constraint objects in a chain, each with different stiffness/damping data and different free DOFs. For example, the first constraint could specify a translational stiffness of 1 kN/m with the $x$ DOF free, and the second a translational stiffness of 2 kN/m with the $y$ DOF free.

### Free Constraints

A free constraint is created by setting the in-frame connection data to **free**. It always has exactly six free DOFs (the in-frame's translational and rotational state). The out-frame has no free DOFs of its own and remains coincident with the in-frame at all times.

Free constraints are designed as convenient frames of reference where physical properties are provided by connected objects. An example use is as a vertex in a truss structure composed of structural members modelled as rigid lines, with several line ends connected to the constraint embodying the free DOFs at the meeting point.

Much of the constraint data form is not relevant for free constraints. Applied loads are a notable exception.

> **Note:** The name "free constraint" is an oxymoron, but it conforms naturally to OrcaFlex nomenclature due to the organic evolution of constraints over an extended time period.

### Characteristic Scales

Characteristic scales (characteristic length and characteristic force) directly affect the convergence criteria of the iterative solvers. They do not appear on the constraint data form but can be found on the all objects data form. Prior to version 11.1 these appeared on the constraint data form itself; they were moved because all objects with free DOFs now have associated characteristic scales.

### Drawing

Drawing configuration controls visualisation in the 3D view:

- **In-frame / out-frame**: Whether each frame is drawn, pen selection, and whether axis labels are shown.
- **Axis label colours**: Different colours for free, fixed, and imposed DOFs.
- **Hide after out-frame release** (calculated constraints): When checked, the constraint is hidden if the out-frame has been released.
- **Mapping** (curvilinear constraints): Whether the mapping curve/surface is drawn; only the translational part is drawn, and only if the number of translational DOFs is 1 (curve) or 2 (surface).
- **Coordinate drawing data** (curvilinear constraints): Per-coordinate extent control with from ($q_0$), to ($q_1$), step ($\delta q$), and grid size ($\Delta q$) parameters. For 1D motion, a curve parametrised by coordinate $q$ is rendered as straight-line sections between $q_0$ and $q_1$ with section length $\delta q$. For 2D motion, intersecting gridlines are drawn.

## Solution Methods

The constrained relative motion between the in-frame and the out-frame can be computed in two mathematically distinct ways.

### Direct Solution Method

The direct method enforces constraint equations explicitly via coordinate mappings. The position and orientation of the out-frame are expressed directly in terms of the in-frame plus generalised auxiliary coordinates that automatically satisfy the constraint equations at all points in the solution space.

**Advantages:**
- Constraint equations satisfied exactly (up to machine precision); more robust.
- Compatible with explicit time domain integration and modal analysis.
- Can account for rotational winding.

**Disadvantages:**
- Can be slow when many constraints are chained together (widespread Jacobian couplings).
- Double-sided connections are not possible.

### Indirect Solution Method

The indirect method solves constraint equations implicitly by introducing Lagrange multipliers (non-dynamical degrees of freedom closely related to constraint forces). OrcaFlex solves this larger system to recover the physical solution.

**Advantages:**
- Generally more computationally efficient, especially for chained constraints.
- Enables double-sided connections.

**Disadvantages:**
- Constraint equations are satisfied only up to solver tolerance; small fluctuations about fixed values may appear.
- More prone to convergence problems.
- Indeterminate systems (redundant degrees of freedom) are more common; may require a Jacobian perturbation factor to resolve singular Jacobians.
- Incompatible with explicit time domain integration and modal analysis.
- Cannot account for rotational winding.

The direct and indirect methods are mathematically equivalent descriptions of the same physical system, but will only match precisely in the limit of small time steps and tight tolerances.

### Double-Sided Connections

Available only with the indirect solution method. The constraint's in-frame connects to one object and the out-frame independently connects to another. In reset state, the out-frame position is determined by its connection data, *not* by the constraint's internal relationship with the in-frame. The constraint equations are only enforced once the analysis begins.

The default out-frame connection is **free** (six free DOFs), allowing the solver to place the out-frame anywhere to satisfy the in-frame/out-frame relationship.

The main utility of double-sided connections is to circumvent circular connection dependency loops. For example, connecting Buoy1 to Buoy2, Buoy2 to Buoy3, then Buoy3 back to Buoy1 is not directly permitted; a double-sided constraint can close the loop.

### Determinate, Indeterminate, and Overdetermined Systems

- **Determinate**: Unique solution exists. Analysis converges normally.
- **Indeterminate (underdetermined)**: More free coordinates than physical DOFs. Multiple solutions exist; Jacobian may be singular. Often resolvable with a small Jacobian perturbation factor.
- **Overdetermined**: Incompatible constraints (e.g. out-frame connected to a fixed position while all six internal DOFs are fixed at zero). Insoluble; analysis fails to converge.

Identifying redundant DOFs in an OrcaFlex model can be extremely difficult and is not readily amenable to automation.

## Relationships

Constraints serve as connection intermediaries between objects in the OrcaFlex model:

- **Contains**: A constraint contains two coordinate frames (in-frame and out-frame). The out-frame carries child objects rigidly attached to it.
- **Connects to parent objects**: The in-frame can be connected to any object that supports connections, including [[Line.md|Line]], [[Vessel.md|Vessel]], [[6DBuoy.md|6DBuoy]], [[3DBuoy.md|3DBuoy]], [[Shape.md|Shape]], [[Turbine.md|Turbine]], or another constraint (for chaining).
- **Connects to child objects**: Any object type can be connected as a child of the constraint's out-frame.
- **Double-sided**: With indirect solution method, the out-frame can independently connect to a second parent object.
- **Analogous to [[Link.md|Link]]**: The coefficients stiffness/damping model is analogous to an OrcaFlex spring-damper link connecting the in-frame to the out-frame. However, links model flexible connections along a single axis between two points, whereas constraints model general six-DOF connections between coordinate frames.
- **Replaces negligible 6D buoys**: Historically, negligible 6D buoys were used as frames of reference for connecting objects. Free constraints provide a conceptually cleaner alternative.

## Results

Results are organised into four groups. Lower-case letters ($x$, $y$, $z$) denote components in local axes directions $\Lxyz$; upper-case ($X$, $Y$, $Z$) denote global axes $\GXYZ$. Translational results are reported for a user-defined point $\vec{p}$ relative to the in-frame or out-frame.

### Relative Motion Results
Results describing motion of the out-frame relative to the in-frame:
- **Displacement**, $x$, $y$, $z$: position of out-frame relative to in-frame axes.
- **Angular displacement**, $Rx$, $Ry$, $Rz$: rotation vector components (magnitude is rotation angle, direction is rotation axis) with respect to in-frame axes.
- **Velocity**, $x$/$y$/$z$ velocity: relative velocity magnitude and components with respect to in-frame.
- **Angular velocity**, $x$/$y$/$z$ angular velocity: relative angular velocity with respect to out-frame axes.
- **Acceleration**, $x$/$y$/$z$ acceleration: relative acceleration magnitude and components with respect to in-frame.
- **Angular acceleration**, $x$/$y$/$z$ angular acceleration: relative angular acceleration with respect to out-frame axes.

### In-Frame Results
Position, orientation, velocity, acceleration, and connection loads of the in-frame (both global and local components). Connection loads include structural inertia and added inertia contributions.

### Out-Frame Results
Position, orientation, velocity, acceleration, and connection loads of the out-frame. The out-frame connection load results represent the load between the in-frame and the out-frame, even for double-sided connections.

> **Note:** For double-sided connections where you need the load between the out-frame and its independent parent, connect the out-frame to a dummy constraint (no DOFs of its own, no offset), then connect that dummy constraint to the parent. The dummy constraint will report exactly the required connection loads.

### Curvilinear Coordinate Results
Each user-defined free coordinate $q$ has its own results: $q$ value, $q$ velocity, and $q$ acceleration. Velocity and acceleration results are not available for constraints solved via the indirect solution method.

## Gotchas & Notes

### Solution Method Convergence
- The **indirect method** can produce small fluctuations about fixed DOF values (governed by solver tolerance), whereas the **direct method** enforces fixed DOFs exactly.
- Indirectly solved constraints are more prone to convergence failures, especially in models with double-sided connections.
- A non-zero **Jacobian perturbation factor** may be needed to resolve singular Jacobians in indeterminate systems, but this indicates connection load ambiguities (see below).

### Double-Sided Connection Pitfalls
- It is possible to specify out-frame connection data incompatible with the in-frame/out-frame relationship (overdetermined system). Such models are insoluble and will fail to converge.
- Connecting a constraint's out-frame to a line **without torsion enabled** can cause singularity problems. OrcaFlex will issue a warning recommending torsion be turned on.
- Indeterminate systems from double-sided connections can make connection load interpretation ambiguous. Only certain linear combinations of connection loads may be physically meaningful.

### Connection Load Ambiguity
When a model requires a non-zero Jacobian perturbation factor to run, the connection load equations have multiple solutions. The path taken by the solver through coordinate space determines which solution is found. Connection loads are potentially ambiguous wherever two subsystems are joined by two or more connections such that removing one would not affect a component of the motion.

For sea fastening applications (e.g. a shipping container tethered to a vessel deck at multiple points), use double-sided constraints with all internal DOFs **free** and apply **soft** stiffness to allow each connection point to strain independently. This enables extraction of exact individual connection loads.

### Curvilinear Coordinate Behaviour
- **Rayleigh damping incompatibility**: Time-dependent curvilinear constraints are not fully compatible with Rayleigh damping on connected lines.
- **Coordinate singularities**: Spherical coordinates become singular at $r \rightarrow 0$. Rotation vectors become singular near $2\pi$. Quaternions are singularity-free but non-intuitive.
- **C^2 differentiability**: Piecewise constraint surfaces should have continuous first and second derivatives at boundaries to avoid velocity/acceleration discontinuities.
- **Release condition timing**: The release condition is only evaluated after dynamics starts; the out-frame never releases during statics.
- **Rotational mappings**: Mapping expressions for $Rx$, $Ry$, $Rz$ are expected in **radians**, not degrees -- this differs from Cartesian constraint conventions.

### DOF Conventions
- Translational DOFs ($x$, $y$, $z$) are defined with respect to the in-frame axes.
- Rotational DOFs ($Rx$, $Ry$, $Rz$) are components of a rotation vector: the magnitude is the rotation angle (radians), the direction is the rotation axis.
- In results, lower-case ($x$, $y$, $z$) denotes local axes; upper-case ($X$, $Y$, $Z$) denotes global axes.
- Angular velocity and angular acceleration results are reported with respect to **out-frame** axes, not in-frame axes.

### Imposed Motion Ramping
- **Full ramping** starts displacement from zero and ramps smoothly; appropriate when time history oscillates about zero.
- **Partial ramping** can introduce velocity discontinuities between statics and dynamics even when initial value matches the time history at $t_0$.
- An alternative to partial ramping is to shift the time history data and offset the constraint position accordingly, then use full ramping.

### Stiffness and Damping
- Nonlinear stiffness for curvilinear constraints must always be single-sided.
- Hysteretic rotational stiffness is valid only for small angular displacements (caution above ~30 degrees).
- Rotational winding is only available for directly solved Cartesian constraints with a single free rotational DOF.
- Translational damping resists the rate of change of displacement *magnitude*, not instantaneous velocity; perpendicular motions are undamped.

### Massless Constraint Singularity
If a constraint has no children other than other constraint objects, its dynamic equations become singular and all free DOFs are ignored. The out-frame is assumed rigidly attached to the in-frame at the position it was in when the last child was released.

### Version Notes
- Prior to version 11.1, characteristic scales appeared on the constraint data form. They are now on the all objects data form.

## See Also

- [[Line.md|Line]] -- flexible line object; commonly constrained at ends or intermediate points
- [[Vessel.md|Vessel]] -- floating vessel; constraints model vessel connections, hinges, and sea fastening
- [[6DBuoy.md|6DBuoy]] -- six-degree-of-freedom buoy; constraints supersede negligible 6D buoys as reference frames
- [[Link.md|Link]] -- spring-damper link; coefficients stiffness/damping model is directly analogous
- [[3DBuoy.md|3DBuoy]] -- three-degree-of-freedom buoy; solution method worked examples use 3D buoys
- [[LineType.md|LineType]] -- line type definition including torsion properties relevant to constraint connectivity
- [[../source-summaries/Constraints,Solutionmethod.md|Constraints: Solution method]] -- detailed worked examples of direct vs. indirect, determinate/indeterminate/overdetermined systems
- [[../source-summaries/Constraints,Curvilinearcoordinates.md|Constraints: Curvilinear coordinates]] -- full curvilinear coordinate reference
- [[../source-summaries/Constraints,Stiffnessanddamping.md|Constraints: Stiffness and damping]] -- full stiffness and damping reference
