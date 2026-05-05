---
title: "Model Building"
product: "OrcFxAPI"
type: concept
topics: ["model-building", "api-usage", "programmatic-model-construction"]
source_pages:
  - "orcfxapi/source-summaries/Modelbuilding,Introduction.md"
  - "orcfxapi/source-summaries/Typicaluse.md"
  - "orcfxapi/source-summaries/Pythoninterface,Objectdata.md"
  - "orcfxapi/source-summaries/MATLABinterface,Objectdata.md"
  - "orcfxapi/source-summaries/Pythoninterface,Runningmodels.md"
  - "orcfxapi/source-summaries/MATLABinterface,Runningmodels.md"
related_entities:
  - "orcfxapi/python/Model.md"
  - "orcfxapi/python/OrcaFlexObject.md"
  - "orcfxapi/python/OrcaFlexLineObject.md"
  - "orcfxapi/matlab/ofxModel.md"
  - "orcfxapi/matlab/ofxObject.md"
  - "orcfxapi/matlab/ofxLineObject.md"
related_concepts:
  - "orcfxapi/concepts/model-states.md"
  - "orcfxapi/concepts/error-handling.md"
---
# Model Building

## What It Is

Model building is the programmatic construction of complete OrcaFlex models through the API, without using the OrcaFlex graphical user interface. The API exposes functions to create model objects (lines, vessels, buoys, links, winches, etc.), set their data values, and assemble them into a simulation-ready model. This can be done entirely from scratch or by loading an existing `.dat` file and modifying it.

The model building workflow spans three phases: (1) creating the model container and populating it with objects, (2) setting data on those objects using the type-appropriate get/set functions, and (3) saving the result as a `.dat` file or proceeding directly to calculation. The API supports all data types that the OrcaFlex GUI does, including scalars, indexed arrays, string selections, and complex nested data structures.

## Why It Matters

Programmatic model building enables automation at scale. Instead of manually creating dozens of variations of a model in the GUI, an engineer can write a script that generates all variations, runs them, and extracts results. This is essential for parametric studies, design optimization, batch processing, and integrating OrcaFlex into larger automated workflows such as digital twins or real-time monitoring systems.

Understanding the data model -- how objects relate, how indexed data works, how to select sub-items within complex data (wave trains, vessel type draughts, RAO directions) -- is the key skill for building models that are correct and complete. Mistakes in data assignment produce models that either fail to run or produce silently wrong results.

## Where It Applies

- **Parametric studies**: generate many model variants by varying input parameters
- **Design optimization**: automated iteration over design variables
- **Real-time monitoring**: load a base `.dat` file, update positions and boundary conditions with sensor data, recalculate statics
- **Automated report generation**: load simulation files, extract results, produce formatted output
- **Pipeline installation analysis**: construct and run models for sequential installation stages

## How It Works

### Model Creation and File Loading

A model can be started in two ways:

**From scratch** (C API):
```c
TOrcFxAPIHandle ModelHandle;
int status;
ModelHandle = C_CreateModel(NULL, &status);
```

**From an existing file** (Python):
```python
model = OrcFxAPI.Model("MyFile.dat")    # data file
model = OrcFxAPI.Model("MyFile.sim")    # simulation file
```

**Using load methods on an existing model** (Python):
```python
model = OrcFxAPI.Model()
model.LoadData("MyFile.dat")
model.LoadSimulation("MyFile.sim")
```

In MATLAB:
```matlab
model = ofxModel('MyFile.dat');
model = ofxModel; model.LoadData('MyFile.dat');
```

### Creating Objects

Once a model exists, objects are added to it by type:

```python
line = model.CreateObject(OrcFxAPI.ObjectType.Line, "MyLine")
vessel = model.CreateObject(OrcFxAPI.ObjectType.Vessel, "MyVessel")
```

In MATLAB:
```matlab
line = model.CreateObject(ofx.otLine, 'MyLine');
```

The API supports all OrcaFlex object types: Line, Vessel, 6D Buoy, 3D Buoy, Link, Winch, Shape, Constraint, Turbine, and supporting types like Line Type, Vessel Type, P-y Model, Variable Data Source, Code Checks, SHEAR7 Data, Fatigue Analysis, etc.

### Setting Data

Data is set on objects by name. The data name is the same name shown in the OrcaFlex GUI data form (visible by pressing F7 on a field). The Python and MATLAB interfaces provide attribute-style access:

**Scalar data:**
```python
line.EndAX = 12.5
line.NumberOfSections = 4
vessel.VesselType = "Vessel type2"
```

**Indexed data:**
```python
line.Length[0] = 12.5        # 0-based indexing in Python
line.Length[1] = 32.0
line.Length = [12.5, 32.0, 257.0]  # Bulk assignment
```

MATLAB uses 1-based indexing to match OrcaFlex:
```matlab
line.Length(1) = 12.5;
line.Length(2) = 32.0;
```

**Indexed data manipulation:**
```python
line.Length.rowCount = 5          # Resize table
line.LineType.InsertRow(3)        # Insert before index 3
line.Length.DeleteRow(0)          # Delete first row
```

In the C API, separate functions handle each data type: `C_SetDataDouble`, `C_SetDataInteger`, `C_SetDataString`, `C_InsertDataRow`, `C_DeleteDataRow`.

### Complex Data Access Patterns

Many data items are not simple name-value pairs. They require selecting a context before reading or writing.

**Wave train data** -- select the wave train by name or index:
```python
environment.SelectedWave = "Swell from SW"
environment.WaveDirection = 135
environment.WaveHeight = 2.5
```

**Vessel type data** -- select draught, then optionally RAO type and direction:
```python
vesselType.SelectedDraught = "Transit draught"
vesselType.CurrentCoeffSurgeArea = 1200
vesselType.SelectedRAOs = "Displacement"
vesselType.SelectedRAODirectionIndex = 2
vesselType.RAOYawAmplitude[2] = 0.13
```

**General and environment data** -- accessed via convenience attributes:
```python
model.general.ImplicitConstantTimeStep = 0.1
model.environment.WaterDepth = 80
model.environment.SeaBedStiffness = 3000
```

**P-y model data** -- select depth before assigning model parameters:
```python
pyModel.SelectedDepthBelowSeabedIndex = 0
pyModel.ModelType = "API RP 2A soft clay"
pyModel.UndrainedShearStrength = 6.0
```

**SHEAR7 data** -- ownership is split between the SHEAR7 object (version, output, S-N curves) and individual line objects (per-line data, stress concentration factors, section properties).

**Multibody group data** -- requires selecting stiffness body, AMD period/frequency, and row/column bodies before accessing added mass and damping matrices. These data are exceptionally unwieldy to manipulate programmatically; import from external sources and save in a base `.dat` file when possible.

**Boolean data** -- historically treated as `"Yes"`/`"No"` strings. A library policy enables native boolean types:
```python
OrcFxAPI.SetLibraryPolicy("EnableBooleanDataType")
if vessel.IncludeCurrentLoad:
    vessel.IncludeAppliedLoads = False
```

**Colour data** -- RGB values in `0xBBGGRR` order (blue-first, red-last), opposite to the common `0xRRGGBB` convention.

### Wizards

Several OrcaFlex wizards are available through the API. Set input data first, then invoke:

```python
lineType.InvokeWizard()           # Line type wizard
stiffness.InvokeWizard()          # Plasticity wizard
model.InvokeLineSetupWizard()     # Line setup wizard
```

### Creating from Scratch vs. Loading

For most workflows, loading a base `.dat` file and modifying it is far more practical than building entirely from scratch. The `.dat` file captures all the default data, relationships, and configuration that would be tedious to set manually. A typical pattern:

1. Create the base model in the OrcaFlex GUI, setting all static configuration
2. Save as `.dat`
3. Load via the API and modify only the parameters that vary
4. Run calculations and extract results

Pure construction from scratch is appropriate for simple models with few objects, or when the model structure itself varies programmatically.

## Key Parameters & Tradeoffs

- **GUI base file vs. pure API construction**: A GUI-prepared `.dat` file dramatically reduces API code complexity. Reserve pure API construction for cases where object types and counts vary dynamically.
- **Indexed data bulk assignment**: Assigning a full array to an indexed data item is simpler and faster than setting individual elements, but requires building the complete array first.
- **Boolean policy**: The `EnableBooleanDataType` policy must be set before any boolean data access in Python/MATLAB. It cannot be toggled mid-session.
- **Wizard use**: Wizards automate complex derivations (e.g., computing line type properties from nominal dimensions) and are preferable to manual property assignment when the wizard exists for the task.

## Limitations & Assumptions

- **Not all data is equally scriptable**: Some data structures (multibody group AMD matrices, RAO tables, SHEAR7 section data) are designed for GUI import tools and are unwieldy in code. The documentation explicitly warns that setting these in code is "exceedingly unwieldy" and recommends finding a more elegant solution.
- **Data name discovery**: Data names must exactly match the OrcaFlex internal names (showable via F7 in the GUI). There is no API function to enumerate all data names for an object type.
- **Object type dependencies**: Some objects require others to exist first (e.g., a Line requires at least one Line Type). The API does not enforce creation order but validation occurs at calculation time.
- **State restrictions**: Objects can only be added when the model is in reset state. See [[model-states.md]].

## Related

- [[model-states.md]] -- model state machine governs when objects can be created and data can be set
- [[error-handling.md]] -- checking for errors after each data assignment and object creation
- [[time-history-extraction.md]] -- extracting results from models after building and running
- [[thread-safety.md]] -- concurrency considerations when building models in parallel
- [[../python/Model.md|Model (Python)]] -- Python Model class reference
- [[../python/OrcaFlexObject.md|OrcaFlexObject (Python)]] -- base class for all model objects
- [[../matlab/ofxModel.md|ofxModel (MATLAB)]] -- MATLAB model class reference
- [[../matlab/ofxObject.md|ofxObject (MATLAB)]] -- MATLAB object base class
