---
title: "Python reference: OrcFxAPI module"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,OrcFxAPImodule.htm"
toc_path: "Python interface|Python reference"
source_hash: "53fe71e8b2c3643cc1c1f31fe9bc872251f59782.html"
topics: ["python", "api", "reference", "module", "top-level"]
entities_referenced: ["Model", "OrcaFlexObject", "MoveObjectSpecification", "MoveObjectPoint", "SolveEquationParameters", "ExtremeStatisticsSpecification", "ExtremeStatisticsQuery"]
concepts_referenced: ["python-interface", "special-values", "panel-mesh", "mooring-stiffness", "extreme-statistics", "licence-handling"]
related_pages: ["orcfxapi/python/Model.md", "orcfxapi/python/OrcaFlexObject.md"]
last_ingested: "2026-05-05"
---
# Python reference: OrcFxAPI module

## Summary
The `OrcFxAPI` module encapsulates access to the OrcaFlex C API from Python. This reference covers all module-level functions: vector constructors, version/location queries, library policies, file type detection, special OrcaFlex values, object manipulation utilities, mooring stiffness calculation, panel mesh I/O, equation solving, multiple time history extraction, extreme statistics helpers, time series analysis functions, module control, and licence handling.

## Key Content

### Vector Constructors
```python
Vector(x, y, z)     # or Vector(sequence) — equivalent to C API TVector (3 values)
Vector2(x, y, z)    # or Vector2(sequence) — equivalent to C API TVector2 (2 values)
```

### Version & Location
```python
DLLVersion()    # Returns version string of loaded OrcaFlex DLL
DLLLocation()   # Returns full path to loaded OrcaFlex DLL
```

### File Information
```python
FileCreatorVersion(filename)    # OrcaFlex version used to create file
BinaryFileType(filename)        # Returns FileType.DataFile, .StaticStateSimulationFile, or .DynamicSimulationFile
RestartParentFileName(filename) # Parent file name for restart analysis, or None
```

### Library Policy
```python
SetLibraryPolicy(name, value=None)  # Module-wide policies per C_SetLibraryPolicy
```

### OrcaFlex Special Values
```python
OrcinaDefaultReal()     # "~" for real values
OrcinaDittoReal()       # Ditto marker
OrcinaInfinity()        # Infinity
OrcinaUndefinedReal()   # Undefined
OrcinaNullReal()        # Null
OrcinaDefaultWord       # Integer "~" value
```

### Object Utilities
```python
MoveObjects(specification, points)  # Move selected objects wizard functionality
CompoundProperties(objects, referenceObject, referencePoint)  # Overall properties for collection of objects
ExchangeObjects(object1, object2)   # Re-order objects in model
CalculateMooringStiffness(vessels)  # Returns 6N×6N numpy array (N = vessel count)
```

### Panel Mesh I/O
```python
ReadPanelMesh(filename, format, scale=1, bodyNumber=1, importDryPanels=True)
```
Returns object with `panels` (numpy array of vertices) and `symmetry`. Supports 9 formats: WamitGdf, WamitFdf, WamitCsf, NemohDat, HydrostarHst, AqwaDat, SesamFem, GmshMsh, WavefrontObj.

```python
SaveWamitGdfPanelMesh(filename, panels, header, ulen, grav, isX, isY)
SaveWamitGdfPanelMeshMem(panels, header, ulen, grav, isX, isY)
```
Panels array shape: `(N, 4, 3)` where N is panel count.

### Equation Solving
```python
SolveEquation(calcY, initialX, targetY, params=None)
```
Solves `Y(X) = targetY`. `calcY` is user-defined function. `params` is optional `SolveEquationParameters`. **Warning**: 32-bit Python 3.8-3.12 bug causes crash.

### Multiple Time History Extraction
```python
spec = TimeHistorySpecification(modelObject, varName, objectExtra=None)
values = GetMultipleTimeHistories(specification, period=None)
```
More efficient than multiple individual `TimeHistory` calls. Returns 2D numpy array (rows = time, columns = variables).

```python
GetMultipleTimeHistoriesCollated(specification, period, restartModels)
```
Collated version across restart models.

### Extreme Statistics Helpers
```python
RayleighStatisticsSpecification(ExtremesToAnalyse=DistributionTail.Upper)
LikelihoodStatisticsSpecification(Distribution, Threshold, DeclusterPeriod, ExtremesToAnalyse)
RayleighStatisticsQuery(StormDurationHours, RiskFactor)
LikelihoodStatisticsQuery(StormDurationHours, ConfidenceLevel)
```

### Direct Time Series Functions
These functions can be called directly on arrays rather than through `OrcaFlexObject` methods:
```python
EmpiricalDistribution(values)
RainflowHalfCycles(values)
UnorderedRainflowHalfCycles(values)
RainflowAssociatedMean(values)
Rratio(range, associatedMean)
SpectralDensity(times, values, fundamentalFrequency=None)
CycleHistogramBins(halfCycleRanges, binSize=None)
AnalyseExtrema(values)
FindLocalExtrema(values)
TimeSeriesStatistics(values, sampleInterval)
```

### Frequency Domain
```python
FrequencyDomainMPM(stormDuration, StdDev, Tz)
```
Returns σ[2ln(T/T_z)]^(½) — Rayleigh extremes MPM.

### Module Control
```python
DisableModule(Module)  # e.g., OptionalModule.Dynamics; must be called before creating a model
```

### Licence Handling
```python
RegisterLicenceNotFoundHandler(handler)
```
Registers callback for periodic licence check failures. Handler receives `LicenceReconnectionAction` values (`Begin`, `Continue`, `End`) and returns `True` to retry or `False` to give up.
