---
title: "MATLAB reference: ofxObject"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxObject"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxObject.htm"
source_hash: "53f4c18d2f16dd23013bf6bd6a7608abbbef0b7b.html"
topics: [matlab, object, data, results]
related_functions: ["ofxModel.md", "ofxLineObject.md", "ofxVesselObject.md", "ofx.md", "ofxLinkedStatistics.md", "ofxExtremeStatistics.md"]
---
# MATLAB reference: ofxObject

## Description
The class `ofxObject` is the MATLAB interface representation of an OrcaFlex model object such as a vessel, line type or buoy.

Some objects are represented by subclasses:
- Lines: `ofxLineObject`
- Line types and bend stiffness variable data items: `ofxWizardObject`
- Vessels: `ofxVesselObject`

## Construction
```matlab
buoy = model('Buoy1')                                  % Existing object
linetype = model.CreateObject(ofx.otLineType, 'lt2')   % Create new object
```

## Properties

| Name | Description |
|------|-------------|
| modelHandle | Handle of the parent model. |
| handle | Handle of this object instance. |
| type | Numeric value identifying the object type. |
| typeName | Name of the object type. Calls `C_GetObjectTypeName`. |
| groupFirstChild | First child in model's group structure. |
| groupNextSibling | Next sibling in group structure. |
| groupPrevSibling | Previous sibling in group structure. |
| groupParent | Get/set parent in group structure. |
| HasTags | Boolean, whether object supports tags. |

## Methods

### Data access
- **DataNameValid(dataname)** — returns `True` if data name is valid. Calls `C_GetDataType`.
- **DataNameRequiresIndex(dataname)** — returns `True` if indexed data.
- **DataType(dataname)** — returns data type: `dtDouble`, `dtInteger`, `dtIntegerIndex`, `dtBoolean`, `dtString`, or `dtVariable`.
- **VariableDataType(dataname, index)** — returns `dtDouble` (constant) or `dtString` (variable) for variable data items.
- **GetData(dataname[, index])** / **SetData(dataname, value[, index])** — get/set data values. Convenient alternative: use data name as property, e.g. `line.EndAAzimuth`, `line.Length(2)`.

### Data state (variation/restart models)
- **IsDefault(dataName, index)** — returns boolean if value equals default.
- **HasChanged(dataName, index)** — returns boolean if value changed from parent.
- **IsMarkedAsChanged(dataName, index)** — returns boolean if explicitly marked changed.
- **SetToDefault(dataName, index)** — sets data to default.
- **SetToOriginalValue(dataName, index)** — sets data to parent value.
- **MarkAsChanged(dataName, index, value)** — marks/unmarks data as changed.

### Row operations
- **InsertDataRow(indexedDataname, index)** — inserts row before `index`. Alternative: `line.Length.InsertRow(4)`.
- **DeleteDataRow(indexedDataname, index)** — deletes row. Alternative: `line.Length.DeleteRow(3)`.

### Tags
- **GetTag(name[, default])** / **GetTags** / **SetTag(name, value)** / **DeleteTag(name)** / **HasTag(name)** / **TagCount** / **ClearTags**.

### Cloning
- **CreateClone([name][, model])** — creates a clone of the object. Uses `C_CreateClone2`.

### Wire frame
- **AssignWireFrameFromPanelMesh(filename, format, symmetry[, importOrigin][, wireFrameType][, scale][, bodyNumber][, importDryPanels])** — imports panel mesh and sets wire frame drawing data.

### Results query
- **vars([resultType][, objectExtra])** — returns cell array of result variable names.
- **varDetails([resultType][, objectExtra])** — returns 2D cell array: variable names, units, full names.
- **ObjectExtraFieldRequired(varName, field)** — checks if a results variable requires a particular object extra field.
- **RequiredObjectExtraFields(varName)** — list of required object extra fields.
- **LineResultPoints(varName)** — where results are reported along a line/blade/element.
- **UnitsConversionFactor(units)** — scaling factor between model units and SI.

### Time history results
- **TimeHistory(varNames[, period][, objectExtra])** — returns time histories.
- **StaticResult(varNames[, objectExtra])** — static state result.
- **TimeHistoryCollated(varNames[, period][, objectExtra][, restartModels])** — collated time histories.

### Spectral results
- **SpectralDensity(varName[, period][, objectExtra][, fundamentalFrequency])** — returns spectral density (X, Y arrays).
- **SpectralResponseRAO(varName[, objectExtra])** — returns spectral response RAO.

### Time history summaries
- **EmpiricalDistribution(varName[, period][, objectExtra])** — returns value and distribution arrays.
- **RainflowHalfCycles(varName[, period][, objectExtra])** — ordered rainflow half-cycle ranges.
- **UnorderedRainflowHalfCycles(varName[, period][, objectExtra])** — unordered half-cycle ranges.
- **RainflowAssociatedMean(varName[, period][, objectExtra])** — structure with `HalfCycleRange`, `AssociatedMean`, `Rratio`.
- **CycleHistogramBins(varName[, period][, objectExtra][, binSize])** — binned rainflow cycles (fields: `Value`, `Count`).

### Extrema
- **AnalyseExtrema(varName[, period][, objectExtra])** — returns structure: `Max`, `Min`, `IndexOfMax`, `IndexOfMin`.

### Statistics
- **LinkedStatistics(varNames[, period][, objectExtra])** — returns `ofxLinkedStatistics` object.
- **ExtremeStatistics(varName[, period][, objectExtra])** — returns `ofxExtremeStatistics` object.
- **TimeSeriesStatistics(varName[, period][, objectExtra])** — returns structure (fields of `TTimeSeriesStatistics`).

### Frequency domain
- **FrequencyDomainResults(varName[, objectExtra])** — returns structure (fields of `TFrequencyDomainResults`).
- **FrequencyDomainMPM(varName, stormDurationHours[, objectExtra])** — calculates MPM as $\sigma[2\ln(T/T_z)]^{1/2}$.
- **FrequencyDomainResultsProcess(varName, objectExtra=None)** — returns frequency domain results as process.

### Spreadsheets
- **SaveSummaryResults(filename[, abbreviated])** — saves summary results.
- **SaveAddedMassDampingData(filename)** — saves added mass and damping for vessel/multibody group type.
- **SaveConnectionsReport(filename)** — saves connections report.

### Group operations
- **GroupMoveAfter(target)** — moves object after target in group structure.
- **GroupMoveBefore(target)** — moves object before target in group structure.

## See Also
- [[ofxModel.md]] — parent model
- [[ofxLineObject.md]] — line subclass
- [[ofxVesselObject.md]] — vessel subclass
- [[ofx.md]] — static helper class
- [[ofxLinkedStatistics.md]] — linked statistics class
- [[ofxExtremeStatistics.md]] — extreme statistics class
