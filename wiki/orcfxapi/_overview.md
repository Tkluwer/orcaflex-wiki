---
title: "OrcFxAPI Overview"
product: "OrcFxAPI"
type: overview
topics: ["orcfxapi", "overview", "api", "programming", "automation"]
child_pages: []
---
# OrcFxAPI Overview

## What Is OrcFxAPI

OrcFxAPI is the programming interface for OrcaFlex. It allows you to drive OrcaFlex from your own Windows programs — building models, running calculations, and extracting results — without using the graphical user interface. The API is provided as a Windows DLL named `OrcFxAPI.dll`, supporting both 32-bit and 64-bit processes.

A full OrcaFlex installation is required to use the DLL (shared files and license/dongle protection).

## Language Bindings

OrcFxAPI can be used from multiple languages:

| Language | Use Case | Interface |
|---|---|---|
| **Python** | Automation, scripting, data processing | `OrcFxAPI` module — object-oriented wrapper |
| **MATLAB** | Engineering analysis, scripting | `ofx` functions — familiar MATLAB-style interface |
| **C++** | Integration with other software, high performance | Direct DLL calls via header files |
| **Delphi** | Legacy integration | Direct DLL calls |
| **.NET** | .NET application integration | .NET wrapper |

Python and MATLAB are recommended for automation and scripting. C++ and Delphi are recommended for integrating OrcaFlex with other software.

## Core Concepts

- **Model** — the top-level container. A model holds all objects and defines the environment, analysis parameters, and general settings.
- **Objects** — vessels, lines, buoys, constraints, turbines, etc. Each object type has its own set of data items identified by name.
- **Data Items** — named properties on objects, accessed by string name. The same data model used by the OrcaFlex GUI.
- **Calculations** — statics and dynamics are run via API calls, with progress callbacks available.
- **Results** — time histories, range graphs, statistics, and other outputs extracted after calculation.
- **External Functions** — user-provided functions that OrcaFlex calls during simulation (Python or native C/C++).

## API Structure

The API surface is organized as:

1. **Core API** (~268 C functions) — `C_CreateModel`, `C_LoadData`, `C_CalculateStatics`, `C_RunDynamics`, `C_CreateObject`, `C_GetData`, `C_SetData`, and many more
2. **Type Definitions** (~200+ structs) — `TModel`, `TObject`, `TExtFnInfo`, `TAirGapReportParameters`, and others defining data passed to/from the API
3. **Python Interface** (~30 classes) — `Model`, `OrcaFlexObject`, `OrcaFlexLineObject`, `OrcaFlexVesselObject`, `OrcaFlex6DBuoyObject`, `OrcaFlexTurbineObject`, and support classes
4. **MATLAB Interface** (~20 functions) — `ofxModel`, `ofxObject`, `ofxLineObject`, `ofxVesselObject`, and support functions
5. **External Functions** — Python (`ExternalFunctionInfo`, `InstantaneousCalculationData`) and native C/C++ interfaces for user-defined behavior during simulation

## API Scope

The API provides access to a **limited range** of OrcaFlex's facilities. Not everything available in the GUI is accessible via the API. The documentation covers exactly what is available.

## Documentation Structure

The OrcFxAPI documentation (478 source pages) is organized as:

1. **Introduction** — overview, typical use, error handling, multithreading, Unicode
2. **Model Building** — creating objects, setting data, complex data types, worked example
3. **External Functions** — Python and native external function systems with examples
4. **Language Interfaces** — Python, MATLAB, C++, Delphi, .NET linking instructions
5. **Python Reference** — complete class and method documentation
6. **MATLAB Reference** — complete function documentation
7. **C API Reference** — all C functions and T* struct types
