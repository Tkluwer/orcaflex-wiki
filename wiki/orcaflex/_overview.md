---
title: "OrcaFlex Overview"
product: "OrcaFlex"
type: overview
topics: ["orcaflex", "overview", "offshore", "dynamic-analysis", "finite-element"]
child_pages: []
---
# OrcaFlex Overview

## What Is OrcaFlex

OrcaFlex is a software package for **global static and dynamic analysis of offshore systems**. It models the full range of offshore structures — vessels, buoys, risers, mooring lines, pipelines, umbilicals, and turbine blades — using a combination of rigid body dynamics for discrete objects and finite element modelling for line structures.

Version: 11.6c (as of source capture). Copyright Orcina Ltd. 1987-2026.

## What OrcaFlex Models

OrcaFlex can simulate systems that typically include:

- **Vessels** — floating structures with full hydrodynamic properties (RAOs, drift coefficients, added mass, damping)
- **Lines** — risers, moorings, cables, pipelines, umbilicals, hoses, modelled as finite element line structures with bending, axial, and torsional stiffness
- **6D Buoys** — general-purpose rigid bodies with 6 degrees of freedom (spar buoys, lumped buoys, towed fish, wings)
- **3D Buoys** — simpler 3-degree-of-freedom buoyant objects
- **Turbines** — wind turbine models with generator, hub, blades, tower, and BEM aerodynamic calculations
- **Constraints** — mechanical connections between objects with stiffness, damping, and imposed motion
- **Winches, Links, Shapes** — mechanical systems for deployment and connection

Environmental loading includes waves, current, wind, and seabed interaction.

## Analysis Capabilities

| Analysis Type | Description |
|---|---|
| **Static Analysis** | Equilibrium positions under steady loads. Multiple methods: catenary, spline, quick, prescribed, full statics |
| **Dynamic Analysis** | Time domain simulation with wave loading, vessel motions, and line dynamics |
| **Frequency Domain** | Harmonic analysis for regular wave response |
| **Modal Analysis** | Natural frequencies and mode shapes of line structures |
| **Fatigue Analysis** | Long-term damage calculation using regular, rainflow, spectral, or SHEAR7 methods |
| **VIV Analysis** | Vortex-induced vibration using SHEAR7, VIVA, wake oscillator, or vortex tracking models |
| **Code Checks** | Automated checking against API RP2RD, API STD2RD, API RP1111, DNV, PD8010 |

## Documentation Structure

The OrcaFlex documentation (539 source pages) is organized as:

1. **Introduction & Basics** — installation, running models, validation, version history
2. **User Interface** — menus, toolbars, 3D views, workspaces, replays, graphics
3. **Model Building** — creating objects, setting data, object types and their properties
4. **Analysis** — statics, dynamics, modal, fatigue, VIV, code checks
5. **Theory** — line theory, vessel theory, wave theory, 6D buoy theory, seabed models, wind, current, Morison's equation, friction, slamming
6. **Results** — viewing, graphing, statistics, spreadsheets, extreme values, cycle histograms
7. **Automation** — batch processing, scripting, post-processing commands
8. **Environment** — wave data, current, wind, seabed properties

## Resources

- [OrcaFlex website](https://www.orcina.com/orcaflex/) — applications, technical specification, demo
- [Example files](https://www.orcina.com/resources/examples/) — pre-run models with descriptions
- [Validation cases](https://www.orcina.com/resources/validation/)
- [Introduction videos](https://www.orcina.com/resources/videos/)
- [Technical notes](https://www.orcina.com/resources/)
