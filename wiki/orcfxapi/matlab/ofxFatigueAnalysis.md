---
title: "MATLAB reference: ofxFatigueAnalysis"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxFatigueAnalysis([filename][, threadCount])"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxFatigueAnalysis.htm"
source_hash: "b9b2279e997b2a1f14d43ebda7493b07cacc37a7.html"
topics: [matlab, fatigue, analysis, calculation]
related_functions: ["ofx.md"]
---
# MATLAB reference: ofxFatigueAnalysis

## Description
The class `ofxFatigueAnalysis` is the MATLAB interface to the OrcaFlex Fatigue Analysis functions. Encapsulates: `C_CreateFatigue`, `C_CalculateFatigue`, `C_GetFatigueOutput`, `C_LoadFatigue`, `C_SaveFatigue`, `C_DestroyFatigue`.

To perform a fatigue analysis, an `ofxFatigueAnalysis` object must first be created by calling the constructor. Fatigue data items are set in the same way as data items are set for model objects. Some indexed data items (e.g. S-N Curve, T-N Curve) themselves contain indexed data — the parent curve must first be selected before its associated data can be set:

```matlab
fatigue.SelectedSNCurve = 'SNCurve2'
```

## Construction
```matlab
fatigue = ofxFatigueAnalysis([filename][, threadCount])
```
Creates a new OrcaFlex fatigue analysis object by calling `C_CreateFatigue`. If `filename` is specified, opens this file. Optional `threadCount` specifies processing threads.

## Properties

| Name | Description |
|------|-------------|
| latestFileName | Name of file most recently loaded or saved. Can be assigned to. |
| threadCount | Number of processing threads for calculation. |
| progressHandler | Progress callback during fatigue calculation. Signature: `function cancel = FatigueProgress(fatigueObj, progress)`. |

## Methods

### Calculate
```matlab
Calculate([resultsFileName])
```
Performs the fatigue calculation. If `resultsFileName` is specified, saves results (`.txt`, `.xlsx`, `.xls`, `.csv`). Calls `C_CalculateFatigue`.

### Load / LoadMem
```matlab
Load(filename)
LoadMem(buffer[, dataFileType])
```
Load fatigue analysis from file or memory buffer. `dataFileType` can be `ofx.dftBinary` or `ofx.dftText`.

### Save / SaveMem
```matlab
Save(filename)
result = SaveMem([dataFileType])
```
Save fatigue analysis to file or memory buffer.

### Results properties
`outputPointDetails`, `theta`, `loadCaseDamage`, `overallDamage`, `bins`, `loadCaseCycleRate`, `combinedCycleRate` — return fatigue analysis output. See `C_GetFatigueOutput` for structure details.

## See Also
- [[ofx.md]] — static utility class
