---
title: "Python reference: FatigueAnalysis"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,FatigueAnalysis.htm"
toc_path: "Python interface|Python reference"
source_hash: "d93959b0a6cb1eaa240f2db927803cab902adb91.html"
topics: ["python", "api", "reference", "fatigue"]
entities_referenced: ["FatigueAnalysis"]
concepts_referenced: ["python-interface", "fatigue-analysis"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Objectdata.md"]
last_ingested: "2026-05-05"
---
# Python reference: FatigueAnalysis

## Summary
`FatigueAnalysis` is the Python interface to the OrcaFlex fatigue analysis post-processor. It encapsulates the C API functions for creating, loading, calculating, saving, and destroying fatigue analyses. Fatigue data items are set using the same attribute-style syntax as model objects, with support for nested indexed data (e.g., S-N curves and T-N curves).

## Key Content

### Encapsulated C API Functions
- `C_CreateFatigue`
- `C_CalculateFatigue`
- `C_GetFatigueOutput`
- `C_LoadFatigue`
- `C_LoadFatigueMem`
- `C_SaveFatigue`
- `C_SaveFatigueMem`
- `C_DestroyFatigue`

### Construction
```python
FatigueAnalysis(filename=None, threadCount=None)
```
Creates a new fatigue analysis object via `C_CreateFatigue`. If `filename` is specified, the file is opened after creation. The optional `threadCount` parameter specifies the number of processing threads; if omitted, defaults to the number of processing cores.

### Attributes and methods

#### latestFileName
The name of the file most recently loaded or saved. Can also be assigned to — this is sometimes necessary when loading memory files to provide a root for relative paths.

#### threadCount
Gets and sets the number of processing threads used for calculation.

#### progressHandler
A progress function for callbacks during fatigue calculation:
```python
def FatigueProgress(fatigue, progress)
```
Where `fatigue` is the `FatigueAnalysis` object and `progress` is a string indicating current state. Return `False` to continue or `True` to cancel.

#### Calculate
```python
Calculate(resultsFileName=None)
```
Performs the fatigue calculation. If `resultsFileName` is specified, results are saved to that file (`.txt`, `.xlsx`, `.xls`, or `.csv`). Calls `C_CalculateFatigue`.

#### Load
```python
Load(filename)
```
Loads an existing OrcaFlex fatigue file.

#### LoadMem
```python
LoadMem(buffer, dataFileType=DataFileType.Binary)
```
Loads a fatigue analysis from a `bytes` or `bytearray` instance. `dataFileType` can be `DataFileType.Binary` or `DataFileType.Text`.

#### Save
```python
Save(filename)
```
Saves the fatigue analysis data to an OrcaFlex fatigue file. If results are available, they are saved within the file.

#### SaveMem
```python
SaveMem(dataFileType=DataFileType.Binary)
```
Saves the fatigue analysis, returning it as a `bytearray` object.

#### Output Properties
`outputPointDetails`, `theta`, `loadCaseDamage`, `overallDamage`, `bins`, `loadCaseCycleRate`, `combinedCycleRate` — return fatigue analysis output as numpy arrays. For structure and dimensions, refer to `C_GetFatigueOutput`.

### Setting Nested Indexed Data
Some indexed data items contain nested indexed data (e.g., S-N Curve, T-N Curve). The parent curve must first be selected by name or index:
```python
fatigue.SelectedSNCurve = "SNCurve2"
```
Subsequent calls to set S-N curve data items apply to `"SNCurve2"` until the selected curve is changed.

## Cross-References
- [[Pythoninterface,Objectdata.md|Python interface: Object data]] — data setting conventions
