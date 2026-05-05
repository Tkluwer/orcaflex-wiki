---
title: "Constraints: Curvilinear examples"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Constraints,Curvilinearexamples.htm"
toc_path: "Modelling, data and results|Constraints"
source_hash: "663a001bbcee16bc974bb30651592699be3736d9.html"
topics: [constraints, curvilinear-coordinates, examples, time-dependent-mappings, imposed-motion-mappings, spherical-polar-coordinates, rotational-coordinates, piecewise-mappings, release-conditions, coordinate-singularities]
entities_referenced: [Constraint]
concepts_referenced: [time-dependent-mapping, imposed-motion-mapping, spherical-polar-coordinates, rotational-coordinates, piecewise-mapping, release-condition, coordinate-singularity, quaternions, Euler-angles, diffeomorphism, Rayleigh-damping, C2-differentiable]
related_pages: ["Constraints,Curvilinearcoordinates.md", "Constraints,CalculatedDOFs.md", "Constraints,Imposedmotion.md", "Constraints,Externallycalculatedimposedmotion.md", "Constraints,Solutionmethod.md"]
last_ingested: "2026-05-05"
---
# Constraints: Curvilinear examples

## Summary

This page provides concrete examples of using curvilinear constraints in OrcaFlex, illustrating time-dependent mappings (travelling wave), imposed motion mappings (prescribed function of time), spherical polar coordinates, rotational coordinates with coordinate singularity considerations, coupled translation and rotation (rolling without slipping), piecewise mappings using SymPy's Piecewise function, and release conditions (out-frame falling off a circular constraint). It highlights important warnings about Rayleigh damping incompatibility and the need for C^2 differentiability in piecewise surfaces.

## Key Content

### Time-dependent mappings

Time-dependent mappings can constrain the motion of the out-frame to curves and surfaces which change shape as the simulation progresses. For instance, with $x$ as a free coordinate and using `t` and `t0`, the following mapping defines a travelling wave with the out-frame constrained to move along its surface:

```python
v = 1 # velocity
y = 0
z = sin(x - v*(t - t0))
Rx = 0
Ry = 0
Rz = 0
```

This wave travels from left to right with constant velocity $v{=}1$.

In statics, all objects have zero velocity (at least for zero starting velocity), so the free coordinates are all given zero velocity at the start of dynamics, when $t=t_0$. This does not, however, avoid discontinuities in the mapped coordinates. In this example, although the initial $x$-velocity, $\dot{x}$, is forced to be zero, the initial $z$-velocity of $\dot{z}=(\dot{x}{-}v) \cos x$ is not, in general, zero.

To avoid discontinuities between statics and dynamics, it is recommended that the ramping factor be used to gradually phase in the time-dependence:

```python
v = 1 # velocity
y = 0
z = sin(x - ramp*v*(t - t0))
Rx = 0
Ry = 0
Rz = 0
```

> **Note:** Time-dependent curvilinear constraints and Rayleigh damping are not fully compatible. This may lead to unrealistic tension results for any connected lines that use Rayleigh damping.

### Imposed motion mappings

Time-dependent mappings can be used to completely impose the motion of the out-frame relative to the in-frame. This can be a more convenient alternative to an imposed motion constraint when the motion is a prescribed function of time. For example, constant angular velocity of 1 rad/s about the $y$-axis:

```python
omega = 1.0 # rad/s
x = 0
y = 0
z = 0
Rx = 0
Ry = omega*t
Rz = 0
```

This would be impossible to achieve exactly with a time-history imposed motion constraint and would require much more work using an externally calculated one.

> **Note:** There is no need to define free coordinates in an imposed motion mapping because the position of the out-frame relative to the in-frame is entirely prescribed.

### Spherical polar coordinates

For translational motion defined in terms of spherical polar coordinates $r$, $\theta$ and $\phi$, with $\theta$ and $\phi$ expressed in degrees:

```python
theta_r = rad(theta)
phi_r = rad(phi)
x = r*cos(theta_r)*sin(phi_r)
y = r*sin(theta_r)*sin(phi_r)
z = r*cos(phi_r)
Rx = 0
Ry = 0
Rz = 0
```

In this case, the out-frame has three translational degrees of freedom, just like a Cartesian constraint with $x$, $y$ and $z$ free. The difference is that OrcaFlex will be solving the equations of motion in a different *coordinate system*, which can sometimes be convenient, either for numerical stability or for the reporting of results. Mathematically, this is known as a *diffeomorphism*. However, not all coordinate systems are equal. Problems may occur if the in-frame and the out-frame are coincident, such that $r\!\rightarrow\!0$. In this limit, changes to the $\theta$ and $\phi$ values lead to vanishingly small changes to values of the $x$, $y$ and $z$ coordinates, which can lead to numerical instability. This limit is an example of a *coordinate singularity*.

### Rotational coordinates

Mappings to the basic $Rx$, $Ry$ and $Rz$ DOFs are expected to be specified in **radians**, not degrees. This differs from the convention used when defining a Cartesian constraint because it is usually more convenient to work in radians when defining mathematical formulae. User-coordinates can be expressed in any dimensions or units, so an angle coordinate could have units of either radians or degrees at the user's discretion.

Further examples of coordinate singularities arise in the parameterisation of rigid body rotations. For Cartesian constraints, the rotation vector defined by $Rx$, $Ry$ and $Rz$ is used. Rotation vectors and Euler angles both suffer from coordinate singularities (for rotation vectors, it is the limit that the magnitude of the rotation vector approaches $2\pi$). For Cartesian constraints, chart switching logic is handled internally within OrcaFlex. For curvilinear constraints, only a single set of coordinates is permitted, so this switching logic cannot be applied and the simulation could potentially encounter numerical difficulties at large angles of rotation.

> **Note:** It **is** possible to define a coordinate system for rigid body rotations that does **not** have a coordinate singularity. These coordinates are known as quaternions and provide a 2:1 mapping onto the space of rigid body rotations, known as SO(3). Whilst the use of quaternions alleviates the necessity to switch between coordinate charts, their definition and use is far from intuitive.

### Coupled translation and rotation

It is possible to couple translational and rotational motion. For instance:

```python
theta = rad(10) # slope angle = 10 degrees
R = 10 # object radius, m
x = l*cos(theta)
y = 0
z = l*sin(theta)
Rx = 0
Ry = l/R
Rz = 0
```

where $l$ is a free coordinate. This could be used to model an object of radius $R$ rolling without slipping down an inclined slope: the out-frame rotates through a full 360 degrees every time the object moves a distance along the slope equal to its circumference $(2 \pi R)$. A similar mapping could be used to model an object constrained to move along a screw thread.

### Piecewise mappings

Constraint surfaces made up of distinct sections can be defined using the SymPy `Piecewise` function:

```python
y = 0
z = Piecewise((10, x < -10), (-x, x < 10), (-10, True))
Rx = 0
Ry = 0
Rz = 0
```

where $x$ is the only free coordinate. This will work best if the defined piecewise curve is everywhere continuous and as smooth as possible, otherwise the motion may not be physically realistic as the out-frame crosses a boundary between two distinct sections. Technically, the curve should be $C^2$ differentiable to avoid any discontinuities in the physical velocities and accelerations. This means that the first and second derivatives should ideally be equal on either side of a boundary between piecewise sections.

### Release conditions example

As an example of a release condition, consider the out-frame sliding along the circumference of a circle in the vertical plane:

```python
R = 10 # circle radius
x = R*sin(theta)
y = 0
z = R*cos(theta)
Rx = 0
Ry = 0
Rz = 0
```

where $\theta$ (`theta`) is the only free coordinate.

With no release condition specified, the out-frame is constrained to lie on the circle for the entire duration of the simulation. In reality, however, the circle can only provide an outwards pushing force; it cannot pull inwards. The out-frame will therefore remain constrained only so long as the component of the connection force in the outward normal direction to the circle is positive. If this is not the case, then the out-frame would be expected to fall off. This leads to the following release condition:

```python
from numpy import cross
releaseCondition = cross(thetaHatT, F)[1] > 0
```

where $\hat{\vec{\theta}}_\mathrm{t}$ (`thetaHatT`) is a unit vector tangential to the circle at the current value of $\theta$.

> **Notes:**
> - The release condition is only evaluated after the dynamic simulation has started; the out-frame will never be released during the statics calculation.
> - You can define that the out-frame is released at the start of a particular stage **and** specify a release condition: the out-frame will release as soon as the first of the two release criteria is satisfied.

## Cross-References

- [[Constraints,Curvilinearcoordinates.md|Constraints: Curvilinear coordinates]] -- main curvilinear coordinates reference
- [[Constraints,CalculatedDOFs.md|Constraints: Calculated DOFs]] -- Cartesian constraint and out-frame release stage
- [[Constraints,Imposedmotion.md|Constraints: Imposed motion]] -- imposed motion constraint type
- [[Constraints,Externallycalculatedimposedmotion.md|Constraints: Externally calculated imposed motion]] -- alternative to imposed mappings
- [[Constraints,Solutionmethod.md|Constraints: Solution method]] -- indirect method limitation for curvilinear velocity results
- Staticanalysis.htm -- statics analysis
- Rayleighdamping.htm -- Rayleigh damping incompatibility note
- Dynamicanalysis,Ramping.htm -- ramping factor
