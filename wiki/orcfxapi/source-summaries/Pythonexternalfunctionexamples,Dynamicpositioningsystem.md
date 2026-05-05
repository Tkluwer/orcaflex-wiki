---
title: "Python external function examples: Dynamic positioning system"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Dynamicpositioningsystem.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "91c9361a742efa229d07fa03479e62a6df0cec65.html"
topics: ["python-external-functions", "examples", "dynamic-positioning", "vessel", "applied-loads", "object-tags", "coupled-data"]
entities_referenced: ["Vessel"]
concepts_referenced: ["dynamic-positioning", "applied-loads", "object-tags", "coupled-data-items", "external-function-calling-order", "linear-springs"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctionexamples,Introduction.md", "Nativeexternalfunctionexamples,Dynamicpositioningsystem.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Dynamic positioning system

## Summary
This page documents a Python external function example implementing a simple vessel dynamic positioning (DP) system via externally calculated applied loads. The external function applies global forces and moments proportional to the difference between actual and target vessel position/heading, effectively acting as linear springs. Target positions and control parameters ($k_f$, $k_m$) are specified as vessel object tags. The same external function (`Thruster`) is used for multiple applied load components (X, Y, Z), with all three components calculated when the X component is requested first, following the calling order rules.

## Key Content

### Overview
This is an example of a very basic vessel dynamic positioning (DP) system, implemented by an externally calculated applied load that models the DP thrusters. This example comprises Python script `DynamicPositioningSystem.py` and OrcaFlex data file `DynamicPositioningSystem.dat`.

The external function tries to keep the vessel on station by making the global applied force and moment proportional to the difference between the actual and target position and heading of the vessel. This has the same effect as applying simple linear springs in the global X and Y directions, and a torsional spring about the vertical. A real DP system would be much more sophisticated than this simple example, and typically would use multiple thrusters and a more complex controlling algorithm.

### Model description
In the model there are three vessels, which are initially all on top of each other. The **DP Vessel** (yellow) is the vessel to which the externally calculated DP loads are applied. The **Target Position** vessel (red) is simply a fixed vessel whose purpose is to mark the target position and heading. The **No DP Vessel** (green) is identical to the **DP Vessel** but with no DP system acting.

When you run the simulation the **Target Position** vessel stays in the target position, since it is fixed. But you can see the **No DP Vessel** drift away a lot, and it yaws significantly too. The **DP Vessel** drifts a bit from the target position, but the control system keeps it quite close to the target position and heading.

### Configuration
On the **applied loads** page of the **DP Vessel** data form, a global applied load is specified. This load uses the external function variable data item called `Thruster` to calculate the components of applied force in the global X and Y directions, and the applied moment about the global Z direction (vertically upwards).

Notice that the same external function (`Thruster`) is specified for both the X and Y applied force components, and also for the Z component of applied moment. The external function calculates all 3 components when the X component is requested, since that component is called first, as noted in external function calling order. The script returns each load component separately, one component for each call to its `Calculate()` method.

The target position and heading of the vessel, and two control parameters (kf and km), are specified in the object tags of the DP Vessel. This allows the same external function class to be used for different applications, and allows these model-specific parameters to be specified in the OrcaFlex model.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- [[Nativeexternalfunctionexamples,Dynamicpositioningsystem.md|Native DP System Example]] -- C++ version
- External Function Calling Order concept (not yet ingested)
