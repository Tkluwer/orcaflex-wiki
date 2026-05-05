---
title: "Python reference: ExtremeStatisticsSpecification"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,ExtremeStatisticsSpecification.htm"
toc_path: "Python interface|Python reference"
source_hash: "9c8eaee313b9c1758c4119f5b6ae7bc1a1dacf66.html"
topics: ["python", "api", "reference", "extreme-statistics"]
entities_referenced: ["ExtremeStatisticsSpecification", "ExtremeStatistics"]
concepts_referenced: ["python-interface", "extreme-statistics"]
related_pages: ["orcfxapi/python/ExtremeStatistics.md", "orcfxapi/python/OrcFxAPImodule.md"]
last_ingested: "2026-05-05"
---
# Python reference: ExtremeStatisticsSpecification

## Summary
`ExtremeStatisticsSpecification` represents the C API `TExtremeStatisticsSpecification` structure. It is passed to `ExtremeStatistics.Fit()` to specify which distribution to fit and with what parameters.

## Key Content

### Construction
Can be created directly and attributes modified as needed, or via module helper functions:

```python
extremeStatsSpec = ExtremeStatisticsSpecification()
extremeStatsSpec = OrcFxAPI.RayleighStatisticsSpecification(ExtremesToAnalyse)
extremeStatsSpec = OrcFxAPI.LikelihoodStatisticsSpecification(Distribution, Threshold, DeclusterPeriod, ExtremesToAnalyse)
```

### Attributes
The attributes are the same as in `TExtremeStatisticsSpecification` and take the same values.

## Cross-References
- [[ExtremeStatistics.md|ExtremeStatistics]] — the class that consumes this specification
- [[OrcFxAPImodule.md|OrcFxAPI module]] — helper functions for specification creation
