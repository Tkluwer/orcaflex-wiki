---
title: "Python reference: OrcaFlexObject"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,OrcaFlexObject.htm"
toc_path: "Python interface|Python reference"
source_hash: "03f1292d256640823e57c6c01d94b66ed4b4211b.html"
topics: ["python", "api", "reference", "object", "data", "results"]
entities_referenced: ["OrcaFlexObject", "OrcaFlexLineObject", "OrcaFlexWizardObject", "OrcaFlexVesselObject", "OrcaFlexTurbineObject", "ObjectExtra", "Period", "ExtremeStatistics", "LinkedStatistics"]
concepts_referenced: ["python-interface", "indexed-data", "time-history-extraction", "range-graphs", "frequency-domain", "extreme-statistics", "data-change-context", "tagging", "panel-mesh"]
related_pages: ["orcfxapi/python/Model.md", "orcfxapi/python/OrcaFlexLineObject.md", "orcfxapi/python/OrcaFlexVesselObject.md", "orcfxapi/python/ObjectExtra.md", "orcfxapi/python/Period.md"]
last_ingested: "2026-05-05"
---
# Python reference: OrcaFlexObject

## Summary
`OrcaFlexObject` is the Python interface representation of an OrcaFlex model object (vessel, line type, buoy, etc.). Subclasses include `OrcaFlexLineObject` (lines), `OrcaFlexWizardObject` (line types, bend stiffness), `OrcaFlexVesselObject` (vessels), and `OrcaFlexTurbineObject` (turbines). Covers data access, group structure navigation, result extraction (time histories, range graphs, frequency domain, statistics), and reporting.

## Key Content

### Construction
```python
buoy = model["Buoy1"]  # Existing object
linetype = model.CreateObject(ObjectType.LineType, "linetype2")  # New object
```

### Properties
| Property | Description |
|----------|-------------|
| `modelHandle` | Handle of parent model |
| `handle` | Object's C API handle |
| `type` | Numeric object type identifier (from `TObjectInfo`) |
| `typeName` | String name of object type |
| `groupFirstChild` | First child in group structure |
| `groupNextSibling` | Next sibling in group structure, or `None` |
| `groupPrevSibling` | Previous sibling in group structure, or `None` |
| `groupParent` | Parent in group structure (get/set) |

### Group Structure Methods
```python
GroupChildren(recurse=True)     # Generator iterating over children
GroupMoveAfter(target)          # Move to same level, after target
GroupMoveBefore(target)         # Move to same level, before target
```

### Data Access — Validation & Type
```python
DataNameValid(dataName)         # True if data name valid for this object
DataNameRequiresIndex(dataName) # True if data item is indexed
DataType(dataName)              # Returns DataType.Double, .Integer, .IntegerIndex, .Boolean, .String, or .Variable
VariableDataType(dataName, index)  # Returns DataType.Double (constant) or .String (variable)
```

### Data Access — Get/Set
```python
GetData(dataNames, index)       # Single name → single value; list of names → list of values
SetData(dataNames, index, values)  # Single name/value or multiple names/values

# Convenience attribute syntax:
azimuth = line.EndAAzimuth      # Non-indexed
sectionLength = line.Length[1]  # Indexed (0-based)
line.EndBConnection = "Anchored"  # Set non-indexed
model.general.StageDuration[3] = 23.6  # Set indexed (Stage 0 = Build-up)
```

### dataChange Context Manager
```python
with env.dataChange():
    env.SeabedType = "Profile"
    env.SeabedProfileDistanceFromSeabedOrigin = numpy.linspace(0, 10000, 10001)
    env.SeabedProfileDepth = numpy.fill(10001, 100)
```
Suppresses model updates during data entry for improved speed.

### Data State (Variation/Restart Models)
```python
IsDefault(dataName, index)           # Current value equals default?
HasChanged(dataName, index)          # Changed from parent or marked?
IsMarkedAsChanged(dataName, index)   # Explicitly marked as changed?
SetToDefault(dataName, index)        # Reset to default
SetToOriginalValue(dataName, index)  # Reset to parent model value
MarkAsChanged(dataName, index, value) # Mark/unmark as changed
```
`IsDefault`/`SetToDefault` available for all model types. Others only for variation/restart models where data changes are tracked.

### Indexed Data Row Management
```python
GetDataRowCount(indexedDataName)     # Returns row count
SetDataRowCount(indexedDataName, rowCount)  # Sets row count
InsertDataRow(indexedDataName, index)  # Insert before row (add at end if index == rowCount)
DeleteDataRow(indexedDataName, index)  # Delete specified row

# Convenience syntax:
numOfRows = line.Length.rowCount
line.Length.rowCount = 10
line.Length.InsertRow(3)   # Zero-based: before section 4
line.Length.DeleteRow(2)   # Zero-based: delete section 3
numOfRows = curvedPlate.ProfileDiameter.rowCount
curvedPlate.ProfileDiameter.InsertRow(numOfRows)  # Append to end
```

### Object Tags
```python
# Mapping syntax:
lineType.tags["foo"] = "bar"
assert lineType.tags["foo"] == "bar"
del lineType.tags["foo"]
assert not "foo" in lineType.tags

# Attribute syntax:
lineType.tags.foo = "bar"
assert lineType.tags.foo == "bar"
del lineType.tags.foo
```

### Panel Mesh Import
```python
AssignWireFrameFromPanelMesh(filename, format, symmetry, importOrigin=None, wireFrameType=WireFrameType.Panels, scale=1, bodyNumber=1, importDryPanels=True)
```
Imports panel mesh and sets wire frame drawing data. Supports 9 formats (WamitGdf, WamitFdf, WamitCsf, NemohDat, HydrostarHst, AqwaDat, SesamFem, GmshMsh, WavefrontObj). `symmetry`: `none`, `XZ`, `YZ`, `XZYZ`.

### Cloning
```python
clone = source.CreateClone(name=None, model=None)
```
For cloning multiple objects (including dependencies), prefer `model.CreateClones()`.

### Result Variables Enumeration
```python
vars(resultType=ResultType.TimeHistory, objectExtra=None)
varDetails(resultType=ResultType.TimeHistory, objectExtra=None)
```
`vars` returns list of variable names. `varDetails` returns objects with `VarName`, `VarUnits`, `FullName` attributes.

```python
ObjectExtraFieldRequired(varName, field)    # Check if field required
RequiredObjectExtraFields(varName)          # List all required object extra fields
LineResultPoints(varName)                   # Where results are reported along line/blade/Morison element
```
Returns: `None`, `WholeLine`, `Nodes`, `MidSegments`, `MidSegmentsAndEnds`, `Ends`.

```python
UnitsConversionFactor(units)  # SI ↔ model units scaling factor
```
Units string format: `"LL^2"` (area), `"FF.LL"` (moment), `"MM.LL^-3"` (density). Base units: `LL` (length), `MM` (mass), `TT` (time), `FF` (force), `$S` (stress/pressure), `$E` (energy), `$P` (power).

### Time History
```python
TimeHistory(varNames, period=None, objectExtra=None)
```
- Single varName → single time history; list → 2D numpy array (rows=time, columns=variables)
- Time domain: uses `C_GetTimeHistory2`
- Frequency domain: synthesised time history with static value added, sample interval from `FrequencyDomainSampleInterval`

```python
StaticResult(varNames, objectExtra=None)  # Equivalent to TimeHistory with StaticState period
TimeHistoryCollated(varNames, period, objectExtra, restartModels)  # Collated across restart models
```

### Time History Summaries
```python
SpectralDensity(varName, period, objectExtra, fundamentalFrequency)
  # Time domain: FFT from time history. fundamentalFrequency overrides model data.
  # Frequency domain: Direct output from FD solution (period/fundamentalFrequency not needed).
  # Returns object with X, Y attributes.

EmpiricalDistribution(varName, period, objectExtra)
  # Returns object with X (result value) and Y (distribution)

RainflowHalfCycles(varName, period, objectExtra)      # Ordered half-cycle ranges
UnorderedRainflowHalfCycles(varName, period, objectExtra)  # Unordered
RainflowAssociatedMean(varName, period, objectExtra)  # Object with HalfCycleRange, AssociatedMean, Rratio
CycleHistogramBins(varName, period, objectExtra, binSize)  # Tuple of {Value, Count} objects
```

### Extrema & Statistics
```python
AnalyseExtrema(varName, period, objectExtra)
  # Returns object with: Max, Min, IndexOfMax, IndexOfMin

ExtremeStatistics(varName, period, objectExtra)  # Returns ExtremeStatistics object
LinkedStatistics(varNames, period, objectExtra)   # Returns LinkedStatistics object
TimeSeriesStatistics(varName, period, objectExtra)  # Returns TimeSeriesStats (TTimeSeriesStatistics attributes)
```

### Frequency Domain
```python
FrequencyDomainResults(varName, objectExtra)
  # Returns object with TFrequencyDomainResults attributes
  # Model must be FD, simulation complete state

FrequencyDomainMPM(varName, stormDurationHours, objectExtra)
  # Returns σ[2ln(T/Tz)]^½

FrequencyDomainResultsProcess(varName, objectExtra)
  # Returns numpy array of complex values
  # For combining processes and passing to Model.FrequencyDomainResultsFromProcess etc.
```

### Report Generation
All support .xlsx, .xls, .txt, .csv based on file extension. Memory variants (`*Mem`) available.

| Method | Description |
|--------|-------------|
| `SaveSummaryResults(filename, abbreviated=True)` | Object summary results |
| `SaveAddedMassDampingData(filename)` | Vessel type/multibody group data |
| `SaveConnectionsReport(filename)` | Connections report |
| `SaveDetailedPropertiesReport(filename)` | Detailed object properties |
