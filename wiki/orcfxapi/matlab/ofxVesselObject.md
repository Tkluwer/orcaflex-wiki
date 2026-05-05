---
title: "MATLAB reference: ofxVesselObject"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxVesselObject < ofxObject"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxVesselObject.htm"
source_hash: "c68b4b115444908a02c664471ad1f89d010fe960.html"
topics: [matlab, vessel, object]
related_functions: ["ofxObject.md", "ofxModel.md", "ofxDiffraction.md"]
---
# MATLAB reference: ofxVesselObject

## Description
The class `ofxVesselObject` is the MATLAB interface representation of an OrcaFlex vessel. This class subclasses `ofxObject` so offers the same attributes and methods, with the addition of vessel specific methods described here.

## Construction
```matlab
model = ofxModel
vessel = model.CreateObject(ofx.otVessel, 'vessel2') % Create new vessel
vessel = model('vessel2')                              % Existing vessel
```

## Properties and functions

### SaveDisplacementRAOsSpreadsheet / SaveSpectralResponseSpreadsheet
```matlab
vessel.SaveDisplacementRAOsSpreadsheet(filename)
vessel.SaveSpectralResponseSpreadsheet(filename)
```
Save displacement RAO or spectral response reports. Calls `C_SaveSpreadsheet`.

### SaveSupportGeometryTable
```matlab
vessel.SaveSupportGeometryTable(filename)
```
Saves the support geometry report. Calls `C_SaveSpreadsheet`.

### SaveAirGapReport
```matlab
vessel.SaveAirGapReport(filename[, period])
```
Saves the air gap report spreadsheet for the specified `period`. If omitted, whole simulation is used.

### AirGapPointsSpecifications
```matlab
vessel.AirGapPointsSpecifications
```
Returns a structure array of time history specifications for user-defined air gap reporting points. Can be passed to `GetMultipleTimeHistories`.

### PanelPressureTimeHistory
```matlab
PanelPressureTimeHistory(diffraction[, resultPanels][, period][, parameters])
```
Calculates time domain panel pressure results for this vessel. Calls `C_GetPanelPressureTimeHistory`.

The vessel must belong to a time domain OrcaFlex model with a complete simulation.

`diffraction` is an `ofxDiffraction` object of a completed OrcaWave calculation that includes the same vessel. The diffraction object must include the output option for intermediate results.

`resultPanels` is an array of 1-based integer indices specifying panels for which pressure time history is calculated:
- Each index must be in range 1 to `PanelCount` inclusive.
- Each index must specify a panel belonging to this vessel.

`period` is a `Period` structure specifying the simulation period.

`parameters` is a `PanelPressureParameters` structure specifying pressure components to include. Default: `PanelPressureParameters(True, True, True)`.

If including the **diffraction** component: non-zero contribution only if wave load (1st order) is in the vessel's included effects.

If including the **radiation** component, requirements are:
- Non-zero contribution only if added mass and damping is in included effects.
- Logging sample interval must equal the appropriate time step.
- Multibody group must include **all** diffraction bodies in the same order.
- If the OrcaWave model is multibody but multibody effects should be neglected, remove the vessel from its multibody group before simulation.

**Tip:** Calculating the radiation component is expensive. Use `threadCount` to set processing threads and `progressHandler` for progress notifications.

Returns an array with size `[Nt, Nrp]` where `Nt` is number of samples and `Nrp` is number of result panels.

## See Also
- [[ofxObject.md]] — base class for all OrcaFlex objects
- [[ofxModel.md]] — MATLAB interface to an OrcaFlex model
- [[ofxDiffraction.md]] — diffraction analysis for panel pressure data
