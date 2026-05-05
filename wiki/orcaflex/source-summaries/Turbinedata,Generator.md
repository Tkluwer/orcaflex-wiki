---
title: "Turbine data: Generator"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbinedata,Generator.htm"
toc_path: "Modelling, data and results|Turbines|Turbine data"
source_hash: "dc33bc4058de013a666df85f036f9098f0b14114.html"
topics: [turbines, generator, control-mode, specified-rotation, specified-torque, gear-ratio, generator-inertia, external-function, ramp]
entities_referenced: [Turbine, Generator]
concepts_referenced: [specified rotation, specified torque, gear ratio, generator inertia, external function, ramping, build-up period, control mode]
related_pages: ["Turbinedata.md", "Turbinedata,Hub.md", "Externalfunctions.md", "Dynamicanalysis.md", "Dynamicanalysis,Timedomainsolution.md"]
last_ingested: "2026-05-05"
---
# Turbine data: Generator

## Summary
This page covers the generator data for wind turbines. The user can choose between two control modes: specified rotation (imposing generator angular velocity, constant or via an external function) or specified torque (applying a moment to the generator shaft, constant or via an external function). Additional data includes gear ratio (which may be negative for opposite rotation directions) and generator inertia. In specified torque mode, the generator shaft rotation becomes a calculated degree of freedom.

## Key Content

### Control mode

Two modes for controlling the generator:

**Specified rotation**: Impose the rotation of the generator about the turbine's $z$-axis, in the direction of the rotation sense, relative to the turbine. This can be done by setting the generator angular velocity either to a constant value or by supplying an external function which calculates the whole rotational motion (generator angle and its first two derivatives).

**Note**: If the **imposed motion consistent with solver** option is checked (implicit integration scheme only), only the generator angle is needed. The returned derivatives will be ignored and determined by the solver instead.

A guide to using external functions to model turbine controllers is available at https://github.com/Orcina-Ltd/turbine-controllers (includes example Python controllers and an example of wrapping a Bladed style control DLL).

In the constant value case, to avoid a discontinuity between the initial rotor angular velocity in the static state and the specified generator angular velocity, the generator shaft rotation is ramped during the build-up period.

**Specified torque**: A moment is applied to the generator shaft, in the direction of the rotation sense. This may be a constant value or calculated by an external function. In this mode, the generator shaft rotation is a calculated degree of freedom of the OrcaFlex model.

**Note**: For anticlockwise rotation sense, the sign convention for generator rotation/torque (positive = anticlockwise about the turbine's $z$-axis) is contrary to the usual OrcaFlex convention.

### Gear ratio

The number of turns the generator shaft makes when the main rotor shaft turns once. If a negative ratio is specified, the generator shaft and main rotor shaft will rotate in opposite directions.

### Inertia

The mass moment of inertia about the generator shaft.

## Cross-References

- [[Turbinedata.md|Turbine data]] -- parent data form
- [[Turbinedata,Hub.md|Hub data]] -- initial rotor angular velocity
- [[Externalfunctions.md|External functions]] -- external function variable data
- [[Dynamicanalysis.md|Dynamic analysis]] -- simulation stages and build-up period
- [[Dynamicanalysis,Timedomainsolution.md|Time domain solution]] -- implicit integration scheme
