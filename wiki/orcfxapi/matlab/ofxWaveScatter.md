---
title: "MATLAB reference: ofxWaveScatter"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxWaveScatter([filename])"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxWaveScatter.htm"
source_hash: "7e878fa3cf181d4072215affce0dc1ca73304c0a.html"
topics: [matlab, wave-scatter, analysis]
related_functions: ["ofx.md"]
---
# MATLAB reference: ofxWaveScatter

## Description
The class `ofxWaveScatter` is the MATLAB interface to the OrcaFlex wave scatter analysis. Encapsulates: `C_CreateWaveScatter`, `C_LoadWaveScatter`, `C_SaveWaveScatter`, `C_GetWaveScatterTable`, `C_SaveWaveScatterAutomationFiles`, `C_DestroyWaveScatter`.

To perform a wave scatter analysis, create an `ofxWaveScatter` object by calling the constructor. Data items may be set or modified before using `scatterTable` to obtain the regular wave scatter table. Automation files associated with a regular wave scatter can be created by calling `SaveBatchScript()`, `SaveTextDataFiles()` or `SaveFatigueAnalysisFile()`.

Data items are set in the same way as for model objects. Data item names are obtained from the Wave Scatter Analysis data form by selecting the data item and pressing F7.

## Construction
```matlab
scatter = ofxWaveScatter([filename])
```
Creates a new OrcaFlex wave scatter object via `C_CreateWaveScatter`. If `filename` is specified, opens this file.

## Properties and methods

### latestFileName
Name of file most recently loaded or saved. Can also be assigned to provide a root for relative paths.

### Load / LoadMem
```matlab
Load(filename)
LoadMem(buffer[, dataFileType])
```
Load wave scatter data from file or memory buffer. `dataFileType`: `ofx.dftBinary` (default) or `ofx.dftText`.

### Save / SaveMem
```matlab
Save(filename)
result = SaveMem([dataFileType])
```
Save wave scatter data to file or memory buffer.

### scatterTable
Property returning a structure containing the calculated regular wave scatter table:
- `Tbins`: structure array describing period bins (fields from `TWaveScatterBin`).
- `Hbins`: structure array describing height bins (fields from `TWaveScatterBin`).
- `Occurrences`: array of occurrence counts. Rows = height bins, columns = period bins.
- `TotalProbability`: total probability covered by the regular wave bins.

### SaveBatchScript
```matlab
SaveBatchScript(filename)
```
Saves a batch script file.

### SaveTextDataFiles
```matlab
SaveTextDataFiles(path)
```
Saves text data files to the specified directory.

### SaveFatigueAnalysisFile
```matlab
SaveFatigueAnalysisFile(filename[, loadCaseSimulationPath])
```
Saves a fatigue analysis file. If `loadCaseSimulationPath` is specified, it defines the directory containing load case simulation files for relative paths.

## See Also
- [[ofx.md]] — static utility class
