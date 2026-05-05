---
title: "Python external functions: ExternallyCalculatedScalarImposedMotion"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctions,ExternallyCalculatedScalarImposedMotion.htm"
toc_path: "External functions|Python external functions"
source_hash: "87cde28c69bac8d4de4ca9784b5e2b51600448c2.html"
topics: ["python-external-functions", "scalar-imposed-motion", "struct-value", "turbine-motion", "turbine-blade-pitch"]
entities_referenced: ["ExternallyCalculatedScalarImposedMotion", "TScalarStructValue", "ExternalFunctionInfo"]
concepts_referenced: ["scalar-imposed-motion", "struct-value", "turbine-generator-motion", "turbine-blade-pitch", "value", "velocity", "acceleration"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctions,ExternalFunctionInfo.md", "Pythonexternalfunctions,ExternallyCalculatedImposedMotion.md"]
last_ingested: "2026-05-05"
---
# Python external functions: ExternallyCalculatedScalarImposedMotion

## Summary
This page documents the `ExternallyCalculatedScalarImposedMotion` class, the Python equivalent of the C `TScalarStructValue` type. This class is used by external functions that calculate turbine generator motion or turbine blade pitch motion, returning motion data via `info.StructValue` instead of `info.Value`. It defines three scalar `float` attributes: `Value`, `Velocity`, and `Acceleration`. For individual blade pitch control mode, `info.StructValue` contains a list of these instances (one per blade).

## Key Content

### Overview
This class is a Python equivalent of the C external function type `TScalarStructValue`. OrcaFlex itself creates this type in the Python namespace and passes an instance of this class as an attribute of the `ExternalFunctionInfo` parameter to the Python external function methods if the external function is being used to calculate turbine generator motion or turbine blade pitch motion. The Python external function can modify the values of the instance attributes to return motion data to OrcaFlex.

Instances of this class are created by OrcaFlex.

## Attributes and methods
See the documentation for the C external function type `TScalarStructValue` for a description of each field.

### Value, Velocity, Acceleration
These scalar attributes are Python `float` values.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]]
- [[Pythonexternalfunctions,ExternalFunctionInfo.md|ExternalFunctionInfo]]
- [[Pythonexternalfunctions,ExternallyCalculatedImposedMotion.md|ExternallyCalculatedImposedMotion]]
- `TScalarStructValue` (not yet ingested)
