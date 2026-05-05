---
title: "MATLAB reference: ofxTurbineObject"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxTurbineObject < ofxObject"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxTurbineObject.htm"
source_hash: "5046586ea76fb294442d956604376daa442f9dc5.html"
topics: [matlab, turbine, object]
related_functions: ["ofxObject.md", "ofxModel.md"]
---
# MATLAB reference: ofxTurbineObject

## Description
The class `ofxTurbineObject` is the MATLAB interface representation of an OrcaFlex turbine. This class subclasses `ofxObject` so offers the same attributes and methods, with the addition of turbine specific methods described here.

## Construction
```matlab
model = ofxModel
turbine = model.CreateObject(ofx.otTurbine, 'turbine2') % Create new turbine
turbine = model('turbine2')                              % Existing turbine
```

## Properties and functions

### NearestBladeNodeArclength
```matlab
NearestBladeNodeArclength(targetArclength)
```
Returns the arc length of the nearest blade node to `targetArclength`.

### BladeNodeArclengths
```matlab
BladeNodeArclengths
```
Returns an array containing the arc length of each node in a turbine blade.

### RangeGraphXaxis
```matlab
RangeGraphXaxis(varName[, arclengthRange][, period])
```
Returns an array of the `RangeGraph` X values only.

### RangeGraph
```matlab
RangeGraph(varName[, period][, objectExtra][, arclengthRange][, stormDurationHours])
```
Returns range graph results. The `objectExtra` is used to specify blade index and optionally clearance line. For static state/time domain, returns fields: `X`, `Min`, `Max`, `Mean`, `StdDev`, `Upper`, `Lower`. For frequency domain, output is based on synthesised time histories.

### RangeGraphCollated
```matlab
RangeGraphCollated(varName[, period][, objectExtra][, arclengthRange][, restartModels])
```
Returns a range graph collated for the specified restart models.

## See Also
- [[ofxObject.md]] — base class for all OrcaFlex objects
- [[ofxModel.md]] — MATLAB interface to an OrcaFlex model
