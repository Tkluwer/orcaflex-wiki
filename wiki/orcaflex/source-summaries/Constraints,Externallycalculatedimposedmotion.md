---
title: "Constraints: Externally calculated imposed motion"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Constraints,Externallycalculatedimposedmotion.htm"
toc_path: "Modelling, data and results|Constraints"
source_hash: "22f900ce12b0c4080072f345b316741c5fa0f6d5.html"
topics: [constraints, imposed-motion, external-function, externally-calculated, initial-values, OrcFxAPI]
entities_referenced: [Constraint]
concepts_referenced: [externally-calculated-imposed-motion, external-function, initial-displacement, rotation-vector, TExternallyCalculatedImposedMotionStructValue, implicit-integration, consistent-with-solver]
related_pages: ["Constraints,Imposedmotion.md", "Constraints,Curvilinearexamples.md", "Externalfunctions.md", "Dynamicanalysis,Timedomainsolution.md"]
last_ingested: "2026-05-05"
---
# Constraints: Externally calculated imposed motion

## Summary

This page describes the externally calculated imposed motion option for constraints, where the out-frame's motion relative to the in-frame is computed programmatically by an external function. The initial displacement (translational and rotational) is specified for the static state. Unlike standard external functions, this one returns multiple values per call: position, orientation, velocity, angular velocity, acceleration, and angular acceleration, encapsulated in a `TExternallyCalculatedImposedMotionStructValue` struct. When using the implicit integration scheme with "imposed motion consistent with solver," only position and orientation are needed.

## Key Content

### Overview

Externally calculated imposed motion enables the motion of the out-frame, relative to the in-frame, to be calculated programmatically by an external function. Typically the calculation will be based on values of variables which change as the simulation proceeds -- if not, it may be preferable to use time history data or a curvilinear constraint to impose an entirely pre-calculated motion.

### Initial value

When using externally calculated imposed motion, the initial value specifies the initial displacement of the out-frame relative to the in-frame. This displacement is used in the static state.

1. The $x,y,z$ values define the initial translational displacement of the out-frame relative to and with respect to the in-frame.
2. The $R\urm{x},R\urm{y},R\urm{z}$ values define the initial rotational displacement of the out-frame relative to the in-frame. They are the components of a vector, with respect to the in-frame, that define the rotation from the in-frame to the out-frame. The rotation is through an angle, measured in radians, equal to the magnitude of the vector and is about the direction of the vector.

Unlike most standard external functions, the externally calculated imposed motion external function returns multiple values per call: position, orientation, velocity, angular velocity, acceleration and angular acceleration. These values are returned in a `TExternallyCalculatedImposedMotionStructValue` struct, documented in full in the OrcFxAPI documentation.

> **Note:** If the imposed motion consistent with solver option is checked (implicit integration scheme only), then only the position and orientation values are needed. The returned velocity, angular velocity, acceleration and angular acceleration values will be ignored, and instead will be determined by the solver.

## Cross-References

- [[Constraints,Imposedmotion.md|Constraints: Imposed motion]] -- time history imposed motion option
- [[Constraints,Curvilinearexamples.md|Constraints: Curvilinear examples]] -- curvilinear alternative for prescribed motion
- [[Externalfunctions.md|External functions]] -- external function system overview
- [[Dynamicanalysis,Timedomainsolution.md|Time domain solution]] -- implicit integration and imposed motion consistency
- OrcFxAPI documentation -- `TExternallyCalculatedImposedMotionStructValue` struct reference
