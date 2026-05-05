---
title: "Modelling introduction"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingintroduction.htm"
toc_path: "Modelling, data and results"
source_hash: "ad2af067a997ec7204ca8c01b5da52c8a2bd5dae.html"
topics: [modelling, model-building, objects, overview, connections]
entities_referenced: ["Vessel", "3D Buoy", "6D Buoy", "Line", "Link", "Winch", "Shape", "Constraint", "Turbine"]
concepts_referenced: ["model-building", "object-connections", "static-analysis", "modal-analysis", "dynamic-analysis", "restart-analysis", "fatigue-analysis"]
related_pages: ["Themodel.md", "Objectconnections.md", "Staticanalysis.md", "Dynamicanalysis.md", "Restartanalyses.md"]
last_ingested: "2026-05-05"
---
# Modelling introduction

## Summary
This page provides a high-level overview of the OrcaFlex model-building process and the object types available for constructing a mathematical model of a marine system. It describes the environment, the nine types of model objects, and the six types of analysis that can be performed once a model is built. This is a foundational page that orients new users to the OrcaFlex modelling paradigm.

## Key Content

### Model Building Overview
To analyse a system using OrcaFlex, you first build a mathematical model of the real-world system. The model consists of the marine environment plus a variable number of model objects chosen by the user, placed in the environment and connected together as required. Objects represent the structures being analysed; the environment determines current, wave excitation, etc.

### Available Object Types

#### Vessels
Used to model ships, floating platforms, barges, etc. They are rigid bodies whose motions are prescribed by the user. Motion can be specified by time history motion data file, response amplitude operators (RAOs) for each of 6 degrees of freedom (surge, sway, heave, roll, pitch, yaw), first order wave load RAOs, second order wave drift QTFs, or a combination. They can be driven around the sea surface at user-specified velocities and headings during the simulation.

#### 3D Buoys
Simple point bodies with just three translational degrees of freedom (X, Y, Z). Unlike a vessel, whose response to waves can be defined by its data, the motion of a buoy is calculated by OrcaFlex. 3D buoys are not allowed to rotate and are intended only for modelling objects that are small enough for rotations to be unimportant.

**Note:** Although called buoys, 3D and 6D buoys do not need to be buoyant and can readily be used to model any rigid body whose motion you want OrcaFlex to calculate.

#### 6D Buoys
Rigid bodies with all six degrees of freedom. OrcaFlex calculates their translational and rotational motion. Several different types of 6D buoy are available, for modelling different sorts of marine objects.

#### Lines
Catenary elements used to represent pipes, flexible hoses, cables, mooring lines, etc. Line properties may vary along the length. Line ends may be fixed or free, or connected to other objects such as vessels or buoys. Ends can be disconnected during a simulation. Each line can also have a number of attachments -- elements attached to lines at user-specified locations, providing a convenient way of modelling items such as floats, clump weights, or drag chains.

#### Links
Massless connections linking two other objects in the model. Two types are available:
- **Tethers**: simple linear elastic ties that can take tension but not compression.
- **Spring / dampers**: can take both compression and tension; both spring and damper components can be nonlinear.

#### Winches
Massless connections between two (or more) objects. The connection is by a winch wire, fed from and controlled by a winch drive mounted on the first object. The winch drive can be operated in either length-controlled mode (pays out or hauls in at a user-specified rate) or tension-controlled mode (applies a user-specified tension).

#### Shapes
Geometric shapes. Three types are available:
- **Elastic solids**: act as physical barriers to restrict movement of other objects; made of elastic material applying reaction force to penetrating objects.
- **Trapped water shapes**: model parts of the sea (e.g., moonpools) that are shielded from waves.
- **Drawing shapes**: purely for visualisation; no influence on the rest of the model.

Several elementary shapes (cuboids, planes, cylinders) are available; they may be combined to build compound shapes. They may be fixed or connected to other objects.

#### Constraints
Massless objects providing general-purpose connections between objects. Constraint objects comprise two frames of reference that can translate and rotate independently. One frame may be connected to a parent object; the other frame can have child objects connected to it. Constraints allow degrees of freedom to be introduced, fixed, or to have imposed motions.

#### Turbines
Composite objects which model horizontal axis wind turbines. An OrcaFlex turbine object comprises dedicated models for the generator, gearbox, hub and blades. Blades can be rigid or flexible to capture aeroelastic coupling effects; they share many structural characteristics of lines. A blade element momentum (BEM) method, generalised to 3D, is applied to calculate aerodynamic loads.

### Object Connections
Lines, links, winches, and constraints all have the property that they may be used to connect together other objects. Assembling a model involves creating objects and using these connection elements to connect them as required. The number of objects is limited only by computer memory and resources; there are no built-in limits on connections. Very complex systems can be modelled, though complexity increases analysis time.

### Modelling Philosophy
Computer programs cannot exactly represent every aspect of a real-world system. When building a model, you must decide which features are important and set up a model that includes those features. The first model might be quite simple, only including the most important aspects, to gain early results and understanding quickly. Later, the model can be extended to include more features for more accurate predictions, at the cost of increased analysis time.

### Available Analyses
Once the model is built, OrcaFlex offers six analysis types:

1. **Static analysis**: Calculates the static equilibrium position of the model; current and wind loads are included, but not wave loads.
2. **Modal analysis**: Calculates and reports the undamped natural modes of the model, or of an individual line.
3. **Time domain dynamic analysis**: Carries out a time simulation of the system response to waves, current, and user-defined inputs. Choice of implicit and explicit integration schemes.
4. **Frequency domain dynamic analysis**: Carries out linear frequency domain analysis of the system response to waves, current, and user-defined inputs.
5. **Restart analysis**: Restarts from an existing analysis after modifying its data.
6. **Fatigue analysis**: Calculates and collates fatigue damage.

## Cross-References
- [[Vessels.md]] -- Vessel object type
- [[3Dbuoys.md]] -- 3D buoy object type
- [[6Dbuoys.md]] -- 6D buoy object type
- [[Lines.md]] -- Line object type
- [[Links.md]] -- Link object type
- [[Winches.md]] -- Winch object type
- [[Shapes.md]] -- Shape object type
- [[Constraints.md]] -- Constraint object type
- [[Turbines.md]] -- Turbine object type
- [[Objectconnections.md]] -- How objects are connected
- [[Themodel.md]] -- The model data form
- [[Staticanalysis.md]] -- Static analysis
- [[Dynamicanalysis.md]] -- Dynamic analysis time domain solution
- [[Restartanalyses.md]] -- Restart analyses
- Links to pages not yet ingested: Environment.htm; Generaldata.htm; OrcaFlexexamples.htm; Linedata,Attachments.htm
