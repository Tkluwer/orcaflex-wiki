---
title: "Python external functions: InstantaneousCalculationData"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctions,InstantaneousCalculationData.htm"
toc_path: "External functions|Python external functions"
source_hash: "bbcb81550a404133c6a777d60f9b7524158dc4a2.html"
topics: ["python-external-functions", "instantaneous-calculation-data", "data-structures"]
entities_referenced: ["ExternalFunctionInfo", "TBuoyInstantaneousCalculationData", "TVesselInstantaneousCalculationData", "TWingInstantaneousCalculationData", "TNodeInstantaneousCalculationData", "TConstraintInstantaneousCalculationData", "TTurbineInstantaneousCalculationData"]
concepts_referenced: ["instantaneous-calculation-data", "6dbuoy-data", "vessel-data", "wing-data", "node-data", "constraint-data", "turbine-data", "orientation-matrix", "position", "velocity", "angular-velocity"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctions,ExternalFunctionInfo.md", "Nativeexternalfunctions,Instantaneouscalculationdata.md"]
last_ingested: "2026-05-05"
---
# Python external functions: InstantaneousCalculationData

## Summary
This page documents the `InstantaneousCalculationData` attribute of `ExternalFunctionInfo`, which provides Python external functions with access to an object's instantaneous state. The type and attributes depend on the model object: 6D buoy (Position, Velocity, Orientation, ProportionWet, etc.), vessel (Position, Velocity, AngularVelocity, Orientation, LF/WF split variants), wing (Position, Velocity, AngularVelocity, Orientation), line/node (Position, NodeOrientation, OrientationIn/Out, Velocity, AngularVelocity, CurvatureIn/Out, SegmentStrain, SegmentTwist, etc.), constraint (InFrame/OutFrame position, orientation, velocity, angular velocity), and turbine (GeneratorAngVel, BladePitchAngle, RotorAngle, HubRelativeWindVelocity, etc.). Vector attributes are Python tuples with 3 elements; orientation matrices are nested tuples (3x3).

## Key Content

### Overview
Some model objects using external functions provide additional state data (such as position, velocity etc.) through the `InstantaneousCalculationData` attribute of `ExternalFunctionInfo`. This attribute will contain a Python object, created by OrcaFlex. The type and attributes will depend on the type of model object using the external function. The attributes should not be modified.

### 6D buoy instantaneous data attributes

```
Position
Velocity
AngularVelocity
Orientation
ProportionWet
WettedCentroidPosition
FluidVelocity
FluidDensity
```

The `Orientation` attribute is a matrix which is represented in Python as a tuple containing 3 tuple vectors, the first tuple element being the vector for the first row of the matrix. `ProportionWet` and `FluidDensity` are Python `float` types and all the other attributes are vectors represented as Python tuples with three elements. See the documentation for the C external function type `TBuoyInstantaneousCalculationData` for information on the meaning of these attributes.

### Vessel instantaneous data attributes

```
Position
Velocity
AngularVelocity
Orientation
LFPosition
LFOrientation
LFVelocity
LFAngularVelocity
WFPosition
WFOrientation
WFVelocity
WFAngularVelocity
```

The `LF` prefix on an attribute indicates that it pertains to only the low frequency part of the motion; the `WF` prefix indicates that it pertains to only the wave frequency part. Vectors are Python tuples with three elements. The `Orientation` attributes are matrices (nested tuples). See `TVesselInstantaneousCalculationData`.

### Wing instantaneous data attributes

```
Position
Velocity
AngularVelocity
Orientation
```

Vectors are Python tuples with three elements. Orientation is a nested tuple matrix. See `TWingInstantaneousCalculationData`.

### Line (node) instantaneous data attributes

```
Position
NodeOrientation
OrientationIn
OrientationOut
Velocity
AngularVelocity
AlphaIn
AlphaOut
CurvatureIn
CurvatureOut
NodeArcLength
MidSegArcLengthIn
MidSegArcLengthOut
SegmentStrain
SegmentTwist
```

Attributes `AlphaIn`, `AlphaOut`, `NodeArcLength`, `MidSegArcLengthIn`, `MidSegArcLengthOut` and `SegmentStrain` are Python `float` values. Attributes `CurvatureIn` and `CurvatureOut` are two element vectors represented as Python tuples. Attributes `Position`, `Velocity` and `AngularVelocity` are vectors represented as Python tuples with three elements. Attributes `NodeOrientation`, `OrientationIn` and `OrientationOut` are matrices represented in Python as a tuple containing 3 tuple vectors. See `TNodeInstantaneousCalculationData`.

### Constraint instantaneous data attributes

```
InFramePosition
InFrameOrientation
InFrameVelocity
InFrameAngularVelocity
OutFramePosition
OutFrameOrientation
OutFrameVelocity
OutFrameAngularVelocity
```

The `Position`, `Velocity` and `AngularVelocity` attributes are vectors. The `Orientation` attributes are matrices. See `TConstraintInstantaneousCalculationData`.

### Turbine instantaneous data attributes

```
GeneratorAngVel
MainShaftAngVel
BladeCount
BladePitchAngle
RotorAngle
HorizontalHubWindSpeed
HubRelativeWindVelocity
TurbinePosition
TurbineOrientation
TurbineVelocity
TurbineAngularVelocity
TurbineAcceleration
TurbineAngularAcceleration
```

The `GeneratorAngVel`, `MainShaftAngVel`, `BladePitchAngle`, `RotorAngle` and `HorizontalHubWindSpeed` attributes are Python `float` values. Attributes `HubRelativeWindVelocity`, `TurbinePosition`, `TurbineVelocity`, `TurbineAngularVelocity`, `TurbineAcceleration` and `TurbineAngularAcceleration` are vectors (tuples with three elements). The `TurbineOrientation` attribute is a matrix (nested tuples). See `TTurbineInstantaneousCalculationData`.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]]
- [[Pythonexternalfunctions,ExternalFunctionInfo.md|ExternalFunctionInfo]]
- [[Nativeexternalfunctions,Instantaneouscalculationdata.md|Native Instantaneous Calculation Data]] -- C API equivalent
- `TBuoyInstantaneousCalculationData` struct (not yet ingested)
- `TConstraintInstantaneousCalculationData` struct (not yet ingested)
- `TNodeInstantaneousCalculationData` struct (not yet ingested)
- `TTurbineInstantaneousCalculationData` struct (not yet ingested)
- `TVesselInstantaneousCalculationData` struct (not yet ingested)
- `TWingInstantaneousCalculationData` struct (not yet ingested)
