---
title: "Python reference: ArclengthRange"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,ArclengthRange.htm"
toc_path: "Python interface|Python reference"
source_hash: "0b296b24163ceffcf036905e38159ee33d6fc75e.html"
topics: ["python", "api", "reference", "arc-length", "range-graph"]
entities_referenced: ["TArclengthRange"]
concepts_referenced: ["python-interface", "range-graphs"]
related_pages: ["orcfxapi/python/OrcaFlexLineObject.md", "orcfxapi/source-summaries/Pythoninterface,Results.md"]
last_ingested: "2026-05-05"
---
# Python reference: ArclengthRange

## Summary
`ArclengthRange` represents the C API structure `TArclengthRange`, used to specify a sub-section of a line for range graph extraction.

## Key Content

### Construction
Instances are created via helper functions:
```python
arEntireRange()                                    # Full line
arSpecifiedArclengths(FromArclength, ToArclength)  # Arc length range
arSpecifiedSections(FromSection, ToSection)         # Section range
```

### Attributes
Same as `TArclengthRange` structure.
