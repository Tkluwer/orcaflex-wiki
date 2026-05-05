---
title: "Python reference: ObjectExtra"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,ObjectExtra.htm"
toc_path: "Python interface|Python reference"
source_hash: "ae02a03622593585300708b18fff55766025de23.html"
topics: ["python", "api", "reference", "object-extra", "results"]
entities_referenced: ["ObjectExtra", "TObjectExtra2"]
concepts_referenced: ["python-interface", "time-history-extraction", "range-graphs"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/source-summaries/Pythoninterface,Results.md"]
last_ingested: "2026-05-05"
---
# Python reference: ObjectExtra

## Summary
`ObjectExtra` represents the C API structure `TObjectExtra2`. It specifies additional parameters needed for extracting specific result variables (e.g., arc length position, radial position, clearance line, etc.). The Python interface provides helper constructor functions for each object type.

## Key Content

### Position-Based Helpers
`pos` can be three numeric values or an iterable of three values:
```python
oeEnvironment(pos)
oeVessel(pos)
oeBuoy(pos)
oeConstraint(pos)
```

### Line Helpers
```python
oeEndA                                          # Line end A
oeEndB                                          # Line end B
oeTouchdown                                     # Touchdown point
oeNodeNum(NodeNum)                              # Specific node
oeArcLength(ArcLength)                          # Specific arc length
oeLine(                                         # General line (set named attributes)
    LinePoint=LinePoint.ArcLength,              # Default: ArcLength
    NodeNum=0,                                  # Default: 0
    ArcLength=0.0,                              # Default: 0.0
    RadialPos=RadialPos.Inner,                  # Default: Inner
    Theta=0.0,                                  # Default: 0.0
    ClearanceLineName=None,                     # Default: None
    ExternalResultText=None                     # Default: None
)
```

### Other Object Types
```python
oeWing(WingName)                                # Turbine wing
oeWinch(WinchConnectionPoint)                   # Winch connection point
oeSupport(SupportIndex, SupportedLineName=None)  # Line support
oeTurbine(BladeIndex, ArcLength=0.0, ClearanceLineName=None)
oeTurbineEndA(BladeIndex, ClearanceLineName=None)
oeTurbineEndB(BladeIndex, ClearanceLineName=None)
oeMorisonElement(ElementIndex, ArcLength)       # Morison element
oeAirGap(RigidBodyPos, SeaSurfaceScalingFactor) # Air gap
```

### Attributes (from TObjectExtra2)
| # | Attribute | Description |
|---|-----------|-------------|
| 1 | `EnvironmentPos` | Environment position |
| 2 | `LinePoint` | Line point type |
| 3 | `NodeNum` | Node number |
| 4 | `ArcLength` | Arc length position |
| 5 | `RadialPos` | Radial position |
| 6 | `Theta` | Angular position |
| 7 | `WingName` | Wing/turbine blade name |
| 8 | `ClearanceLineName` | Clearance reference line |
| 9 | `WinchConnectionPoint` | Winch connection point no. |
| 10 | `RigidBodyPos` | Rigid body position |
| 11 | `ExternalResultText` | External result identifier |
| 12 | `DisturbanceVesselName` | Disturbance vessel name |
| 13 | `SupportIndex` | Support index |
| 14 | `SupportedLineName` | Supported line name |
| 15 | `BladeIndex` | Turbine blade index |
| 16 | `ElementIndex` | Morison element index |
| 17 | `SeaSurfaceScalingFactor` | Sea surface scale factor |
| 18 | `FrequencyDomainSolveType` | FD solve type |

### Combining Attributes
When no single helper function covers all needed attributes, use the closest helper and set additional attributes manually:
```python
objectExtra = OrcFxAPI.oeEnvironment(x, y, z)
objectExtra.DisturbanceVesselName = vessel.Name

objectExtra = OrcFxAPI.oeArcLength(z)
objectExtra.ExternalResultText = someText
```
