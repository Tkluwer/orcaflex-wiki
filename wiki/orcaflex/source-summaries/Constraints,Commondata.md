---
title: "Constraints: Common data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Constraints,Commondata.htm"
toc_path: "Modelling, data and results|Constraints"
source_hash: "bfbb9b2b9f18817a0d009b8faa249182abf7aeb2.html"
topics: [constraints, common-data, connection, constraint-type, solution-method, double-sided-connection, in-frame, out-frame]
entities_referenced: ["Constraint"]
concepts_referenced: ["constraint-name", "in-frame-connection", "in-frame-initial-position", "in-frame-initial-orientation", "azimuth", "declination", "gamma", "constraint-type", "calculated-dofs", "imposed-motion", "solution-method", "direct-solution", "indirect-solution", "double-sided-connection", "out-frame-connection", "out-frame-initial-position", "out-frame-initial-orientation", "connection-coordinates", "connection-axes"]
related_pages: ["Constraints.md", "Constraints,Solutionmethod.md", "Constraints,CalculatedDOFs.md", "Objectconnections.md", "Themodel.md"]
last_ingested: "2026-05-05"
---
# Constraints: Common data

## Summary
This page defines the common data shared by all constraint types in OrcaFlex. It covers naming, in-frame connection type and initial position/orientation, constraint type (calculated DOFs or imposed motion), solution method (direct or indirect), and the double-sided connection feature that allows the out-frame to be independently connected. The orientation uses an azimuth-declination-gamma Euler angle sequence.

## Key Content

### Name

Used to refer to the constraint.

### In-frame connection

A constraint's in-frame can be **free**, **fixed**, **anchored** or connected to another object.

### In-frame initial position

Defines the position of the constraint in-frame in terms of the connection coordinates $x$, $y$ and $z$.

### In-frame initial orientation

The azimuth, declination and gamma angles, $\phi, \theta, \gamma$, that define the orientation, $\Ixyz$, of the constraint in-frame relative to the connection axes, $\Cxyz$. These angles specify the orientation of the in-frame as follows:

1. Start with $\Ixyz$ aligned with $\Cxyz$.

2. Then rotate $\Ixyz$ by an angle $\phi$ about $I\urm{z}$ ($= C\urm{z}$ at this point).

3. Now rotate by an angle $\theta$ about the resulting $I\urm{y}$ direction.

4. Finally rotate by an angle $\gamma$ about the resulting (and final) $I\urm{z}$ direction.

In all these rotations, a positive angle means rotation clockwise about the positive direction along the axis of rotation, and a negative angle means anti-clockwise.

Three-dimensional rotations are notoriously difficult to describe and visualise. When setting the azimuth, declination and gamma, it is best to check that the resulting $\Ixyz$ directions are correct by drawing the local axes on the 3D view.

### Constraint type

Either calculated DOFs or imposed motion.

### Solution method

Either direct or indirect.

### Double-sided connection

If the solution method is indirect, then the constraint's out-frame can be independently connected to another object. Such a constraint is said to have a double-sided connection.

> **Note:** If the constraint has a double-sided connection, then its connection data (detailed below) determines where the out-frame will be when the model is in reset state. This is independent of the position of the in-frame. OrcaFlex does not attempt to enforce the usual relationship between the in-frame and the out-frame (e.g. any **fixed** internal degrees of freedom for a Cartesian constraint) until the analysis begins. It is possible to specify out-frame connection data that is incompatible with the defined relationship between the in-frame and the out-frame; such models are insoluble and will fail to converge. It is important to be aware of such potential pitfalls when building models with constraints that have double-sided connections.

### Out-frame connection

If a constraint has a double-sided connection, then its out-frame can independently be **free**, **fixed**, **anchored** or connected to another object.

> **Note:** The out-frame connection applies in addition to the usual relationship between the in-frame and the out-frame. For instance, a **free** out-frame ostensibly has six free degrees of freedom; however, OrcaFlex may eliminate some or all of these (once the analysis is underway) in order to enforce the stated conditions between the in-frame and the out-frame (such as a particular internal degree of freedom, e.g. $x$, being **fixed** on the degrees of freedom page).

### Out-frame initial position

Defines the position of the constraint out-frame in terms of the connection coordinates $x$, $y$ and $z$. These data are only available if the constraint has a double-sided connection.

### Out-frame initial orientation

The azimuth, declination and gamma angles, $\phi, \theta, \gamma$, that define the orientation, $\Ixyz$, of the constraint out-frame relative to the connection axes, $\Cxyz$. These angles have the same meaning as their in-frame equivalents and are only available if the constraint has a double-sided connection.

## Cross-References

- [[Constraints.md|Constraints]] -- parent constraint topic
- [[Constraints,Solutionmethod.md|Solution method]] -- direct and indirect solution methods, double-sided connections, modelling considerations
- [[Constraints,CalculatedDOFs.md|Calculated DOFs]] -- degrees of freedom page for constraints
- [[Objectconnections.md|Object connections]] -- connection coordinates and connection axes
- [[Themodel.md|The model]] -- name referencing
