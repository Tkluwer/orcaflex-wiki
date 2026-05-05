---
title: "Batch script: Script commands"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Batchscript,Scriptcommands.htm"
toc_path: "Automation|Batch script"
source_hash: "f8c3ed4f1263fda821511597148fb2b78f7dac4d.html"
topics: [automation, batch-script, script-commands, reference, legacy]
entities_referenced: [Batch script, OrcaFlex model, Fatigue analysis, Line type, Vessel type, Line, Winch, Wave train, Current, Vessel]
concepts_referenced: [batch-script, model-context, load-commands, save-commands, run-commands, create-delete, select, assignment, wizard-invocation, SHEAR7, wave-search, vessel-response-reports, variation-models]
related_pages: ["Batchscript,Introduction.md", "Batchscript,Scriptsyntax.md", "Batchscript,Obtainingdatanames.md", "Batchscript,Examplesofsettingdata.md", "Automation,Batchprocessing.md", "Variationmodels.md", "Restartanalyses.md"]
last_ingested: "2026-05-05"
---
# Batch script: Script commands

## Summary
This page is the comprehensive reference for all batch script commands in OrcaFlex. It documents file operations (Load, LoadData, Save, SaveData), simulation commands (RunStatics, RunDynamics, Run, Reset), model lifecycle commands (NewModel, NewVariationModel, NewRestartAnalysis, NewFatigue), object manipulation (Create, Delete), object selection (Select with all its variants), the assignment command, wizard invocation commands, and export commands for wave search, vessel response reports, and SHEAR7 data. Commands execute in the context of an active model which can be either an OrcaFlex model or a fatigue analysis.

## Key Content

**Warning:** Support for batch script is maintained solely for historical reasons. The preferred way to specify variations on a base data file is to use text data files, specifically variation models.

### Active Model Context
Commands execute in the context of an active model, which can be either an OrcaFlex model (containing vessels, lines, etc.) or a fatigue analysis. The active model defaults to an OrcaFlex model at script start and can change due to Load/LoadData or NewModel/NewVariationModel/NewRestartAnalysis/NewFatigue commands. Some commands have different interpretations depending on the active model type.

### File Commands

**Load <FileName>**: Opens the OrcaFlex file (data, simulation, or fatigue analysis file).

**LoadData <FileName>**: Opens data from an OrcaFlex data file.

**Save <FileName> (OrcaFlex model active)**: Saves current model. If calculation results are available, saves a simulation file; otherwise a data file. `.yml` extension produces a text data file.

**Save <FileName> (Fatigue active)**: Saves fatigue model with `.ftg` extension.

**SaveData <FileName>**: Saves data from current model. If `.yml`, saves a text data file; otherwise binary data file.

**Note:** For Load/LoadData, Save/SaveData, and RunStatics/RunDynamics/Run, if FileName is a relative path it is relative to the script file's directory.

### Simulation Commands

**RunStatics <FileName>**: Performs statics and saves simulation. Model is reset after saving.

**RunDynamics <FileName>**: Runs dynamics and saves simulation. Model is reset after saving.

**Note:** RunStatics and RunDynamics are no longer recommended. Commands in a batch script execute sequentially, so multi-processor machines won't be fully utilized. The recommended approach is to use batch scripts to generate data files and add those to the batch job list for parallel processing.

**Run <FileName> (OrcaFlex model active)**: Identical to RunDynamics.

**Run <FileName> (Fatigue active)**: Performs fatigue analysis, saves results to `.ftg` file, and saves tabular results to `.xlsx`.

**ExtendSimulation <StageDuration>**: Adds a new stage. Equivalent to Calculation | Extend dynamic simulation.

**Reset**: Resets current model (equivalent to Calculation | Reset).

### Model Lifecycle Commands

**NewModel**: Makes active model an OrcaFlex model, deletes all objects, resets data to defaults. Equivalent to File | New.

**NewVariationModel <ParentFileName>**: Creates a new variation model tracking changes against the specified parent.

**NewRestartAnalysis <ParentFileName>**: Creates a new restart analysis from the specified parent.

**NewFatigue**: Makes active model a fatigue analysis, resets data to defaults.

### Object Commands

**Create <ObjectType> [<ObjectName>]**: Creates a new object. ObjectType can be "Line type", "Vessel type", "Line", "Winch", etc. (see Edit | Add in model browser menu). Variable data sources can be created with ObjectType like "Bending stiffness", "Drag coefficient", etc. The new object is automatically selected for subsequent assignments.

**Delete <ObjectName>**: Deletes the named object.

### Select Command
**Select [<Object Type>] <ObjectName>**: Specifies the object for subsequent assignments. ObjectType is optional (default is 'object'). ObjectName is either a model object name or the reserved names 'General' or 'Environment'.

Special Select variants:
- **Select WaveTrain <Name>**: After selecting Environment, select a specific wave train
- **Select Current <Name>**: After selecting Environment, select a specific current data set. Note: avoid setting up multiple current data in batch scripts if possible -- best done interactively.
- **Select Draught <Name>**: After selecting a vessel type, select a draught
- **Select RAOs <type>**: After selecting a vessel type and draught, select RAO type (Displacement, WaveLoad, QTF)
- **Select Direction <Direction>**: After selecting RAOs, select a wave direction
- **Select SNcurve <Name>** / **Select TNcurve <Name>**: For fatigue analyses

### Assignment Command
`DataName = Value`

For check box variables, Value should be `Yes` or `No`. For table variables, the row number (1-based) is given in square or round brackets. Note that this 1-based indexing can be confusing when OrcaFlex tables use 0-based stage numbering (e.g., `PrescribedMotionVelocity[2]` sets velocity for stage 1).

### Wizard Commands

**InvokeWizard**: Invokes the line type wizard or plasticity wizard. The selected object must be a line type or bend stiffness variable data source. Input data should be set before invoking.

**InvokeLineSetupWizard**: Invokes the line setup wizard. Input data should be set before invoking.

### Export Commands

**WaveSearch <FileName>**: Exports wave search spreadsheet (`xlsx`, `.xls`, `.txt`, `.csv`).

**DisplacementRAOsReport <FileName> [<VesselName>]**: Exports displacement RAO report for the specified vessel.

**SpectralResponseReport <FileName> [<VesselName>]**: Exports spectral response report. If no vessel specified and only one exists, that vessel is used.

**SHEAR7DataFile <LineName> <FileName>**: Exports SHEAR7 data file.

**SHEAR7MdsFile <LineName> <FileName> [<FirstMode> <LastMode>] [<IncludeCoupledObjects>]**: Exports SHEAR7 modes file. Modes are sorted by decreasing period, and non-transverse/mostly-transverse modes are removed. Only the remaining transverse and mostly transverse modes in the specified range are exported. If SHEAR7 is configured to analyse inline response, inline and mostly inline modes are exported instead.

**SHEAR7OutputFile <LineName> <FileName>**: Exports SHEAR7 output file (extension determines which output file). Only available with SHEAR7 interface.

## Cross-References
- [[Batchscript,Introduction.md|Batch script: Introduction]]
- [[Batchscript,Scriptsyntax.md|Script syntax]]
- [[Batchscript,Obtainingdatanames.md|Obtaining data names]]
- [[Batchscript,Examplesofsettingdata.md|Examples of setting data]]
- [[Automation,Batchprocessing.md|Batch processing]] -- multithreading and job order
- [[Variationmodels.md|Variation models]]
- [[Restartanalyses.md|Restart analyses]]
- [[Datafiles.md|Data files]]
- [[Simulationfiles.md|Simulation files]]
- [[Relativepaths.md|Relative paths]]
- [[Linetypewizard.md|Line type wizard]]
- [[Linetypes,Plasticitywizard.md|Plasticity wizard]]
- [[Linesetupwizard.md|Line setup wizard]]
- [[SHEAR7datafile.md|SHEAR7 data file]]
- [[SHEAR7modesfile.md|SHEAR7 modes file]]
