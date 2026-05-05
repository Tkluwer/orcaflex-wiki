---
title: "Python reference: ExtremeStatisticsQuery"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,ExtremeStatisticsQuery.htm"
toc_path: "Python interface|Python reference"
source_hash: "2023817122b6e486d2210707a165165d8a618dc2.html"
topics: ["python", "api", "reference", "extreme-statistics"]
entities_referenced: ["ExtremeStatisticsQuery", "ExtremeStatistics"]
concepts_referenced: ["python-interface", "extreme-statistics"]
related_pages: ["orcfxapi/python/ExtremeStatistics.md", "orcfxapi/python/OrcFxAPImodule.md"]
last_ingested: "2026-05-05"
---
# Python reference: ExtremeStatisticsQuery

## Summary
`ExtremeStatisticsQuery` represents the C API `TExtremeStatisticsQuery` structure. It is passed to `ExtremeStatistics.Query()` to specify what extreme statistics results to extract.

## Key Content

### Construction
Can be created directly and attributes modified as needed, or via module helper functions:

```python
query = ExtremeStatisticsQuery()
query = OrcFxAPI.RayleighStatisticsQuery(StormDurationHours, RiskFactor)
query = OrcFxAPI.LikelihoodStatisticsQuery(StormDurationHours, ConfidenceLevel)
```

### Attributes
The attributes are the same as in `TExtremeStatisticsQuery` and take the same values.

## Cross-References
- [[ExtremeStatistics.md|ExtremeStatistics]] — the class that consumes this query
- [[OrcFxAPImodule.md|OrcFxAPI module]] — helper functions for query creation
