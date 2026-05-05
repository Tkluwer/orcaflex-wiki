---
title: "Python reference: ViewFilter"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,ViewFilter.htm"
toc_path: "Python interface|Python reference"
source_hash: "5302c3f1442a235797a0f956f267cae9836be615.html"
topics: ["python", "api", "reference", "view", "filter"]
entities_referenced: ["ViewFilter", "ViewParameters"]
concepts_referenced: ["python-interface", "view-rendering", "view-filter"]
related_pages: ["orcfxapi/python/ViewParameters.md", "orcfxapi/python/Model.md"]
last_ingested: "2026-05-05"
---
# Python reference: ViewFilter

## Summary
`ViewFilter` controls which components of a model are drawn. Encapsulates `C_CreateViewFilter`, `C_ViewFilterAddItem`, and `C_DestroyViewFilter`. Used with `ViewParameters` to filter 3D view rendering.

## Key Content

### Usage Pattern
1. Create the filter object
2. Call `Add` to define each filter item
3. Assign to `ViewParameters.Filter`

### Construction
```python
ViewFilter()  # Creates empty view filter
```

### Methods
```python
Add(propertyName, action, namePattern, typePattern)
```
Four text values defining a view filter item.
