---
title: "Python reference: MoveObjectPoint"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,MoveObjectPoint.htm"
toc_path: "Python interface|Python reference"
source_hash: "a6806184bbf3b05241d5ffdf3bfd371851e0cf22.html"
topics: ["python", "api", "reference", "move-objects"]
entities_referenced: ["TMoveObjectPoint", "OrcaFlexObject"]
concepts_referenced: ["python-interface", "move-objects-wizard"]
related_pages: ["orcfxapi/python/MoveObjectSpecification.md", "orcfxapi/python/OrcFxAPImodule.md"]
last_ingested: "2026-05-05"
---
# Python reference: MoveObjectPoint

## Summary
`MoveObjectPoint` represents the C API `TMoveObjectPoint` structure. Used with the `MoveObjects` module function to specify which points of which objects should be moved.

## Key Content

### Constructor
```python
MoveObjectPoint(object, pointIndex)
```
`object` is an `OrcaFlexObject` instance. `pointIndex` as described in `TMoveObjectPoint` documentation.

### Attributes
Same as `TMoveObjectPoint`.
