---
title: "OrcaFlex vs OrcFxAPI"
product: "both"
type: comparison
entity_a: "OrcaFlex"
entity_b: "OrcFxAPI"
topics: ["gui", "api", "automation", "programmatic-analysis", "batch-processing", "post-processing", "scripting"]
source_pages:
  - "orcaflex/source-summaries/Automation,Introduction.md"
  - "orcaflex/source-summaries/Automation,Batchprocessing.md"
  - "orcaflex/source-summaries/Batchscript,Introduction.md"
  - "orcaflex/source-summaries/Textdatafiles,Automatinggeneration.md"
  - "orcfxapi/source-summaries/Introduction.md"
  - "orcfxapi/source-summaries/Overview.md"
  - "orcfxapi/source-summaries/Typicaluse.md"
  - "orcfxapi/source-summaries/Modelbuilding,Introduction.md"
  - "orcfxapi/source-summaries/Modelbuilding,Creatingobjects.md"
  - "orcfxapi/source-summaries/Modelbuilding,Settingthedata.md"
  - "orcfxapi/source-summaries/Pythoninterface,Introduction.md"
  - "orcfxapi/source-summaries/Pythoninterface,Runningmodels.md"
  - "orcfxapi/source-summaries/Pythoninterface,Results.md"
  - "orcfxapi/source-summaries/Pythoninterface,Objectdata.md"
related_entities:
  - "orcfxapi/entities/Model.md"
  - "orcfxapi/entities/OrcaFlexObject.md"
related_concepts: []
---

# OrcaFlex vs OrcFxAPI

## Quick Summary

OrcaFlex is the interactive graphical application for building, running, and visualising offshore marine models. OrcFxAPI is the Windows DLL (`OrcFxAPI.dll`) that provides programmatic access to the same underlying solver engine from C, Python, MATLAB, C++, and Delphi. They share the same solver, the same data model, and the same `.dat`/`.sim` file formats. The critical distinction is mode of interaction: **GUI for interactive exploration and model building**, **API for automation, batch processing, and integration into larger workflows**. A full OrcaFlex installation is required for both -- the DLL shares the same licence/dongle protection and runtime files.

## When to Use Each

| Scenario | OrcaFlex (GUI) | OrcFxAPI |
|----------|---------------|----------|
| Building a new model from scratch | Primary choice. 3D views, data forms, model browser, wizards, visual feedback for geometry and connections make interactive model building fast and error-resistant. | Possible but verbose. Every object and data item must be created/set programmatically. Better for programmatic model generation from external data sources. |
| Validating a model before production runs | Best choice. Visual inspection of geometry in 3D view, connection verification, statics convergence checking, properties reports all provide immediate feedback. | Awkward. Requires extracting data programmatically and building your own visualisation or checking logic. |
| Running a single analysis interactively | Natural workflow. Click Calculate Statics/Simulation, watch progress in 3D view, inspect results immediately in graphs and spreadsheets. | Overkill. Equivalent to writing a script just to press one button. |
| Running a parametric study with 100+ load cases | Possible via batch processing (GUI's built-in batch form), but batch scripts are now legacy. Text data files plus batch form are the preferred in-GUI approach. | Primary choice. Script loops over parameters, modifies data, runs calculations, extracts results. Embeds directly in optimisation frameworks. |
| Post-processing results from many simulation files | Possible via OrcaFlex spreadsheet or post-processing instructions wizard, but limited to predefined command set. | Primary choice. Full programming language power for custom analysis, report generation, and integration with numpy/scipy/MATLAB toolchains. |
| Real-time monitoring of offshore operations | Not applicable. | Primary use case. Sensors feed data into the API, statics calculations run in a loop, results drive operator displays. The `C_SolveEquation` function helps match sensor readings to model parameters. |
| Automated overnight batch runs | Built-in batch processing form handles this directly. Supports data files, simulation files, fatigue analyses, spreadsheets, Python scripts, and batch command scripts all in one queue. | Also possible. Write a script that loads files, runs simulations, saves results, loops. More flexible but requires more setup. |
| Integrating OrcaFlex with another software package | Not applicable (no interop surface). | Primary choice. C++ or Delphi linking embeds the OrcaFlex solver into third-party applications. |
| Extracting results into Excel for custom post-processing | OrcaFlex spreadsheet (special Excel workbook) automates extraction. Good for ad-hoc analysis by non-programmers. | Write a Python/MATLAB script to extract results programmatically. Better for repeatable workflows. |
| Using external functions for custom behavior (applied loads, variable stiffness, DP systems) | External functions can be written in Python or native C/C++ and attached to objects from the GUI. | Same external function system available. Functions can be set programmatically via data names. No functional difference. |

## Capability Comparison

| Capability | OrcaFlex | OrcFxAPI |
|-----------|----------|----------|
| Create/load/save data files (.dat, .yml) | Yes, full GUI support | Yes, via `C_LoadData`/`C_SaveData` or Python/MATLAB `LoadData`/`SaveData` |
| Create/load/save simulation files (.sim) | Yes | Yes, via `C_LoadSimulation`/`C_SaveSimulation` |
| Run static analysis | Yes | Yes, `C_CalculateStatics` / `model.CalculateStatics()` |
| Run dynamic analysis (time domain) | Yes | Yes, `C_RunSimulation`/`C_RunSimulation2` |
| Run frequency domain analysis | Yes | Yes |
| Run fatigue analysis | Yes, full GUI | Yes, via dedicated fatigue API functions |
| Run modal analysis | Yes, full GUI | Yes, via dedicated modes API functions |
| Run diffraction analysis | Yes, via OrcaWave sub-application | Yes, via dedicated diffraction API functions |
| Run VIV analysis (SHEAR7, VIVA) | Yes | Yes, via line object methods in API |
| Run code checks | Yes | Limited -- can set up code check data via API, but primary execution in GUI |
| Extract time history results | Yes, via results forms and graphs | Yes, via `C_GetTimeHistory2` / `obj.TimeHistory()` |
| Extract range graph results | Yes | Yes, via `C_GetRangeGraph4` / `line.RangeGraph()` |
| Extract frequency domain results | Yes | Yes, via dedicated FD functions |
| Extract extreme statistics | Yes | Yes, via dedicated extreme statistics API |
| 3D view of model geometry | Primary feature -- interactive rotation, zoom, shaded/wireframe views, replay animation | Limited -- `C_CreateModel3DViewBitmap` allows rendering to bitmap; AVI file creation supported, but no interactive viewing |
| Graph results in 2D plots | Yes, built-in graphing tool | No built-in graphing -- use matplotlib/MATLAB plotting in your code |
| Model browser and group structure | Full tree view with drag-and-drop reorganisation | Group navigation via `C_GroupGetFirstChild`/`C_GroupMoveAfter` etc. -- functional but not visual |
| Data forms with validation | Yes, all data items presented in organised forms with tooltips and validation | Data access via string data names -- no form UI, but `DataType()` and `DataNameValid()` provide runtime discovery |
| Line setup wizard | Yes, interactive wizard | Yes, via `C_InvokeLineSetupWizard` / `model.InvokeLineSetupWizard()` |
| Line type wizard | Yes | Yes, via `C_InvokeWizard` / `lineType.InvokeWizard()` |
| Batch processing with parallel execution | Built-in batch form with multi-core job scheduling | Scriptable -- you control parallelism via your own thread management |
| Progress reporting during long calculations | Progress bar in status bar | Progress handler callbacks (statics, dynamics, batch, load/save) |
| Auto-save during long simulations | Configurable in batch processing | Supported via `C_RunSimulation2` parameters |
| Object tags for metadata | Not visible in GUI | Full API access to arbitrary string key-value tags on objects |
| Variation models and restart analyses | Yes, via GUI model type selection | Yes, full API support including data state tracking (`HasChanged`, `IsDefault`, etc.) |
| Multi-threaded processing | Yes, configurable | Yes, `threadCount` property; must manage thread affinity explicitly in C API |

## Solver Engine

Both OrcaFlex and OrcFxAPI use exactly the same solver DLL. A statics calculation run through the API produces numerically identical results to the same calculation run through the GUI, given the same input data. There is no "API accuracy" vs "GUI accuracy" distinction. The same is true for dynamics, frequency domain, fatigue, and all other calculation types.

## Workflow Integration

### OrcaFlex (GUI) Workflow

The GUI workflow is inherently interactive and manual:
1. Open or create a data file in the OrcaFlex application
2. Build or modify the model using data forms, 3D views, and the model browser
3. Run statics to verify the model converges
4. Run dynamics simulation
5. Inspect results using graphs, range graphs, spreadsheets, and reports
6. Save the simulation file
7. Optionally batch-process a set of files using the Batch Processing form

This workflow suits model development, validation, and ad-hoc analysis. It gives immediate visual feedback. The GUI also provides three automation facilities that bridge toward the API: the OrcaFlex Excel spreadsheet for result extraction, the batch processing form for unattended runs, and post-processing instructions for automated result processing after simulation.

### OrcFxAPI Workflow

The API workflow is scriptable and version-controllable:
1. Write a script (Python, MATLAB, C) that creates or loads a model
2. Configure the model programmatically -- set data items, create objects, load data files
3. Call statics and dynamics via API functions
4. Extract results into arrays/structures in your programming language
5. Process results using your language's data analysis libraries (numpy, scipy, MATLAB toolboxes)
6. Save results, generate reports, or feed results into optimisation loops
7. The entire workflow can be committed to version control and repeated deterministically

This suits production analysis, parametric studies, design optimisation, real-time monitoring, and integration with other engineering tools. The Python and MATLAB interfaces wrap the C API for developer convenience -- setting data items as Python object attributes, automatic handle lifecycle management, and simplified error handling.

### Hybrid Workflows

The most effective pattern is often a hybrid:
- **Build and validate** the base model in the OrcaFlex GUI, using its visual tools
- **Save the base model** as a `.dat` or `.yml` data file
- **Drive parametric studies** from the API, loading the base file and varying parameters programmatically
- **Return results** to the GUI for visual inspection when investigating specific load cases

Both environments can read and write the same `.dat` and `.sim` files, making it seamless to move between them. Text data files (`.yml`) are especially suited to this hybrid approach because they are human-readable and easy to generate or modify from scripts.

## Recommendation

1. **Start in the GUI** when building new models. The interactive 3D view, data forms, and wizards make it much faster to get a working model. Use the properties reports and statics convergence feedback to validate your model.

2. **Move to the API when you need to scale.** Once the base model is validated, drive parametric studies, batch post-processing, or optimisation loops from Python or MATLAB scripts. The API lets you automate what would be tedious manual repetition in the GUI.

3. **Use Python for new projects.** The Python interface to OrcFxAPI provides the most developer-friendly experience: attribute-style data access (`line.EndAAzimuth`), automatic handle lifecycle management, numpy integration for array data, and a rich set of convenience methods. It is recommended by Orcina for automation and scripting.

4. **Use text data files (.yml) for load case generation.** Variation models avoid data duplication by referencing a base file and overriding only the changed values. This replaces the legacy batch script approach and integrates naturally with both the OrcaFlex spreadsheet's pre-processing worksheet and the API's `LoadData` method.

5. **For real-time monitoring or software integration**, the API is the only option. The GUI provides no programmable interface for external data ingestion or real-time control.

6. **The GUI's batch processing form** remains the simplest way to run a queue of pre-prepared data files overnight, especially when mixing job types (data files, fatigue analyses, spreadsheets). Use the API when you need more control over the execution order, error handling, or result extraction logic.
