---
title: "Data Model Mapping"
product: "both"
type: concept
topics: ["data-model", "mapping", "api", "gui", "object-types", "data-names", "interchange-format"]
source_pages:
  - "orcaflex/source-summaries/Modellingintroduction.md"
  - "orcaflex/source-summaries/Allobjectsdataform.md"
  - "orcaflex/source-summaries/Batchscript,Obtainingdatanames.md"
  - "orcaflex/source-summaries/Textdatafiles,Automatinggeneration.md"
  - "orcfxapi/source-summaries/Overview.md"
  - "orcfxapi/source-summaries/Modelbuilding,Introduction.md"
  - "orcfxapi/source-summaries/Modelbuilding,Creatingobjects.md"
  - "orcfxapi/source-summaries/Modelbuilding,Settingthedata.md"
  - "orcfxapi/source-summaries/Modelbuilding,Morecomplexdata.md"
  - "orcfxapi/source-summaries/Pythoninterface,Objectdata.md"
  - "orcfxapi/source-summaries/Pythoninterface,Creatingobjects.md"
related_entities:
  - "orcaflex/entities/Model.md"
  - "orcfxapi/entities/OrcaFlexObject.md"
related_concepts: []
---

# Data Model Mapping

## What It Is

OrcaFlex and OrcFxAPI share the same underlying data model. The objects, data items, and hierarchical group structure visible in the OrcaFlex GUI are the exact same objects, data items, and structure accessed through the API. The mapping is one-to-one: every object in the GUI's model browser corresponds to an API handle, every field on a GUI data form corresponds to a named data item accessible via `GetData`/`SetData`, and every result variable in the GUI's Select Results form corresponds to a result variable extractable from the API.

This shared data model is the reason `.dat` and `.yml` files created in the GUI can be loaded and modified by the API, and vice versa. Understanding the mapping lets you move fluidly between the GUI and API, using whichever tool is best for the task at hand.

## Object Type Mapping

Every object in an OrcaFlex model has a type that governs its data items, behavior, and result variables. The GUI presents each type in the model browser. The API identifies types via numeric constants defined in `OrcFxAPI.h` (C), the `ObjectType` enum (Python), or the `ofx.ot*` namespace (MATLAB). The `TObjectInfo` struct returned by `C_EnumerateObjects` includes the `ObjectType` integer.

| API Object Type | GUI Object | ot\* Constant (C) | Python Enum | MATLAB Constant |
|----------------|-----------|------------------|-------------|-----------------|
| Vessel | Vessel | `otVessel` | `ObjectType.Vessel` | `ofx.otVessel` |
| Vessel Type | Vessel Type (attached to vessel, defines hydrodynamic properties) | `otVesselType` | `ObjectType.VesselType` | `ofx.otVesselType` |
| 6D Buoy | 6D Buoy (lumped buoy, spar buoy, towed fish) | `ot6DBuoy` | `ObjectType.SixDBuoy` | `ofx.ot6DBuoy` |
| 3D Buoy | 3D Buoy | `ot3DBuoy` | `ObjectType.ThreeDBuoy` | `ofx.ot3DBuoy` |
| Line | Line (riser, mooring, cable, pipeline, umbilical, hose) | `otLine` | `ObjectType.Line` | `ofx.otLine` |
| Line Type | Line Type (defines structural/hydrodynamic properties for line sections) | `otLineType` | `ObjectType.LineType` | `ofx.otLineType` |
| Link | Link (tether or spring/damper connection between two objects) | `otLink` | `ObjectType.Link` | `ofx.otLink` |
| Winch | Winch (length-controlled or tension-controlled wire connection) | `otWinch` | `ObjectType.Winch` | `ofx.otWinch` |
| Shape | Shape (elastic solid, trapped water, or drawing shape) | `otShape` | `ObjectType.Shape` | `ofx.otShape` |
| Constraint | Constraint (general-purpose DOF constraint between objects) | `otConstraint` | `ObjectType.Constraint` | `ofx.otConstraint` |
| Turbine | Turbine (horizontal axis wind turbine) | `otTurbine` | `ObjectType.Turbine` | `ofx.otTurbine` |

### Implicit Objects

Two objects are created automatically when a model is instantiated and are always present. They are not explicitly listed in the model browser under separate icons, but their data forms appear under the Model node:

| API Access | GUI Data Form | Description |
|-----------|---------------|-------------|
| `model.general` (Python) / `C_ObjectCalled("General", ...)` | General data form | Simulation time, time steps, implicit solver settings, post-calculation actions, user-defined results |
| `model.environment` (Python) / `C_ObjectCalled("Environment", ...)` | Environment data form | Seabed, sea surface, waves (wave trains), current, wind, water properties |

These are full objects in the API sense -- they have handles, data items, and can be the target of `GetData`/`SetData` calls. In the GUI, their data is edited through data forms accessed from the model browser's top-level nodes.

### Variable Data Set Objects

Variable data items (type `dtVariable` in C, `DataType.Variable` in Python) can reference named data sets. These data sets are themselves objects in the model. They can be created via the API using their specific object type constants:

| Variable Data Category | Example Object Type Constant | GUI Context |
|------------------------|------------------------------|-------------|
| Bending stiffness | `otBendingStiffness` | Line type -- moment/curvature relationship |
| Axial stiffness | `otAxialStiffness` | Line type -- tension/strain relationship |
| Torsional stiffness | `otTorsionalStiffness` | Line type -- torque/twist relationship |
| Current speed | (variable data set object) | Environment -- current profile vs depth |
| Kinematic viscosity | (variable data set object) | Environment -- viscosity vs depth |
| Drag coefficient | (variable data set object) | Line type -- drag coefficient vs Reynolds number |
| Added mass coefficient | (variable data set object) | Line type -- added mass coefficient vs Reynolds number |

The object type names for variable data sets can be discovered at runtime via `C_GetObjectType`, which accepts the variable data set category name as displayed on the OrcaFlex variable data form.

### Object Type Discovery at Runtime

The C API provides two functions for navigating between type names and type constants:
- `C_GetObjectTypeName(ModelHandle, ObjectType, ...)` -- returns the string name (e.g., `"Line"`) from a type constant
- `C_GetObjectType(ModelHandle, "Line", ...)` -- returns the type constant from a string name

In Python, the `OrcaFlexObject.typeName` property returns the human-readable type name as a string. The `type` property returns the numeric identifier.

### Python Subclass Hierarchy

The Python interface maps the flat C API type constants to a class hierarchy that exposes type-specific methods:

| Python Class | Object Types Covered | Distinctive Methods |
|-------------|---------------------|-------------------|
| `OrcaFlexObject` | All object types (base class) | `GetData`, `SetData`, `TimeHistory`, `StaticResult`, `SpectralDensity`, `AnalyseExtrema`, group navigation, tags, cloning |
| `OrcaFlexLineObject` | `ObjectType.Line` | `RangeGraph`, `RangeGraphXaxis`, `LineResultPoints`, `SaveShear7MdsFile`, `SaveVIVAModesFile`, `LineClashingReport` |
| `OrcaFlexWizardObject` | `ObjectType.LineType`, variable data set objects | `InvokeWizard` (line type wizard, plasticity wizard) |
| `OrcaFlexVesselObject` | `ObjectType.Vessel` | `AirGapReport`, `CalculatePanelPressure` |
| `OrcaFlexTurbineObject` | `ObjectType.Turbine` | Turbine-specific result methods |

## Data Name Conventions

### How Data Items Are Identified

Every editable field in the OrcaFlex GUI corresponds to a named data item in the API. The data name is a string derived from the field's label on the data form. For example, the "End A Azimuth" field on a Line data form has the data name `EndAAzimuth`.

The primary way to discover data names is from **within the OrcaFlex GUI**:
1. Open the appropriate data form
2. Select the data item of interest
3. Right-click and select **data names** (or press F7)

The displayed name can be copied directly into your API code or batch script. The same data names are used across all three API surfaces: C (`C_GetDataDouble`/`C_SetDataDouble`), Python (`line.EndAAzimuth`), and MATLAB (`line.EndAAzimuth`).

### General Data vs Indexed Data

Data items come in two forms:

**General (non-indexed) data**: A single value per object. Accessed with index `0` in the C API, or as a simple attribute in Python:
```python
line.EndAAzimuth = 45.0          # Non-indexed
azimuth = line.EndAAzimuth
```

**Indexed data**: Arrays of values where each row is identified by a 0-based index (Python) or 1-based index (C, MATLAB, batch scripts). The Python interface automatically converts between Python's 0-based indices and OrcaFlex's 1-based indices.

Common indexed data examples:
- Line section properties: `Length[i]`, `LineType[i]`, `OD[i]` -- one row per section
- General stage durations: `model.general.StageDuration[i]` -- stage 0 is the Build-up stage
- Vessel type RAO directions: `RAODirection[i]`
- Line type added mass/damping periods: `AddedMassAndDampingPeriodOrFrequency[i]`

In the GUI data form, indexed data appears as rows in a table. When F7 is pressed on such a field, the data name is shown with `[]` to indicate an index is required. For example, the Length column in the line sections table shows as `Length[]`.

```python
# Python: 0-based indexing, interface converts automatically
line.Length[0] = 30.0            # Section 1
line.Length[1] = 50.0            # Section 2

# C: 1-based indexing
C_SetDataDouble(LineHandle, "Length", 1, 30.0, &Status);   // Section 1
C_SetDataDouble(LineHandle, "Length", 2, 50.0, &Status);   // Section 2
```

### Selection-Pattern for Nested Data

Several object types use a "select then set" pattern for nested data that has sub-collections. This is consistent between the API and the underlying GUI data model:

**Wave trains**: Select a wave train by name or index before setting wave-specific data.
```python
environment.SelectedWave = "Swell from SW"
environment.WaveDirection = 135
environment.SelectedWaveIndex = 1
environment.WaveDirection = 40
```

**Current data sets**: Select by `SelectedCurrent` (name) or `SelectedCurrentIndex` (0-based), then set current-specific data.

**Vessel type draughts**: Most vessel type data is draught-specific. Select the draught first:
```python
vesselType.SelectedDraught = "Survival draught"
vesselType.CurrentCoeffSurgeArea = 1200
```

**Vessel type RAOs**: After selecting a draught, select the RAO type (Displacement, Wave Load, QTF), then the direction (by index or value), then set individual RAO table entries:
```python
vesselType.SelectedRAODirectionIndex = 2
vesselType.RAOYawAmplitude[2] = 0.13
```

### Data Types

Each data item has an associated type, discoverable via `C_GetDataType` / `object.DataType(dataName)`:

| Data Type | C Constant | Python Enum | Typical Content |
|-----------|-----------|-------------|-----------------|
| Double | `dtDouble` | `DataType.Double` | Real numbers (lengths, forces, angles, etc.) |
| Integer | `dtInteger` | `DataType.Integer` | Whole numbers (number of sections, segments, etc.) |
| Integer Index | `dtIntegerIndex` | `DataType.IntegerIndex` | 1-based indices that reference rows in another table |
| Boolean | (string `"Yes"`/`"No"`) | `DataType.Boolean` | True/False values (when `EnableBooleanDataType` policy is active) |
| String | `dtString` | `DataType.String` | Text values (object names, connection targets, spectrum types) |
| Variable | `dtVariable` | `DataType.Variable` | Can be either a constant double or a reference to a named variable data set |

In the C API, boolean data is treated as string data with values `"Yes"` and `"No"`. Python and MATLAB can use native boolean values when the `EnableBooleanDataType` library policy is activated.

## Model File Correspondence

### .dat Files (Binary Data Files)

`.dat` files are the primary interchange format between OrcaFlex GUI and OrcFxAPI. They contain the complete model definition -- all objects, all data items, environment, general settings, and analysis parameters -- but not calculation results. Both the GUI and the API can create, load, and save `.dat` files.

- **GUI**: File | Open/Save Data File
- **API (C)**: `C_LoadData(modelHandle, filename, &status)` / `C_SaveData(modelHandle, filename, &status)`
- **API (Python)**: `model.LoadData("file.dat")` / `model.SaveData("file.dat")`
- **API (MATLAB)**: `model.LoadData("file.dat")` / `model.SaveData("file.dat")`

### .yml Files (Text Data Files)

`.yml` files are human-readable YAML-format data files containing the same information as `.dat` files. They are the preferred format for:
- **Variation models**: reference a base `.dat` file and override only changed values, avoiding data duplication
- **Restart analyses**: define modified models that continue from a parent simulation
- **Version control**: text format is diff-friendly and can be tracked in git
- **Programmatic generation**: easy to generate from scripts without needing the API

```yaml
BaseFile: basecase.dat
General:
  StageDuration[1]: 300.0
Environment:
  WaveTrains:
    Wave1:
      WaveHeight: 5.0
      WavePeriod: 12.0
```

The API can also save in YAML format: saving with a `.yml` extension produces text-format data files. The OrcaFlex spreadsheet's pre-processing worksheet can automatically generate `.yml` variation models for regular sets of load cases.

### .sim Files (Simulation Files)

`.sim` files contain both the model definition and calculation results (time histories, range graphs, spectral data, etc.). After running a simulation, both the GUI and API save `.sim` files for later result extraction.

- **Load a simulation for post-processing**: `C_LoadSimulation` / `model = Model("result.sim")`
- **Save a simulation**: `C_SaveSimulation` / `model.SaveSimulation("result.sim")`

A `.sim` file can be re-opened to extract additional results without re-running the simulation.

### Version Compatibility

Both the GUI and API use `C_GetFileCreatorVersion` / `FileCreatorVersion(filename)` to determine which version of OrcaFlex created a file. This helps diagnose compatibility issues when moving files between installations.

## Key Differences

### What the API Adds

**Programmatic access**: Every data item accessible via the API can be read and written in loops, conditional logic, and optimisation frameworks. The GUI requires manual interaction for each change.

**Batch and parameter sweeps**: The API naturally supports looping over parameters, running hundreds of simulations, and collecting results into arrays for further analysis. The GUI's batch processing form can queue multiple files but does not support programmatic parameter variation within a single session.

**Integration with programming ecosystems**: API scripts can use numpy, scipy, pandas (Python) or MATLAB toolboxes for post-processing, statistical analysis, curve fitting, and report generation. The GUI's post-processing is limited to its built-in command set and spreadsheet integration.

**Version control**: API scripts are plain text that can be committed to git, reviewed, and shared. The GUI's model files (`.dat`, `.sim`) are binary and cannot be meaningfully diff'd, though `.yml` text data files address this gap.

**Real-time monitoring**: The API can run statics repeatedly in a control loop, ingesting sensor data and outputting calculated line configurations. This is impossible through the GUI.

**Object tags**: Arbitrary key-value metadata can be attached to objects via the API (`obj.tags["key"] = "value"`) and persists across save/reload cycles. Tags have no GUI representation.

### What the GUI Adds

**Visual feedback**: The 3D view shows model geometry, line shapes, vessel positions, and seabed profiles in real time. During simulation replay, animated motion provides immediate intuition about system behavior. The API can render 3D views to bitmaps or AVI files, but not interactively.

**Graphical results**: Built-in 2D graphing tools allow quick visual inspection of time histories, range graphs, and spectral plots without writing plotting code.

**Data forms**: All data items are presented in organised, tabbed forms with labels, tooltips, and dropdown menus. Validation is immediate. The API requires looking up data names and types manually.

**Wizards**: Line type wizard, line setup wizard, move selected objects wizard, and post-processing instructions wizard guide users through multi-step configuration tasks that would require substantial code via the API.

**Data discovery**: Pressing F7 on any data field reveals its API data name. This is the primary bridge between the GUI and API data models, and is essential for writing API code that manipulates the correct data items.

**Batch form**: The built-in batch processing form handles job queuing, parallel execution across cores, auto-save during long runs, and mixed job types (data files, fatigue, spreadsheets, scripts) in a single interface. Replicating all of this in API code requires significant effort.

## Practical Guidance

1. **Discover data names from the GUI**: Always use the F7 shortcut in OrcaFlex data forms to find the API data name for a field you want to programmatically access. This is faster and less error-prone than guessing.

2. **Use `DataNameValid()` before setting data**: Especially when building generic model-building code. This prevents runtime errors from typos or invalid data names.

3. **Use `DataType()` to determine Set/Get function**: In the C API, knowing whether a data item is Double, Integer, or String tells you which setter to call. The Python and MATLAB interfaces handle this automatically.

4. **Group data changes**: When making many data changes in the API, use `dataChange()` context (Python) or `C_BeginDataChange`/`C_EndDataChange` (C) to suppress intermediate model updates and improve performance.

5. **Start with a .dat base file**: Build and validate the base model in the GUI, save as `.dat`, then load and modify it from the API. This avoids the tedium of programmatically creating every object and setting every default value.

6. **Use .yml variation models for parameter studies**: Instead of saving a complete `.dat` copy for each load case, create `.yml` text data files that reference the base `.dat` and override only the varying parameters. This is both more efficient and less error-prone.
