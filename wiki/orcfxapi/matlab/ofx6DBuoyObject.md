---
title: "MATLAB reference: ofx6DBuoyObject"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofx6DBuoyObject < ofxObject"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofx6DBuoyObject.htm"
source_hash: "36ccac2bed8381abfc620b6b7759b0085ebbfd68.html"
topics: [matlab, 6d-buoy, object]
related_functions: ["ofxObject.md", "ofxModel.md"]
---
# MATLAB reference: ofx6DBuoyObject

## Description
The class `ofx6DBuoyObject` is the MATLAB interface representation of an OrcaFlex buoy. This class subclasses `ofxObject` so offers the same attributes and methods, with the addition of 6D buoy specific methods described here.

## Construction
A new ofx6DBuoyObject is created from a `Model` object:

```matlab
model = ofxModel
buoy = model.CreateObject(ofx.ot6DBuoy, 'buoy2') % Create a new 6D buoy object called 'buoy2'
```

Or, where the OrcaFlex 6D buoy already exists:

```matlab
buoy = model('buoy2')
```

## Properties and functions

### SaveSupportGeometryTable
```matlab
buoy.SaveSupportGeometryTable(filename)
```
Saves the support geometry report for an OrcaFlex 6D buoy to `filename`. The file can be an Excel spreadsheet (`.xlsx` or `.xls`), a tab delimited file (`.txt`) or a comma separated file (`.csv`). Implemented by calling `C_SaveSpreadsheet`.

## See Also
- [[ofxObject.md]] — base class for all OrcaFlex objects
- [[ofxModel.md]] — MATLAB interface to an OrcaFlex model
