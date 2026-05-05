---
title: "OrcaFlexObject"
product: "OrcFxAPI"
type: entity
category: "class"
topics: ["object", "data-access", "results", "indexed-data", "group-structure", "tags", "cloning"]
source_pages:
  - "orcfxapi/structs/TOrcFxAPIHandle.md"
  - "orcfxapi/python/OrcaFlexObject.md"
  - "orcfxapi/python/OrcaFlexLineObject.md"
  - "orcfxapi/python/Model.md"
  - "orcfxapi/matlab/ofxModel.md"
related_entities:
  - "orcfxapi/entities/Model.md"
  - "orcfxapi/entities/OrcaFlexLineObject.md"
related_concepts: []
---
# OrcaFlexObject

## Overview

`OrcaFlexObject` is the base type for every object inside an OrcaFlex Model. Whether a line, vessel, 6D buoy, constraint, line type, or any other object type, it is represented through this common interface. In the C API, each object is identified by a `TOrcFxAPIHandle` -- the same opaque handle type used for models. In Python, objects are instances of the `OrcaFlexObject` class (or one of its subclasses). In MATLAB, the `ofxObject` class fills the same role.

This base class provides the uniform data-access layer (`GetData` / `SetData`), group-structure navigation, result extraction, spreadsheet and report generation, tagging, cloning, and panel-mesh import. Subclasses extend this foundation with type-specific functionality -- `OrcaFlexLineObject` adds range-graph and SHEAR7/VIVA methods, `OrcaFlexVesselObject` adds vessel-specific results, and `OrcaFlexTurbineObject` adds turbine-specific methods.

An `OrcaFlexObject` is always owned by a Model. It cannot exist independently, and it is destroyed when the parent Model is destroyed.

## Purpose and Typical Use

`OrcaFlexObject` is the interface through which all object data is read and written, and all results are extracted. Typical usage includes:

- **Setting up object data**: reading and writing the hundreds of data items that configure lines, vessels, buoys, constraints, environment, and other objects.
- **Extracting results**: after statics or dynamics, pulling time histories, range graphs, spectral densities, and statistics from specific result variables.
- **Managing indexed data**: adding, removing, and reordering rows in indexed data tables (line sections, stage durations, vessel type data, etc.).
- **Navigating the group structure**: traversing parent/child/sibling relationships in the model's object hierarchy.
- **Tagging objects**: associating custom key-value metadata with objects for application-level tracking.
- **Cloning**: duplicating individual objects within or across models.

## Key Properties and Members

### Object Identity

| Property | Type | Description | Language |
|----------|------|-------------|----------|
| `handle` | `TOrcFxAPIHandle` (C) / handle attribute (Python/MATLAB) | The underlying C API handle identifying this object. | All |
| `modelHandle` | `TOrcFxAPIHandle` / handle attribute | The handle of the parent Model that owns this object. | Python, MATLAB |
| `type` | `int` / `TObjectInfo` value | Numeric object type identifier from the C API's `TObjectInfo` enumeration. | Python (read-only) |
| `typeName` | `string` | Human-readable name of the object type (e.g. `"Line"`, `"Vessel"`, `"6D Buoy"`). | Python (read-only) |

Objects are typically obtained by indexing the parent Model:

```python
line = model["Line1"]             # By name
for obj in model.objects:         # Enumeration
    print(obj.typeName, obj.handle)
```

Or by creating new objects:

```python
buoy = model.CreateObject(ObjectType.SixDBuoy, "MyBuoy")
```

### Object Types

The `type` property returns a numeric identifier from the C API's `TObjectInfo` enumeration. Subclasses in Python reflect the most common types:

| Subclass | Object Types Covered |
|----------|---------------------|
| `OrcaFlexObject` | Base class for all objects (buoys, constraints, environment, general, etc.) |
| `OrcaFlexLineObject` | `ObjectType.Line` |
| `OrcaFlexWizardObject` | Line types, bend stiffness objects, and other "wizard" type objects |
| `OrcaFlexVesselObject` | `ObjectType.Vessel` |
| `OrcaFlexTurbineObject` | `ObjectType.Turbine` |

### Data Access: GetData and SetData

The core mechanism for reading and writing object data is the `GetData` / `SetData` pair. Every data item on every object type is accessed through these methods, identified by a string data name.

```python
# Get a single value
azimuth = line.GetData("EndAAzimuth")

# Get multiple values at once
length, od, id = line.GetData(["Length", "OD", "ID"])

# Set a single value
line.SetData("EndBConnection", "Anchored")

# Set multiple values at once
line.SetData(["Length", "OD"], [120.0, 0.273])

# Indexed data items
sectionLength = line.GetData("Length", 1)      # Section 1 (0-based)
line.SetData("Length", 3, 25.0)                 # Set section 3 to 25.0
```

Python provides convenience attribute syntax as an alternative:

```python
# Non-indexed data
azimuth = line.EndAAzimuth
line.EndBConnection = "Anchored"

# Indexed data (0-based index after data name)
sectionLength = line.Length[1]
line.Length[3] = 25.0

# Model-level indexed data
model.general.StageDuration[3] = 23.6           # Stage 0 is Build-up
```

Data validation methods support discovery at runtime:

| Method | Returns | Description |
|--------|---------|-------------|
| `DataNameValid(dataName)` | `bool` | Whether the given name is a valid data item for this object type. |
| `DataNameRequiresIndex(dataName)` | `bool` | Whether the data item is indexed (requires an index argument). |
| `DataType(dataName)` | `DataType` enum | The type of the data item: `Double`, `Integer`, `IntegerIndex`, `Boolean`, `String`, or `Variable`. |
| `VariableDataType(dataName, index)` | `DataType` enum | For variable data items, whether the source is constant (`Double`) or variable (`String`). |

### The dataChange Context Manager (Python)

When making many data changes in sequence, wrap them in a `dataChange()` context to suppress intermediate model updates:

```python
with model.environment.dataChange():
    model.environment.SeabedType = "Profile"
    model.environment.SeabedProfileDistanceFromSeabedOrigin = numpy.linspace(0, 10000, 10001)
    model.environment.SeabedProfileDepth = numpy.full(10001, 100.0)
```

### Data State for Variation and Restart Models

When a Model is of type Variation or Restart, each data item tracks whether it has been changed from the parent model. The following methods are available on all objects:

| Method | Description |
|--------|-------------|
| `IsDefault(dataName, index)` | Returns `True` if the current value equals the default. |
| `HasChanged(dataName, index)` | Returns `True` if the value differs from the parent model or has been explicitly marked. |
| `IsMarkedAsChanged(dataName, index)` | Returns `True` if the data item is explicitly marked as changed. |
| `SetToDefault(dataName, index)` | Resets the item to its default value. |
| `SetToOriginalValue(dataName, index)` | Resets the item to the parent model's value. |
| `MarkAsChanged(dataName, index, value)` | Marks or unmarks the item as changed without altering the parent comparison. |

`IsDefault` and `SetToDefault` are available for all model types. The other methods are only meaningful for variation and restart models where data changes are tracked.

### Indexed Data Row Management

Many object data items are indexed as rows in a table (line sections, vessel type data, Morison element properties, etc.). The following methods manage row counts:

```python
count = line.Length.rowCount             # Number of sections
line.Length.rowCount = 10                # Set number of sections
line.Length.InsertRow(3)                 # Insert before section 3 (0-based)
line.Length.DeleteRow(2)                 # Delete section 2

# Append to end
count = curvedPlate.ProfileDiameter.rowCount
curvedPlate.ProfileDiameter.InsertRow(count)
```

### Group Structure

Objects in a Model are organized in a hierarchical group structure. Each object can navigate to its parent, children, and siblings:

| Property | Description |
|----------|-------------|
| `groupFirstChild` | First child object in the group, or `None`. |
| `groupNextSibling` | Next object at the same level, or `None`. |
| `groupPrevSibling` | Previous object at the same level, or `None`. |
| `groupParent` | Parent object in the group structure (get/set). |

```python
# Traverse children
for child in obj.GroupChildren(recurse=True):
    print(child.typeName)

# Move object in hierarchy
line.GroupMoveAfter(anotherLine)    # Same level, after target
line.GroupMoveBefore(anotherLine)   # Same level, before target
```

### Object Tags

Arbitrary string key-value pairs can be attached to objects for application-level tracking:

```python
# Mapping syntax
lineType.tags["key"] = "value"
val = lineType.tags["key"]
del lineType.tags["key"]

# Attribute syntax
lineType.tags.foo = "bar"
assert lineType.tags.foo == "bar"
del lineType.tags.foo
```

Tags persist when the model is saved and reloaded.

### Cloning

An object can be cloned individually or as part of a group:

```python
# Single-object clone
clone = source.CreateClone(name="CloneName", model=None)

# Multi-object clone (preferred -- also clones dependencies)
clones = model.CreateClones([obj1, obj2, obj3], model=targetModel)
```

`CreateClones` on the Model is the recommended approach because it handles dependency objects that must also be cloned.

### Panel Mesh Import

Vessel-type objects and some other hydrodynamic objects support importing panel meshes from external formats:

```python
obj.AssignWireFrameFromPanelMesh(
    filename, format, symmetry,
    importOrigin=None, wireFrameType=WireFrameType.Panels,
    scale=1, bodyNumber=1, importDryPanels=True
)
```

Supported formats: `WamitGdf`, `WamitFdf`, `WamitCsf`, `NemohDat`, `HydrostarHst`, `AqwaDat`, `SesamFem`, `GmshMsh`, `WavefrontObj`. Symmetry options: `none`, `XZ`, `YZ`, `XZYZ`.

## Result Extraction

After statics or dynamics have been run on the parent Model, each object can extract results for its specific output variables.

### Variable Enumeration

```python
# List all available time history variables
vars = obj.vars(resultType=ResultType.TimeHistory, objectExtra=None)

# Detailed info: VarName, VarUnits, FullName
details = obj.varDetails(resultType=ResultType.TimeHistory, objectExtra=None)
```

Some result variables require an `ObjectExtra` qualifier. Query requirements:

```python
ObjectExtraFieldRequired(varName, field)   # Check if a field is required
RequiredObjectExtraFields(varName)         # List all required fields
LineResultPoints(varName)                  # Where results are reported along a line
```

`LineResultPoints` returns: `None`, `WholeLine`, `Nodes`, `MidSegments`, `MidSegmentsAndEnds`, or `Ends`.

### Time History Extraction

```python
# Single variable
th = obj.TimeHistory("Effective Tension", period=Period(10, 20))

# Multiple variables (returns 2D numpy array, rows = time, columns = variables)
th = obj.TimeHistory(["Effective Tension", "Curvature"], period=Period(10, 20))

# Static result (shortcut for TimeHistory with StaticState period)
staticVal = obj.StaticResult("Effective Tension")
```

In the frequency domain, `TimeHistory` returns a synthesised time history with the static value added and sample interval from `FrequencyDomainSampleInterval`.

### Range Graphs (Lines Only -- via OrcaFlexLineObject)

```python
# Full range graph with statistics
rg = line.RangeGraph("Effective Tension", period=Period(10, 20))

# X-axis values only
x = line.RangeGraphXaxis("Effective Tension", arclengthRange=ArclengthRange(0, 500))
```

Range graph result objects include `X`, `Min`, `Max`, `Mean`, `StdDev`, `Upper`, and `Lower`. Frequency-domain whole-simulation range graphs also include `StaticValue` and optionally `MPM` (when `stormDurationHours` is specified).

### Spectral, Statistical, and Extrema Analysis

```python
# Spectral density (FFT in time domain; direct output in frequency domain)
spec = obj.SpectralDensity(varName, period, objectExtra, fundamentalFrequency)

# Extrema
ext = obj.AnalyseExtrema(varName, period, objectExtra)
# ext.Max, ext.Min, ext.IndexOfMax, ext.IndexOfMin

# Extreme statistics, linked statistics, time series statistics
extStats = obj.ExtremeStatistics(varName, period, objectExtra)
linkedStats = obj.LinkedStatistics(varNames, period, objectExtra)
tsStats = obj.TimeSeriesStatistics(varName, period, objectExtra)

# Rainflow counting
halfCycles = obj.RainflowHalfCycles(varName, period, objectExtra)
```

### Frequency Domain Results

```python
# Per-variable frequency domain results (model must be FD, simulation complete)
fd = obj.FrequencyDomainResults(varName, objectExtra)

# Most Probable Maximum: sigma * sqrt(2 * ln(T / Tz))
mpm = obj.FrequencyDomainMPM(varName, stormDurationHours, objectExtra)

# Raw complex-valued results for custom process combination
fdProcess = obj.FrequencyDomainResultsProcess(varName, objectExtra)
```

### Units Conversion

```python
factor = obj.UnitsConversionFactor("FF.LL")  # e.g., kN.m to model units
```

Base units: `LL` (length), `MM` (mass), `TT` (time), `FF` (force), `$S` (stress/pressure), `$E` (energy), `$P` (power).

### Report Generation

Reports are saved to disk (`.xlsx`, `.xls`, `.txt`, `.csv`) or to memory (`*Mem` variants):

| Method | Content |
|--------|---------|
| `SaveSummaryResults(filename)` | Object summary results |
| `SaveAddedMassDampingData(filename)` | Vessel type / multibody group added mass and damping |
| `SaveConnectionsReport(filename)` | Connections report |
| `SaveDetailedPropertiesReport(filename)` | Full detailed properties of the object |

## Relationships

- **Owned by Model**: Every `OrcaFlexObject` is contained within exactly one Model. Objects are accessed through `model.objects` or `model["Name"]`.
- **Subclass hierarchy**: `OrcaFlexObject` is the base. `OrcaFlexLineObject`, `OrcaFlexWizardObject`, `OrcaFlexVesselObject`, and `OrcaFlexTurbineObject` extend it with type-specific functionality.
- **Group structure**: Objects are organized in a tree hierarchy via `groupParent`, `groupFirstChild`, `groupNextSibling`, and `groupPrevSibling`. This structure is independent of object type.
- **ObjectExtra**: Some result variables require an `ObjectExtra` qualifier (e.g., "at End A", "for line type X") to fully specify which result is being requested.
- **Period**: Time-based result extraction methods accept `Period` objects to specify time windows or sub-ranges of the simulation.

## Common Workflows

### Pattern: Read, Modify, Run, Extract

```python
# 1. Access an object
line = model["MainRiser"]

# 2. Read current configuration
endAzimuth = line.EndAAzimuth
outerDiameter = line.OD

# 3. Modify data (use dataChange context for bulk updates)
with line.dataChange():
    line.Length[2] = 30.0
    line.EndBConnection = "Anchored"

# 4. Run calculation on parent model
model.CalculateStatics()

# 5. Extract results
tension = line.StaticResult("Effective Tension")
timeHistory = line.TimeHistory("Effective Tension", period=Period(5, 15))
```

### Pattern: Bulk Data Setup with dataChange

```python
with model.environment.dataChange():
    env.SeabedType = "Profile"
    env.SeabedProfileDistanceFromSeabedOrigin = distances
    env.SeabedProfileDepth = depths
```

### Pattern: Traverse Group Hierarchy

```python
def walk_group(obj, depth=0):
    print("  " * depth + obj.typeName)
    child = obj.groupFirstChild
    while child is not None:
        walk_group(child, depth + 1)
        child = child.groupNextSibling
```

### Pattern: Clone and Retarget

```python
# Clone a line and its line type(s) into a new model
clones = targetModel.CreateClones([sourceLine], model=targetModel)
newLine = clones[0]
newLine.EndAAzimuth = 90.0  # Modify clone independently
```

## Gotchas and Notes

- **Handle ownership**: C API object handles are owned by the Model. Do not call `C_DestroyModel` while holding a handle to one of its objects. In Python and MATLAB, objects keep the Model alive via reference counting -- the Model will not be garbage collected while objects referencing it exist.
- **Indexing is 0-based**: All indexed data access (`GetData`, `SetData`, `InsertDataRow`, `DeleteDataRow`) uses 0-based indices. For example, line section 1 is accessed at index 0. Stage 0 is the Build-up stage in the model's `StageDuration` array.
- **Variable data sources**: When a data item is of type `Variable`, it may reference an external variable data source. Changing its value to a constant requires setting the variable data type to `DataType.Double` and assigning a numeric value -- or using `DeleteUnusedVariableDataSources()` on the Model.
- **Frequency domain preconditions**: `FrequencyDomainResults`, `FrequencyDomainMPM`, and `FrequencyDomainResultsProcess` require the model to be configured for frequency domain dynamics and in simulation-complete state.
- **Range graph period for line payout**: When a line has non-zero payout, the `period` argument to `RangeGraph` and `RangeGraphXaxis` is required (not optional) because the arc length range varies with time.
- **Cloning dependencies**: `CreateClone()` on an individual object does not automatically clone dependency objects (e.g., line types used by a line). Use `model.CreateClones()` with a list of objects to clone the full dependency graph.
- **Tags are strings**: Tag keys and values must be strings. Tags are stored with the model and survive save/reload cycles.
- **ObjectExtra fields**: Calling a result method with an incomplete or missing `ObjectExtra` (when one is required) produces an error. Always query `RequiredObjectExtraFields(varName)` first when dealing with an unfamiliar result variable.
- **32-bit Python dynamics progress handler**: On 32-bit Python 3.8 through 3.11, assigning a `dynamicsProgressHandler` on the Model can cause a crash. This does not affect 64-bit Python.

## See Also

- [[Model.md]] -- the parent container that owns and manages all objects
- [[OrcaFlexLineObject.md]] -- line-specific subclass with range graph and SHEAR7/VIVA methods
- [[../../orcfxapi/structs/TOrcFxAPIHandle.md]] -- the opaque C handle type used for both models and objects
- [[../../orcfxapi/python/OrcaFlexObject.md]] -- full Python reference source-summary for OrcaFlexObject
- [[../../orcfxapi/python/OrcaFlexLineObject.md]] -- full Python reference source-summary for the line subclass
- [[../../orcfxapi/python/Model.md]] -- Python Model class reference (object creation, enumeration, batch operations)
- [[../../orcfxapi/matlab/ofxModel.md]] -- MATLAB ofxModel class reference (object creation via ofxObject)
