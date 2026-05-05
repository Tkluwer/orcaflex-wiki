---
title: "Constraints: Calculated DOFs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Constraints,CalculatedDOFs.htm"
toc_path: "Modelling, data and results|Constraints"
source_hash: "57833b19f282b2141dd16b235f1c19670bcf4666.html"
topics: [constraints, calculated-dofs, degrees-of-freedom, cartesian, curvilinear, applied-loads, out-frame-release, characteristic-scales]
entities_referenced: [Constraint]
concepts_referenced: [cartesian-constraint, curvilinear-constraint, model-type, degrees-of-freedom, free-dof, fixed-dof, initial-value, out-frame-release, applied-loads, characteristic-scales, double-sided-connection, stiffness, damping, in-frame]
related_pages: ["Constraints.md", "Constraints,Commondata.md", "Constraints,Curvilinearcoordinates.md", "Constraints,Stiffnessanddamping.md", "Constraints,Solutionmethod.md"]
last_ingested: "2026-05-05"
---
# Constraints: Calculated DOFs

## Summary

This page documents the calculated DOFs constraint type in OrcaFlex. It covers the model type selection (Cartesian or curvilinear), the degrees of freedom page where individual DOFs are set as free or fixed with initial values, the out-frame release stage feature that disconnects the out-frame from the in-frame at a specified simulation stage, applied loads definition (constant, time-varying, or external function), and characteristic scales for convergence criteria.

## Key Content

### Model type

Calculated DOF constraints can be either **Cartesian** or **curvilinear**. The Cartesian type will be sufficient in the vast majority of modelling applications, but many advanced capabilities become available when using curvilinear constraints, such as the ability to model the motion of the out-frame along arbitrary curves and surfaces, mixed calculated and imposed motion, and dynamic release of the out-frame based upon user-specified criteria.

### Degrees of freedom

Determines which degrees of freedom (DOFs) are calculated. In each case, if **free** is checked then the DOF is calculated, otherwise it is fixed. The translational DOFs are **x**, **y**, **z**, and the rotational DOFs are **Rx**, **Ry**, **Rz**. These degrees of freedom are relative to the in-frame axes.

An **initial value** is required for each free DOF for the initial iteration of the static analysis. Often this can be left at the default of zero, but in some cases static convergence can only be achieved if this value is specified appropriately. The use calculated positions function can be used to capture this value following a successful statics analysis. If the constraint has a double-sided connection, then the initial DOF values are not available because they are superseded by the out-frame's initial position and orientation data.

> **Note:** The degrees of freedom page is only relevant to Cartesian constraints. It is not available when the model type is curvilinear.

### Out-frame release stage

The out-frame can be disconnected from the in-frame at the start of any stage of the simulation, to release it from the in-frame. It will then move completely independently of the in-frame, as if all six of its DOFs are free. Constraint stiffness and damping forces will be ignored, but any applied loads will still have an effect. Any child objects of the constraint will remain connected to the out-frame after it has been released. For no disconnection, set this item to '~'.

> **Note:** If a constraint has no children connected to it, other than other constraint objects, then the dynamic equations associated with its free DOFs become singular because the constraint is effectively a massless object with no physical properties of its own. In this case, all free DOFs are ignored and the out-frame is assumed to remain rigidly attached to the in-frame in the position it was in when the last of its children (ignoring other constraints) was released.

### Applied loads

Multiple applied loads can be defined, with respect to either global axes or local out-frame axes. An applied load is defined by specifying its point of application, relative to the out-frame, and its components. Each component may be constant, vary with simulation time (via a tabular variable data source or a Python applied load) or be given by an external function. An applied load acts as if its point of application were rigidly attached to the out-frame.

### Characteristic scales

For some models it may be desirable to explicitly set a characteristic length and characteristic force for the constraint. These characteristic scales directly affect the convergence criteria of the iterative solvers employed in the analysis. The data does not appear on the constraint data form but can be found on the all objects data form.

> **Note:** These data appeared on the constraint data form prior to version 11.1; however, now that all objects with free degrees of freedom now have associated characteristic scales, the data have been moved to a single location on the all objects data form.

### Stiffness and damping

Constraint stiffness and damping data is explained in a separate topic.

## Cross-References

- [[Constraints.md|Constraints]] -- parent constraint topic
- [[Constraints,Commondata.md|Constraints: Common data]] -- common constraint data including solution method and double-sided connection
- [[Constraints,Curvilinearcoordinates.md|Constraints: Curvilinear coordinates]] -- curvilinear constraint type
- [[Constraints,Stiffnessanddamping.md|Constraints: Stiffness and damping]] -- separate stiffness and damping topic
- [[Constraints,Solutionmethod.md|Constraints: Solution method]] -- direct and indirect methods, double-sided connections
- Allobjectsdataform.htm -- all objects data form for characteristic scales
- Generaldata,Analysis.htm -- analysis stages and release
- Dynamicanalysis.htm -- simulation time origins
- Variabledata.htm -- tabular variable data
- Externalfunctions.htm -- external function variable data
- Modelmenu.htm -- use calculated positions function
