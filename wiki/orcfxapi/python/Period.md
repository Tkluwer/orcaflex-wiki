---
title: "Python reference: Period"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,Period.htm"
toc_path: "Python interface|Python reference"
source_hash: "d2ee6b76ab6dd8678dcf4d8cb5224e6e90595100.html"
topics: ["python", "api", "reference", "period", "results"]
entities_referenced: ["TPeriod"]
concepts_referenced: ["python-interface", "time-history-extraction", "simulation-period"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/source-summaries/Pythoninterface,Results.md"]
last_ingested: "2026-05-05"
---
# Python reference: Period

## Summary
`Period` represents the C API structure `TPeriod`, used to specify the time period for result extraction (time histories, range graphs, etc.).

## Key Content

### Construction
```python
Period(periodNum)
```
Where `periodNum` defines the period type (e.g., `PeriodNum.WholeSimulation`, `PeriodNum.StaticState`). See `TPeriod` documentation for all values.

For a custom period, use the helper function:
```python
SpecifiedPeriod(FromTime=0.0, ToTime=0.0)
```

### Attributes
Same as `TPeriod` structure. See `TPeriod` documentation for details.
