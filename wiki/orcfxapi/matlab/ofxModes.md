---
title: "MATLAB reference: ofxModes"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxModes(obj, specification)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxModes.htm"
source_hash: "092312cef5f80baa0b6ff8ca5d28eea156074ef3.html"
topics: [matlab, modal-analysis, modes, line]
related_functions: ["ofxObject.md", "ofxModel.md"]
---
# MATLAB reference: ofxModes

## Description
The class `ofxModes` is the MATLAB interface representation of an OrcaFlex modal analysis. The modal analysis is performed as part of the object construction and the instantiated object can then be queried to extract mode periods and mode shapes.

## Construction
```matlab
ofxModes(obj, specification)
ofxModes(obj) % Use default specification
```
The constructor performs a modal analysis for the specified object which can be either a line (single line analysis) or a model (whole system analysis).

The `specification` parameter is obtained from:
```matlab
ofxModes.ModalAnalysisSpecification([calculateShapes][, firstMode][, lastMode][, includeCoupledObjects][, anglesReportedInRadians])
```
- `calculateShapes` (logical, default `true`) — whether mode shapes are calculated.
- `firstMode` / `lastMode` (default -1) — which modes to extract. -1 means lowest/highest.
- `includeCoupledObjects` (logical, default `false`) — include coupled objects in single line analysis.
- `anglesReportedInRadians` (logical, default `false`) — report rotational DOFs in radians or degrees.

## Properties

| Name | Description |
|------|-------------|
| dofCount | Number of degrees of freedom. |
| modeCount | Number of modes extracted. |
| nodeNumber | Node numbers for each DOF. |
| dof | Degree of freedom identifiers. |
| owner | Associated object for each DOF. |
| modeNumber | Mode numbers. |
| period | Mode periods. |
| modeLoadOutputPoints | Cell array describing each mode load output point (fields: owner, arclength). |

## Methods

### modeDetails
```matlab
modes.modeDetails(index)
```
Returns mode details for the mode with specified 1-based `index`. Returned structure fields: `modeNumber`, `period`, `shapeWrtGlobal`, `shapeWrtLocal`, `modeType`, `percentageInInlineDirection`, `percentageInAxialDirection`, `percentageInTransverseDirection`, `percentageInRotationalDirection`, `mass`, `stiffness`. Calls `C_GetModeDetails`.

**Note:** Modal mass and stiffness are only reported if angles are in radians. Otherwise they return `ofx.OrcinaNullReal`.

### modeLoad
```matlab
modeLoad(index)
```
Returns the mode load for the mode with specified index. Return value is a structure array indexed same way as `modeLoadOutputPoints`. Each item has fields: `force` (x-shear, y-shear, tension) and `moment` (x-bend moment, y-bend moment, torque).

## See Also
- [[ofxObject.md]] — base class for objects used as input
- [[ofxModel.md]] — model for whole system modal analysis
