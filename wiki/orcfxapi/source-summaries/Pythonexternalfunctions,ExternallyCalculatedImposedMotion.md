---
title: "Python external functions: ExternallyCalculatedImposedMotion"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctions,ExternallyCalculatedImposedMotion.htm"
toc_path: "External functions|Python external functions"
source_hash: "bce56551df637ea6f13699132162abd2f5ffb31b.html"
topics: ["python-external-functions", "imposed-motion", "struct-value", "vessel-motion", "constraint-motion", "orientation-matrix"]
entities_referenced: ["ExternallyCalculatedImposedMotion", "TExternallyCalculatedImposedMotionStructValue", "ExternalFunctionInfo"]
concepts_referenced: ["imposed-motion", "struct-value", "orientation-matrix", "unit-vectors", "child-frame", "parent-frame", "position", "velocity", "angular-velocity", "acceleration", "angular-acceleration"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctions,ExternalFunctionInfo.md", "Pythonexternalfunctions,ExternallyCalculatedScalarImposedMotion.md", "Pythonexternalfunctionexamples,Externallycalculatedvesselmotion.md"]
last_ingested: "2026-05-05"
---
# Python external functions: ExternallyCalculatedImposedMotion

## Summary
This page documents the `ExternallyCalculatedImposedMotion` class, the Python equivalent of the C `TExternallyCalculatedImposedMotionStructValue` type. This class is used by external functions that calculate vessel primary motion or constraint imposed motion, returning motion data via `info.StructValue` instead of `info.Value`. It defines the attributes: `Position`, `Velocity`, `AngularVelocity`, `Acceleration`, `AngularAcceleration` (Python lists with 3 numeric elements) and `Orientation` (3x3 matrix as nested lists representing unit vectors of child frame axes in parent-frame components). The orientation matrix rows must be mutually orthogonal unit vectors.

## Key Content

### Overview
This class is a Python equivalent of the C external function type `TExternallyCalculatedImposedMotionStructValue`. OrcaFlex itself creates this type in the Python namespace and passes an instance of this class as an attribute of the `ExternalFunctionInfo` parameter to the Python external function methods if the external function is being used to calculate vessel primary motion or constraint imposed motion. The Python external function can modify the values of the instance attributes to return motion data to OrcaFlex.

Instances of this class are created by OrcaFlex.

## Attributes and methods
See the documentation for the C external function type `TExternallyCalculatedImposedMotionStructValue` for a description of each field.

### Position, Velocity, AngularVelocity, Acceleration, AngularAcceleration
These vector attributes are Python lists with 3 numeric elements.

### Orientation
This attribute is a 3 by 3 matrix whose rows are unit vectors in the axes directions of the child-frame, expressed as components with respect to the parent-frame. It is in the form of a Python list with 3 items, one for each row in the matrix, each of which is itself a Python list containing the 3 components of the unit vector for that row. Expressed in Python this is:

```python
info.StructValue.Orientation = [
    [x_X, x_Y, x_Z], # parent X,Y,Z components of child x-axis direction
    [y_X, y_Y, y_Z], # parent X,Y,Z components of child y-axis direction
    [z_X, z_Y, z_Z], # parent X,Y,Z components of child z-axis direction
]
```

The rows of **Orientation** must therefore all be unit vectors and must be orthogonal to each other.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]]
- [[Pythonexternalfunctions,ExternalFunctionInfo.md|ExternalFunctionInfo]]
- [[Pythonexternalfunctions,ExternallyCalculatedScalarImposedMotion.md|ExternallyCalculatedScalarImposedMotion]]
- [[Pythonexternalfunctionexamples,Externallycalculatedvesselmotion.md|Externally Calculated Vessel Motion Example]]
- `TExternallyCalculatedImposedMotionStructValue` (not yet ingested)
