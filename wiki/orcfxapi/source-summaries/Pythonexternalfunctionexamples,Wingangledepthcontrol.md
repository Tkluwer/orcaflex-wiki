---
title: "Python external function examples: Wing angle depth control"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Wingangledepthcontrol.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "45e63ef88e558eb38898cce70689fb99f18d1a4d.html"
topics: ["python-external-functions", "examples", "wing-angle", "depth-control", "proportional-control", "object-tags", "6dbuoy"]
entities_referenced: ["6DBuoy"]
concepts_referenced: ["wing-angle", "depth-control", "proportional-control", "object-tags", "initial-value", "control-start-time"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctionexamples,Introduction.md", "Nativeexternalfunctionexamples,Winganglefunctions.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Wing angle depth control

## Summary
This page documents a Python external function example implementing proportional control of wing gamma angles on a towed fish to maintain level flight at a specified depth. Control parameters (target depth, start time, max angle, etc.) are read from object tags on the buoy's data form. The controller uses a simple proportional algorithm (wing angle proportional to depth error) with independent control per wing, providing both depth and roll stabilization. The page notes that object tags are recommended over the older `ExternalFunctionParameters` approach, though both are demonstrated for legacy understanding.

## Key Content

### Overview
This example illustrates how external function parameters specified in the OrcaFlex model can be read by the external function and used in the calculations.

This example comprises OrcaFlex file: `WingAngleDepthControl.dat` and Python script `WingAngleDepthControl.py`.

The example implements control of the gamma angle of two wings attached to a towed fish, in order to maintain level flight at a specified depth. Active control only starts once a specified simulation time (`ControlStartsAtTime`) has been reached, and this time, the target depth and other parameters, are all specified in the object tags on the `Towed Fish` data form.

The external function `Initialise` method reads these parameters, and its `Calculate` method checks if the simulation time has reached the `ControlStartsAtTime`, and if so calculates the new wing gamma angle. Before that time the `Calculate` method leaves the function value unchanged, so the wing gamma angles remain at the **initial value** that is specified on the variable data form in OrcaFlex, which is 90 degrees in this example. When the time `ControlStartsAtTime` is reached the control system becomes active and the wing gamma angles are controlled to make the towed fish dive to and then remain at the target depth.

The control system is a very basic proportional control, i.e. the wing angle is set to a constant multiplied by the error signal (the error signal being the difference between the actual and the target depth). Because the wings are independently controlled, each wing seeks out the target depth, and this gives roll control of the towed fish as well as depth control. A real control system would be more sophisticated than this basic example.

### Parameters taken from object tags
Using object tags to provide information to your external function is recommended over the use of the external function info parameters field. However, older external functions did not have object tags available for use, and so we demonstrate the previous method in this example, in order that anyone maintaining or receiving an old model can still understand the associated code.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- [[Nativeexternalfunctionexamples,Winganglefunctions.md|Native Wing Angle Functions]] -- C++ version
