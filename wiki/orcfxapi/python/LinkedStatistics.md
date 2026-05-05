---
title: "Python reference: LinkedStatistics"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,LinkedStatistics.htm"
toc_path: "Python interface|Python reference"
source_hash: "0054a74257021393c763486fc57d76117179e25c.html"
topics: ["python", "api", "reference", "linked-statistics"]
entities_referenced: ["LinkedStatistics", "OrcaFlexObject"]
concepts_referenced: ["python-interface", "linked-statistics", "time-series-statistics"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md"]
last_ingested: "2026-05-05"
---
# Python reference: LinkedStatistics

## Summary
`LinkedStatistics` encapsulates the C API functions for linked statistics analysis — computing joint statistics between pairs of result variables. It is not constructed directly but returned by `OrcaFlexObject.LinkedStatistics()`.

### Encapsulated C API Functions
- `C_OpenLinkedStatistics2`
- `C_QueryLinkedStatistics`
- `C_CalculateLinkedStatisticsTimeSeriesStatistics`
- `C_CloseLinkedStatistics`

## Key Content

### Construction
Not created directly. Returned by `OrcaFlexObject.LinkedStatistics()`:

```python
linkedstats = line.LinkedStatistics(["Effective Tension", "Bend Moment"], objectExtra=oeArcLength(32.5))
```

### Methods

#### Query
```python
query_stats = linkedstats.Query(varName, linkedVarName)
```
`varName` and `linkedVarName` are result names that must have been included in the list passed to `LinkedStatistics()`. Calls `C_QueryLinkedStatistics`. Returns a `StatisticsQuery` object representing `TStatisticsQuery` with the same attributes.

#### TimeSeriesStatistics
```python
timeseries_stats = linkedstats.TimeSeriesStatistics(varName)
```
`varName` must be one of the result names included in the list passed to `LinkedStatistics()`. Calls `C_CalculateLinkedStatisticsTimeSeriesStatistics`. Returns a `TimeSeriesStats` object representing `TTimeSeriesStatistics` with the same attributes.

## Cross-References
- [[OrcaFlexObject.md|OrcaFlexObject]] — source of the LinkedStatistics() method
