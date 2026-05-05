---
title: "External functions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Externalfunctions.htm"
toc_path: "Modelling, data and results|Variable data"
source_hash: "173e5b06408180e45e625c74b3abe003b3f9d5d8.html"
topics: [variable-data, external-functions, Python, DLL, user-defined-functions, OrcFxAPI]
entities_referenced: [Variable data source, External function, Vessel, 6D buoy, Constraint, Line, Winch, Wing, Turbine]
concepts_referenced: [external-functions, variable-data, Python-external-functions, native-external-functions, bitness, time-step, object-tags, implicit-integration]
related_pages: ["Pythonvariabledata.md", "Pythonappliedloads.md", "Variabledata.md", "Objecttags.md", "Externalfunctions.md"]
last_ingested: "2026-05-05"
---
# External functions

## Summary
External function data sources are a variety of variable data source that allow data to be specified by a user-defined function provided in an external DLL (native code) or Python script. The function is called repeatedly during a simulation, receiving the current value of the variable data item and recalculating/updating it. This page covers all configuration options, bitness requirements for 32/64-bit matching, data items that can be controlled, and links to example implementations.

## Key Content

### Overview
External function data sources allow data to be specified by a user-defined function in an external DLL or Python script. The function is called repeatedly during simulation, passed the current value, and must recalculate and update the value.

### Configuration Fields

**Source**: Whether the function is embedded directly in the data (Python only) or defined in an external file.

**Script** (embedded): The external function code.

**File name** (external files): The DLL (native) or Python script file. Relative paths are relative to the folder containing the latest OrcaFlex file opened/saved. For native DLLs with relative paths, if not found relative to the OrcaFlex file, the system DLL search order is used.

**Function name**: For native code, the name of a function exported by the DLL. For Python, the name of a class defined in the script. OrcaFlex lists available functions in the drop-down; you can select one or type a name.

**Initial value**: Passed to the function on its first call. The function may use it as a starting value or ignore it. This value is also used when drawing the model in reset state.

**Time step**: Controls call frequency -- can use the inner time step, outer time step, or a user-specified target time step (OrcaFlex uses the nearest whole multiple of the inner time step).

**Note:** When using implicit integration, the time step is ignored and the external function is called on each iteration of each time step.

### 32-bit and 64-bit Environments
The bitness of OrcaFlex and compiled native external functions must match. To support both, compile both versions: place them in the same folder with the 64-bit version suffixed '64' (e.g., `ExtFn.dll` and `ExtFn64.dll`). OrcaFlex automatically loads the correct version.

Similarly, the bitness of OrcaFlex and Python must match. Both 32-bit and 64-bit Python can be installed simultaneously.

### External Function Parameters
Object tags can be used to pass parameters to external functions, allowing model-specific data to be defined alongside OrcaFlex data rather than hard-coded into the function.

### Data Items Controllable by External Functions
- Applied loads on vessels, 6D buoys, constraints, and lines
- Wing orientation angles
- Winch tension and payout rate
- Current reference speed and reference direction
- Axial stiffness, bend stiffness, and torsional stiffness for line types
- Vessel primary motion
- Constraint imposed motion
- Turbine generator motion/torque and blade pitch

### Examples
Python and native (C++) external function examples are available in the OrcFxAPI documentation. A guide to using external functions for turbine controllers is available at https://github.com/Orcina-Ltd/turbine-controllers, including example Python controllers and wrapping Bladed-style control DLLs.

## Cross-References
- [[Pythonvariabledata.md|Python variable data]] -- simpler alternative to external functions
- [[Pythonappliedloads.md|Python applied loads]] -- specific applied load use case
- [[Variabledata.md|Variable data]] -- all variable data source types
- [[Objecttags.md|Object tags]] -- passing parameters to external functions
- OrcFxAPI external functions documentation: https://www.orcina.com/webhelp/OrcFxAPI/Redirector.htm?Externalfunctions.htm
- Native external functions: https://www.orcina.com/webhelp/OrcFxAPI/Redirector.htm?Nativeexternalfunctions.htm
- Python external function examples: https://www.orcina.com/webhelp/OrcFxAPI/Redirector.htm?Pythonexternalfunctionexamples,Introduction.htm
- Python installation: https://www.orcina.com/webhelp/OrcFxAPI/Redirector.htm?Pythoninterface,Installation.htm
