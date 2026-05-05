---
title: "Vessel data: Externally calculated primary motion"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Externallycalculatedprimarymotion.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "ade6e9162d2d1823f7a258348f980ea9ad330f44.html"
topics: [vessel, primary motion, external functions, imposed motion, time domain, numerical modelling]
entities_referenced: [Vessel, ExternalFunction]
concepts_referenced: [primary motion, externally calculated motion, imposed motion, vessel axes, implicit integration]
related_pages: [Vesseldata,Calculationdata.md, Variabledata.md, Externalfunctions.md, Vesseltheory,Framesofreference.md, Vesseldata,Timehistory.md, Dynamicanalysis,Timedomainsolution.md]
last_ingested: "2026-05-05"
---
# Vessel data: Externally calculated primary motion

## Summary
This page describes how to impose vessel motion that is calculated programmatically by a user-written external function, rather than using pre-calculated time history. Externally calculated primary motion allows the vessel motion to respond dynamically to changing simulation variables. The page covers setup steps, the data structure returned by the external function, and how the implicit integration scheme can simplify the required outputs.

## Key Content

### Overview
Externally calculated primary motion enables you to impose a motion on the vessel that is calculated programmatically in your own external function. Typically the calculation will be based on values of variables which change as the simulation proceeds -- if not, it may be preferable to use a time history to impose an entirely pre-calculated motion.

### Setup Steps
To use externally-calculated primary motion:

1. On the **calculation** page of the vessel data form, set the primary motion to be **externally calculated**.
2. In the **external functions** section of the variable data form, set up a variable data source that has the details of your external function.
3. On the **primary motion** page of the vessel data form, set the **externally calculated primary motion** to the external function variable data source that you have set up, and set the **origin** to the coordinates (in vessel axes) of the point on the vessel whose motion your external function specifies.

### Return Value Structure
Unlike most standard external functions, the externally calculated primary motion external function returns multiple values per call: position, orientation, velocity, angular velocity, acceleration and angular acceleration. These values are returned in a `TExternallyCalculatedImposedMotionStructValue` struct, documented in full in the OrcFxAPI documentation.

### Note: Imposed Motion Consistent with Solver
If the **imposed motion consistent with solver** option is checked (implicit integration scheme only), then only the position and orientation values are needed. The returned velocity, angular velocity, acceleration and angular acceleration values will be ignored, and instead will be determined by the solver.

## Cross-References
- [[Vesseldata,Calculationdata.md]] -- primary motion and imposed motion consistent with solver settings
- [[Variabledata.md]] -- setting up external function variable data sources
- [[Externalfunctions.md]] -- external function details
- [[Vesseltheory,Framesofreference.md]] -- vessel axes definition
- [[Vesseldata,Timehistory.md]] -- pre-calculated motion as alternative
- [[Dynamicanalysis,Timedomainsolution.md]] -- implicit integration scheme details
