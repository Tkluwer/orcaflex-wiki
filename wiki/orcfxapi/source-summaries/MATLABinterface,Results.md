---
title: "MATLAB interface: Results"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABinterface,Results.htm"
toc_path: "MATLAB interface"
source_hash: "9111fe1216f75b2c5fa2c9b07f31f82c17e4eee3.html"
topics: ["matlab-interface", "results", "time-history", "range-graph", "ofxObject", "ofxPeriod", "TObjectExtra2", "TPeriod", "TArclengthRange"]
entities_referenced: ["ofxObject", "ofxModel", "ofxLineObject", "TPeriod", "TObjectExtra2", "TArclengthRange"]
concepts_referenced: ["time-history", "range-graph", "result-variables", "period-specification", "object-extra", "arclength-range"]
related_pages: ["MATLABinterface,Introduction.md", "MATLABinterface,Runningmodels.md"]
last_ingested: "2026-05-05"
---
# MATLAB interface: Results

## Summary
This page documents how to extract simulation results using the MATLAB interface, covering both time histories and range graphs. It describes the function signatures, parameters including variable name, period specification via the `ofx.Period` helper, object-extra via `TObjectExtra2`, and arc length ranges for range graphs. Practical code examples are provided for both result types.

## Key Content

## Time Histories

### Basic call
To obtain a time history for a variable, call:

```matlab
timehistory = myobject.TimeHistory(variableName, objectExtra, period)
```

`variableName` is the name of a variable from the list in the OrcaFlex results form for the selected object. Available time history result variable names for an object can be obtained from within MATLAB using the following function:

```matlab
resultVars = myobject.vars(ofx.rtTimeHistory, objectExtra)
```

See `ofxObject.vars` for more information on this function.

### Period parameter
The `period` parameter is a MATLAB structure representing the C API structure `TPeriod`. For the whole simulation, use `ofx.Period(ofx.pnWholeSimulation)` or for part of a simulation use `ofx.Period(fromtime, totime)`, see MATLAB interface: ofx. If the period parameter is omitted, then the default period depends on the model state (`ofxModel.state`). If the model is in static state then the period will default to `ofxPeriod(ofx.pnStaticState)`, otherwise for a completed simulation (state is `ofx.msSimulationStopped`) the period will be `ofx.Period(ofx.pnWholeSimulation)`.

### ObjectExtra parameter
`objectExtra` is a MATLAB structure representing the C API structure `TObjectExtra2`. The MATLAB interface provides some helper functions for constructing this structure, see MATLAB interface: ofx. The `objectExtra` parameter is only required for certain OrcaFlex object types and results.

### Time History Examples
Line end moment time history for `EndA` for the whole simulation:

```matlab
model = ofxModel('MyFile.sim')
line = model('Line1')
EndMoment_TH = line.TimeHistory('End Moment', ofx.oeEndA)
```

Bend moment at a specified arc length for a specified period:

```matlab
BendMoment_TH = line.TimeHistory('Bend Moment', ofx.Period(-1.5, 3.4), ofx.oeArcLength(34.5))
```

## Range Graphs
Range graphs are obtained from line objects with the `RangeGraph` function. The call is of the form:

```matlab
line = model('MyLine')
RangeGraphResults = line.RangeGraph(variableName, period, objectExtra, arclengthRange)
```

The parameters `variableName`, `period` and `objectExtra` are as described for time histories above. If period is not specified the default is used (see above), `objectExtra` is only required for certain OrcaFlex object types and results. `arclengthRange` is a MATLAB structure representing the C API `TArclengthRange`, this parameter is optional, the default is the entire line. The MATLAB interface provides three helper functions for creating an `ArclengthRange` structure, see MATLAB interface: ofx. The `RangeGraph` function returns a structure whose fields are the desired range graph arrays. For instance to get an array of the maximum values:

```matlab
max_values = RangeGraphResults.Max
```

### Range Graph examples
Range graph of curvature over for the whole simulation:

```matlab
RangeGraphResults = line.RangeGraph('Curvature')
```

Bend moment range graph for a specified period:

```matlab
RangeGraphResults = line.RangeGraph('Bend Moment', ofx.Period(5.0, 7.0))
```

## Cross-References
- [[MATLABinterface,Introduction.md|MATLAB interface: Introduction]]
- [[MATLABinterface,Runningmodels.md|MATLAB interface: Running models]]
- `ofxObject.vars` reference (not yet ingested: MATLABreference,ofxObject.htm#vars)
- `ofx.Period` helper (not yet ingested: MATLABreference,ofx.htm#Period)
- `TPeriod` struct (not yet ingested)
- `TObjectExtra2` struct (not yet ingested)
- `TArclengthRange` struct (not yet ingested)
- `ofxModel.state` reference (not yet ingested: MATLABreference,ofxModel.htm#state)
