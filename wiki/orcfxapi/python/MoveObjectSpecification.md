---
title: "Python reference: MoveObjectSpecification"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,MoveObjectSpecification.htm"
toc_path: "Python interface|Python reference"
source_hash: "dad5b7572c4d9469970b5d2e890a64f77187ad30.html"
topics: ["python", "api", "reference", "move-objects"]
entities_referenced: ["TMoveObjectSpecification"]
concepts_referenced: ["python-interface", "move-objects-wizard"]
related_pages: ["orcfxapi/python/MoveObjectPoint.md", "orcfxapi/python/OrcFxAPImodule.md"]
last_ingested: "2026-05-05"
---
# Python reference: MoveObjectSpecification

## Summary
`MoveObjectSpecification` represents the C API `TMoveObjectSpecification` structure. Specifies how points should be moved when calling `MoveObjects`. Five helper functions create instances for different movement types.

## Key Content

### Construction Helpers
```python
MoveObjectDisplacementSpecification(displacement)
MoveObjectPolarDisplacementSpecification(direction, distance)
MoveObjectNewPositionSpecification(referenceObject, referencePointIndex, newPosition)
MoveObjectHorizontalRotationSpecification(angle, centre)
MoveObjectGeneralRotationSpecification(angle, centre, axisAzimuth, axisDeclination)
```

### Attributes
Same as `TMoveObjectSpecification`.
