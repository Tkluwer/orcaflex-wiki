---
title: "MATLAB reference: ofxLineObject"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxLineObject < ofxObject"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxLineObject.htm"
source_hash: "87aea5ac65df58d8240f72443d1ccde0aab1a443.html"
topics: [matlab, line, object]
related_functions: ["ofxObject.md", "ofxModel.md"]
---
# MATLAB reference: ofxLineObject

## Description
The class `ofxLineObject` is the MATLAB interface representation of an OrcaFlex line. This class subclasses `ofxObject` so offers the same Properties and functions, with the addition of line specific functions described here.

## Construction
```matlab
model = ofxModel
line = model.CreateObject(ofx.otLine, 'line2') % Create a new line object called 'line2'
line = model('line2')                           % Existing line
```

## Properties and functions

### lineTypeAt
```matlab
lineTypeAt(arclength)
```
Returns the line type corresponding to the line position defined by `arclength`.

### EulerBucklingLimitExceeded
```matlab
EulerBucklingLimitExceeded
```
Indicates whether the line has exceeded its Euler buckling limit during the simulation.

### NearestNodeArclength
```matlab
NearestNodeArclength(targetArclength)
```
Returns the reference arc length of the nearest node to `targetArclength`.

### NodeArclengths
```matlab
NodeArclengths
```
Returns an array containing the reference arc length of each node in the line.

### NodeSeabedFrictionTargetPositions
```matlab
NodeSeabedFrictionTargetPositions
```
Returns an array of seabed friction target positions for each node. The model must have performed a calculation first.

### NodePreBendGeometry
```matlab
NodePreBendGeometry
```
Returns a structure array containing node positions and orientations assuming unstressed position from pre-bend data. Fields: `Arclength`, `Pos`, `Orientation`, `Attitude`. See `TNodePreBendGeometry`.

### SetLayAzimuthFromEndPositions
```matlab
SetLayAzimuthFromEndPositions
```
Sets the line lay azimuth data to be the direction from bottom end towards top end, based on current positions.

### RangeGraphXaxis
```matlab
RangeGraphXaxis(varName[, arclengthRange][, period])
```
Returns an array of the `RangeGraph` X values only. `period` is only used when line payout is non-zero.

### RangeGraph
```matlab
RangeGraph(varName[, period][, objectExtra][, arclengthRange][, stormDurationHours])
```
Returns range graph results. For static state/time domain, returns fields: `X`, `Min`, `Max`, `Mean`, `StdDev`, `Upper`, `Lower`. For frequency domain whole simulation, returns: `X`, `StaticValue`, `StdDev`, `Upper`, `Lower` (and `MPM` if `stormDurationHours` is specified).

### RangeGraphCollated
```matlab
RangeGraphCollated(varName[, period][, objectExtra][, arclengthRange][, restartModels])
```
Returns a range graph collated for the specified restart models.

### SHEAR7 and VIVA file methods
`SaveShear7datFile`, `SaveShear7mdsFile`, `SaveShear7outFile`, `SaveShear7pltFile`, `SaveShear7anmFile`, `SaveShear7dmgFile`, `SaveShear7fatFile`, `SaveShear7strFile`, `SaveShear7curvFile`, `SaveShear7zetahystFile`, `SaveShear7sthFile`, `SaveShear7dthFile`, `SaveShear7cthFile`, `SaveShear7out1File`, `SaveShear7out2File`, `SaveShear7allOutputFiles`, `SaveVIVAInputFiles`, `SaveVIVAOutputFiles`, `SaveVIVAModesFiles` — call `C_SaveExternalProgramFile` to save SHEAR7 and VIVA input/output files. All require statics calculation to have been performed.

### SaveLineClashingReport
```matlab
vessel.SaveLineClashingReport(filename[, period])
```
Saves the line clashing report spreadsheet. Calls `C_SaveSpreadsheet`.

## See Also
- [[ofxObject.md]] — base class for all OrcaFlex objects
- [[ofxModel.md]] — MATLAB interface to an OrcaFlex model
