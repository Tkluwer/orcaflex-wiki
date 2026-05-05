---
title: "Python external function examples: Externally calculated vessel motion"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Externallycalculatedvesselmotion.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "5d7422aa6749392d128dfb076233e8861b4e929f.html"
topics: ["python-external-functions", "examples", "vessel-motion", "imposed-motion", "orientation-matrices", "numpy", "structvalue"]
entities_referenced: ["ExternallyCalculatedImposedMotion", "Vessel"]
concepts_referenced: ["imposed-motion", "orientation-matrix", "struct-value", "vector-reorientation", "child-frame", "parent-frame"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctions,ExternallyCalculatedImposedMotion.md", "Pythonexternalfunctionexamples,Introduction.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Externally calculated vessel motion

## Summary
This page documents a Python external function example for externally calculated vessel primary motion. Unlike standard external functions that return scalar values via `info.Value`, vessel motion external functions must return motion data via `info.StructValue` using an `ExternallyCalculatedImposedMotion` instance. The page explains orientation matrices (how child-frame axes relate to parent-frame axes) and provides detailed instructions and Python/numpy code examples for re-orienting vectors between reference frames.

## Key Content

### Overview
External functions that calculate vessel primary motion must return the vessel motion in `info.StructValue` instead of `info.Value`. When used for vessel motion, this `StructValue` is an instance of `ExternallyCalculatedImposedMotion`.

This example comprises the `ExternallyCalculatedVesselMotion.py` example, OrcaFlex model `ExternallyCalculatedVesselMotion.dat` and OrcaFlex workspace file.

### Orientation matrices
One attribute of the imposed motion struct is an orientation matrix. Orientation matrices define the directions of the child frame axes with respect to some parent frame axes directions. For a vessel motion struct, the rows of the orientation matrix are the unit vectors in the vessel local axes directions, expressed as components with respect to global axes directions.

For the sake of an example, consider the attributes `Orientation` and `Velocity`. Referring to the finer details in the C++ documentation, we note that the velocity vector is expressed with respect to global axes directions. We add a suffix to include the reference frame in the variable name, writing `VelocityWrtGlobal` in our example code.

Now suppose we wish to express the velocity with respect to the vessel axes directions. This is achieved by pre-multiplying the vector by the orientation matrix. In pseudo-code:

```
VelocityWrtGlobal = Velocity
VesselWrtGlobal = Orientation
VelocityWrtVessel = VesselWrtGlobal x VelocityWrtGlobal
```

In this equation we treat both vectors as column vectors.

To perform such a re-orientation in Python we would typically use the numpy module. The code to do so could look like this:

```python
import numpy

VelocityWrtGlobal = numpy.array(Velocity)
VesselWrtGlobal = numpy.array(Orientation)
VelocityWrtVessel = VesselWrtGlobal @ VelocityWrtGlobal
```

Now suppose that you wished to perform the re-orientation in the opposite direction. That is to re-orient a vector with respect to child axes directions to a vector with respect to parent axes directions. So, for example, consider the attribute named `AngularVelocity`. In order to express this vector with respect to global axes directions we post-multiply with the orientation:

```
AngularVelocityWrtVessel = AngularVelocity
VesselWrtGlobal = Orientation
AngularVelocityWrtGlobal = AngularVelocityWrtVessel x VesselWrtGlobal
```

In this equation we treat both angular velocity vectors as row vectors.

The equivalent code in Python is this:

```python
import numpy

AngularVelocityWrtVessel = numpy.array(AngularVelocity)
VesselWrtGlobal = numpy.array(Orientation)
AngularVelocityWrtGlobal = AngularVelocityWrtVessel @ VesselWrtGlobal
```

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctions,ExternallyCalculatedImposedMotion.md|ExternallyCalculatedImposedMotion]]
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- `TExternallyCalculatedImposedMotionStructValue` (not yet ingested)
