---
title: "Python reference: WaveScatter"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,WaveScatter.htm"
toc_path: "Python interface|Python reference"
source_hash: "d290032752008347e9d8fae42d2b353e40c72b5f.html"
topics: ["python", "api", "reference", "wave-scatter", "environment", "fatigue"]
entities_referenced: ["WaveScatter", "TWaveScatterBin"]
concepts_referenced: ["python-interface", "wave-scatter-analysis"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Objectdata.md"]
last_ingested: "2026-05-05"
---
# Python reference: WaveScatter

## Summary
`WaveScatter` is the Python interface to the OrcaFlex wave scatter analysis. It encapsulates 6 C API functions for creating, loading, saving, and querying wave scatter data, plus generating automation files (batch scripts, text data files, fatigue analysis files). Data items use the same attribute-style syntax as model objects.

### Encapsulated C API Functions
- `C_CreateWaveScatter`
- `C_LoadWaveScatter`
- `C_SaveWaveScatter`
- `C_GetWaveScatterTable`
- `C_SaveWaveScatterAutomationFiles`
- `C_DestroyWaveScatter`

## Key Content

### Construction
```python
WaveScatter(filename=None)
```
Creates a new wave scatter object via `C_CreateWaveScatter`. If `filename` is provided, opens that file after creation.

### Attributes and methods

#### latestFileName
Name of file most recently loaded or saved. Can be assigned to for providing a root for relative paths when loading memory files.

#### Load / LoadMem
```python
Load(filename)
LoadMem(buffer, dataFileType=DataFileType.Binary)
```
Loads an existing OrcaFlex wave scatter file from disk or memory buffer. `dataFileType` can be `DataFileType.Binary` or `DataFileType.Text`.

#### Save / SaveMem
```python
Save(filename)
SaveMem(dataFileType=DataFileType.Binary)
```
Saves data to file or returns as `bytearray`.

#### scatterTable
Returns an object containing the calculated regular wave scatter table with attributes:
- `Tbins`: list of objects with same attributes as `TWaveScatterBin` (period bins)
- `Hbins`: list of objects with same attributes as `TWaveScatterBin` (height bins)
- `Occurrences`: 2D numpy array — rows = height bins, columns = period bins
- `TotalProbability`: total probability covered by the regular wave bins

#### SaveBatchScript
```python
SaveBatchScript(filename)
```
Saves a batch script file.

#### SaveTextDataFiles
```python
SaveTextDataFiles(path)
```
Saves text data files to the specified directory.

#### SaveFatigueAnalysisFile
```python
SaveFatigueAnalysisFile(filename, loadCaseSimulationPath="")
```
Saves a fatigue analysis file. `loadCaseSimulationPath` defines the directory containing load case simulation files for relative path generation.

### Data Item Access
Data items are set using the same attribute-style syntax as model objects (see [[Pythoninterface,Objectdata.md|Python interface: Object data]]). Data item names are obtained from the Wave Scatter Analysis data form by selecting the data item and pressing F7 or using the popup menu **data names**.

## Cross-References
- [[Pythoninterface,Objectdata.md|Python interface: Object data]] — data setting conventions used by WaveScatter
- C API struct: `TWaveScatterBin`
