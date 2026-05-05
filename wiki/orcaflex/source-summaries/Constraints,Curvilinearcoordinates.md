---
title: "Constraints: Curvilinear coordinates"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Constraints,Curvilinearcoordinates.htm"
toc_path: "Modelling, data and results|Constraints"
source_hash: "dadd313fe0d601af49c4da8617b322407ae6055f.html"
topics: [constraints, curvilinear-coordinates, free-coordinates, mappings, SymPy, Python, release-condition, parametric-equations]
entities_referenced: [Constraint]
concepts_referenced: [curvilinear-constraint, free-coordinates, coordinate-mapping, parametric-equations, SymPy, release-condition, connection-force, connection-moment, coordinate-singularity, out-frame-release, reserved-symbols, ramping-factor]
related_pages: ["Constraints.md", "Constraints,CalculatedDOFs.md", "Constraints,Curvilinearexamples.md", "Constraints,Solutionmethod.md", "Constraints,Commondata.md"]
last_ingested: "2026-05-05"
---
# Constraints: Curvilinear coordinates

## Summary

Curvilinear constraints allow a wide class of generalised constraint problems to be modelled in OrcaFlex, including restricting out-frame motion to arbitrary curves and surfaces, mixed calculated and imposed motion, and dynamic release based on user-specified criteria. Users define free coordinates and mappings (via Python/SymPy expressions) that relate these coordinates to the six basic constraint DOFs (x, y, z, Rx, Ry, Rz). The feature requires both Python and the SymPy module to be installed. A release condition can also be specified using a Python boolean expression to dynamically free the out-frame.

## Key Content

### Overview

Curvilinear constraints allow a wide class of generalised constraint problems to be modelled in OrcaFlex, such as restricting the motion of the out-frame to lie on an arbitrary curve or surface, mixed calculated and imposed motion, and dynamic release of the out-frame based upon user-specified criteria.

> **Note:** It is necessary to have both Python and the Python SymPy module installed in order to use curvilinear constraints. See Python Interface: Installation for more information on installing Python, and on the embedded Python distribution that can be automatically installed as part of the OrcaFlex installation process.

The utility of curvilinear constraints comes from the ability to define a bespoke set of coordinates in which to model the motion of the out-frame relative to the in-frame. The number of user-specified coordinates corresponds to the number of degrees of freedom in which motion of the out-frame is possible: one user-specified coordinate corresponds to motion along a curve, two to motion on a surface, etc.

The six basic degrees of freedom of the constraint are $x$, $y$, $z$, $Rx$, $Ry$ and $Rz$. These are defined in the same way as for a simple Cartesian constraint: $x$, $y$ and $z$ are the translational coordinates of the out-frame origin relative to and with respect to the axes of the in-frame; $Rx$, $Ry$ and $Rz$ are the components of a rotation vector, again expressed relative to and with respect to the axes of the in-frame. The magnitude of this rotation vector is the angle of rotation necessary to rotate the in-frame to the out-frame; its direction gives the axis of rotation.

### Examples of mappings

As an example, constraining the out-frame to the straight line $X{=}Z$ could be done via a Cartesian constraint with declination of 45 degrees. Using a curvilinear constraint, a single free coordinate $q$ could instead define the mappings $x=q$ and $z=q$. Similarly, $z=5x$ can be implemented by defining $x$ as a free coordinate and specifying $z=5x$ in the mapping.

For a parabola $z=x^2$: define $x$ as the free coordinate and specify $z=x^2$.

For a two-dimensional surface (parabolic well in polar coordinates) with free coordinates $r$ and $\phi$: $x=r \cos \phi$, $y=r \sin \phi$, $z=r^2$.

With additional free rotational coordinates, the same translational mapping can be combined with free rotational motion.

### Free coordinates

Free coordinates are defined, one per row, in a table. The following data are associated with each free coordinate:

1. **Name** is used to refer to the coordinate in mappings or when viewing results. It may be a new coordinate, or one of the basic DOFs, $x$, $y$, $z$, $Rx$, $Ry$ and $Rz$. Some reserved names may not be used, such as $t$ which is reserved for simulation time.
2. **Initial value** is the value of the coordinate when the model is in reset state. It is used to determine the position of the out-frame at the start of the first iteration of the static analysis. Often, this can be left at the default of zero, but there are situations where static convergence can only be achieved if the initial value is specified appropriately. The use calculated positions menu item can be used to capture this value after a successful statics analysis. If the constraint has a double-sided connection, then the out-frame's reset position is instead determined by its initial position and orientation data. In this case, the initial value is only used to influence convergence.
3. **Characteristic value** and **characteristic load** are used analogously to a model object's characteristic scales, as a measure of convergence during a solve. A value of ~ instructs OrcaFlex to determine, if possible, the characteristic value/load associated with that coordinate from the properties of any other objects that are coupled to the constraint during the analysis.

### Out-frame release stage

In the same way as for Cartesian constraints, the out-frame can be released from the in-frame at the start of any stage of the simulation, such that all of its six DOFs become free.

### Mapping

The mapping between the free coordinates and the six basic DOFs ($x$, $y$, $z$, $Rx$, $Ry$ and $Rz$) is defined via a series of Python commands entered as free-form text. It is essential that all six basic DOFs are defined on the coordinates page, either as free coordinates or as a mapping. The default mapping is:

```
x = 0
y = 0
z = 0
Rx = 0
Ry = 0
Rz = 0
```

which means that no DOFs are free: the in-frame and the out-frame are rigidly connected and, since all the values are zero, coincident.

The earlier example of $z=5x$ can be implemented by defining a free coordinate $q$ and the mapping:
```
x = q
y = 0
z = 5*q
Rx = 0
Ry = 0
Rz = 0
```
or define $x$ itself as a free coordinate:
```
y = 0
z = 5*x
Rx = 0
Ry = 0
Rz = 0
```

The parabolic well example with free coordinates $r$ and $\phi$:
```
x = r*cos(phi)
y = r*sin(phi)
z = r**2
Rx = 0
Ry = 0
Rz = 0
```

As you edit the mappings, OrcaFlex will try to evaluate them dynamically. Text in the bottom-left corner of the coordinates page indicates whether or not the current mapping text is valid.

Many common mathematical functions are available to mappings, including $\sin$, $\cos$, $\tan$ and $\exp$. These functions are defined within SymPy and act *symbolically*, rather than numerically. Some common constants, such as `pi`, are also pre-defined. A list of functions available via SymPy is available on the SymPy help pages.

### Reserved symbols

OrcaFlex also has certain reserved symbols available for use in mappings:

1. `t`, the current simulation time.
2. `t0`, the simulation time at the start of the simulation.
3. `rampStartTime`, the simulation time at which the ramp becomes non-zero.
4. `rampFinishTime`, the simulation time at which the ramp becomes equal to one.
5. `ramp`, the current value of the ramping factor.
6. `rampDot`, the first time derivative of the ramping factor.
7. `rampDotDot`, the second time derivative of the ramping factor.
8. `intRamp`, the time integral of the ramping factor.

Further examples of mappings, illustrating the use of mathematical functions and time-varying quantities, can be found on the curvilinear constraints examples page.

### Out-frame release condition

As well as the ability to release the out-frame from the in-frame based on the simulation stage, you can also arrange that the out-frame is released if a user-defined condition is satisfied. This condition is specified using a free-form Python script, which sets a Python boolean variable named `releaseCondition`. For example:

```
releaseCondition = x > 10
```

will release the out-frame if and when the $x$ coordinate becomes greater than 10. Unlike mappings, the release condition is evaluated numerically, *not* symbolically, so it is necessary to import modules such as NumPy to gain access to common mathematical operators. Several pre-defined variables can be accessed in the release condition script:

1. `q`, the current value of the coordinate.
2. `qDot`, the current value of the rate of change of the coordinate (not available for indirect solution method).
3. `qDotDot`, the current value of the rate of change of the velocity (not available for indirect solution method).
4. `qHatT`, a unit-vector (tuple), expressed with respect to the axes of the in-frame, representing the direction in which the out-frame will translate if the coordinate is increased by an infinitesimal amount.
5. `qHatR`, a unit-vector (tuple), expressed with respect to the axes of the in-frame, representing the direction about which the out-frame will rotate if the coordinate is increased infinitesimally.
6. `F`, the *connection force*, a vector (tuple) expressed with respect to the axes of the in-frame. This is the force that the in-frame must provide to the out-frame in order to maintain the constraint.
7. `M`, the *connection moment*, a vector (tuple) expressed with respect to the axes of the in-frame.

`t`, `t0` and `ramp`, as available to mappings, are also available to the release condition. Example: release the out-frame once the connection force magnitude exceeds 1000 force units:

```
from numpy.linalg import norm
releaseCondition = norm(F) > 1000
```

This may be useful for modelling the failure of a rigid connection when some maximum tension (or compression) has been exceeded.

## Cross-References

- [[Constraints.md|Constraints]] -- parent constraint topic
- [[Constraints,CalculatedDOFs.md|Constraints: Calculated DOFs]] -- Cartesian constraint and out-frame release
- [[Constraints,Curvilinearexamples.md|Constraints: Curvilinear examples]] -- further mapping and release condition examples
- [[Constraints,Solutionmethod.md|Constraints: Solution method]] -- indirect solution method limitation for release condition variables
- [[Constraints,Commondata.md|Constraints: Common data]] -- in-frame and out-frame position/orientation
- Allobjectsdataform.htm -- characteristic scales
- Modelstates.htm -- reset state
- Modelmenu.htm -- use calculated positions
- Dynamicanalysis,Ramping.htm -- ramping factor details
