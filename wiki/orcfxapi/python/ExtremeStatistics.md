---
title: "Python reference: ExtremeStatistics"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,ExtremeStatistics.htm"
toc_path: "Python interface|Python reference"
source_hash: "18eabc8c777a856f4e190d1393d0512646f38cc0.html"
topics: ["python", "api", "reference", "extreme-statistics"]
entities_referenced: ["ExtremeStatistics", "ExtremeStatisticsSpecification", "ExtremeStatisticsQuery", "ExtremeStatisticsOutput", "OrcaFlexObject"]
concepts_referenced: ["python-interface", "extreme-statistics"]
related_pages: ["orcfxapi/python/ExtremeStatisticsSpecification.md", "orcfxapi/python/ExtremeStatisticsQuery.md", "orcfxapi/python/ExtremeStatisticsOutput.md", "orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/OrcFxAPImodule.md"]
last_ingested: "2026-05-05"
---
# Python reference: ExtremeStatistics

## Summary
`ExtremeStatistics` is the Python interface to the OrcaFlex extreme statistics results analysis functions. It encapsulates the C API workflow: open extreme statistics, optionally calculate excesses over threshold, fit a distribution, and query results.

### Encapsulated C API Functions
- `C_OpenExtremeStatistics`
- `C_CalculateExtremeStatisticsExcessesOverThreshold`
- `C_SimulateToleranceIntervals`
- `C_FitExtremeStatistics`
- `C_QueryExtremeStatistics`
- `C_CloseExtremeStatistics`

### Typical Call Sequence
1. Create an `ExtremeStatistics` object from a time history.
2. Optionally call `ExcessesOverThreshold()` multiple times to determine a suitable threshold for Weibull and GPD distributions.
3. Call `Fit()` to fit the distribution to the data.
4. Call `Query()` to extract results (can be called more than once).

## Key Content

### Construction
Normally created by calling `OrcaFlexObject.ExtremeStatistics`:
```python
extremeStats = model.environment.ExtremeStatistics("Elevation", objectExtra=oeEnvironment(0,0,0))
```

Can also be created directly from raw data:
```python
extremeStats = ExtremeStatistics(values, sampleInterval)
```
Where `values` is an array and `sampleInterval` is the time interval in seconds. Calls `C_OpenExtremeStatistics`.

### Properties and functions

#### Fit
```python
Fit(specification)
```
Fits the distribution specified in `specification`, an instance of `ExtremeStatisticsSpecification`. A specification can be obtained by calling the module helper functions `RayleighStatisticsSpecification()` and `LikelihoodStatisticsSpecification()`. Calls `C_FitExtremeStatistics`.

#### ExcessesOverThresholdCount
```python
ExcessesOverThresholdCount(specification=None)
```
Returns the number of excesses over the threshold in `specification`. If `Fit()` has just been called, `specification` can be omitted. Calls `C_CalculateExtremeStatisticsExcessesOverThreshold`.

#### ExcessesOverThreshold
```python
ExcessesOverThreshold(specification=None)
```
Returns an array of excess values over the threshold. If `Fit()` has just been called, `specification` can be omitted. Calls `C_CalculateExtremeStatisticsExcessesOverThreshold`.

#### ToleranceIntervals
```python
ToleranceIntervals(simulatedDataSetCount=1000)
```
Simulates tolerance intervals for the fitted distribution via `C_SimulateToleranceIntervals`. The `simulatedDataSetCount` parameter specifies the number of simulated data sets, defaulting to 1000 (the OrcaFlex default). Returns an array of tuples of lower and upper interval limits.

#### Query
```python
Query(query)
```
Queries the extreme statistics data once the distribution has been fitted. The `query` parameter is an `ExtremeStatisticsQuery` instance (obtained via `RayleighStatisticsQuery()` or `LikelihoodStatisticsQuery()`). Returns an `ExtremeStatisticsOutput` instance with the same attributes as `TExtremeStatisticsOutput`.

## Cross-References
- [[ExtremeStatisticsSpecification.md|ExtremeStatisticsSpecification]] — distribution specification
- [[ExtremeStatisticsQuery.md|ExtremeStatisticsQuery]] — query parameters
- [[ExtremeStatisticsOutput.md|ExtremeStatisticsOutput]] — query result
- [[OrcaFlexObject.md|OrcaFlexObject]] — source of ExtremeStatistics() method
- [[OrcFxAPImodule.md|OrcFxAPI module]] — helper functions for specification and query creation
