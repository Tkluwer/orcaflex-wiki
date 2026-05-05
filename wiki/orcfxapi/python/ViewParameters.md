---
title: "Python reference: ViewParameters"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,ViewParameters.htm"
toc_path: "Python interface|Python reference"
source_hash: "6e516352d77a168ce5ec59ab0161765a695de4fc.html"
topics: ["python", "api", "reference", "view", "rendering"]
entities_referenced: ["TViewParameters", "ViewFilter"]
concepts_referenced: ["python-interface", "view-rendering"]
related_pages: ["orcfxapi/python/Model.md", "orcfxapi/python/ViewFilter.md"]
last_ingested: "2026-05-05"
---
# Python reference: ViewParameters

## Summary
`ViewParameters` represents the C API `TViewParameters` structure, controlling 3D view rendering. Obtained from `model.defaultViewParameters` and modified before passing to save-model-view methods.

## Key Content

### Construction
```python
params = model.defaultViewParameters
```

### Attributes
Same as `TViewParameters` structure. Additional convenience attributes:
- `RelativeToObject` — alternative to `RelativeToObjectHandle` (accepts `OrcaFlexObject`)
- `DisturbanceVessel` — alternative to `DisturbanceVesselHandle`
- `Filter` — alternative to `FilterHandle` (accepts `ViewFilter` object)

Example:
```python
params = model.defaultViewParameters
filter = OrcFxAPI.ViewFilter()
filter.Add(...)
params.Filter = filter

# equivalent, more verbose:
params.FilterHandle = filter.handle
```
