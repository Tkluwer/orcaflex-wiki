---
title: "MATLAB reference: ofxExtremeStatistics"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxExtremeStatistics(values, sampleInterval)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxExtremeStatistics.htm"
source_hash: "da98edbd1216904971b1173941298d2ce1650c35.html"
topics: [matlab, extreme-statistics, results]
related_functions: ["ofx.md", "ofxObject.md"]
---
# MATLAB reference: ofxExtremeStatistics

## Description
The class `ofxExtremeStatistics` is the MATLAB interface to the OrcaFlex extreme statistics results analysis functions. This class encapsulates: `C_OpenExtremeStatistics`, `C_CalculateExtremeStatisticsExcessesOverThreshold`, `C_SimulateToleranceIntervals`, `C_FitExtremeStatistics`, `C_QueryExtremeStatistics`, `C_CloseExtremeStatistics`.

The typical call sequence is:
1. Create an `ofxExtremeStatistics` object.
2. Optionally call `ExcessesOverThreshold` to determine a suitable threshold for Weibull and GPD distributions.
3. Call `Fit` to fit the distribution to the data.
4. Call `Query` to extract results (can be called more than once).

## Construction
```matlab
extremeStats = line.ExtremeStatistics('Elevation', ofx.oeEnvironment(0,0,0))
extremeStats = ofx.ExtremeStatistics(values, sampleInterval)
```
The `values` parameter is an array of values and `sampleInterval` is the time interval in seconds between them. Calls `C_OpenExtremeStatistics`.

## Methods

### Fit
```matlab
extremeStats.Fit(specification)
```
Fits the distribution specified by `specification`. The `specification` is a structure corresponding to `TExtremeStatisticsSpecification`, obtained from `ofx.RayleighStatisticsSpecification` or `ofx.LikelihoodStatisticsSpecification`. Calls `C_FitExtremeStatistics`.

### ExcessesOverThresholdCount
```matlab
count = extremeStats.ExcessesOverThresholdCount(specification)
```
Returns the number of excesses over the threshold. If `Fit` has just been called, `specification` can be omitted.

### ExcessesOverThreshold
```matlab
excesses = extremeStats.ExcessesOverThreshold(specification)
```
Returns an array of excess values over the threshold. If `Fit` has just been called, `specification` can be omitted.

### ToleranceIntervals
```matlab
intervals = extremeStats.ToleranceIntervals([simulatedDataSetCount])
```
Simulates tolerance intervals for the fitted distribution. The `simulatedDataSetCount` defaults to 1000. Returns an array of interval structures (`TInterval`).

### Query
```matlab
extremeStatsOutput = extremeStats.Query(query)
```
Queries extreme statistics data once the distribution has been fitted. The `query` parameter is a structure from `ofx.RayleighStatisticsQuery` or `ofx.LikelihoodStatisticsQuery`. Returns a structure with the same fields as `TExtremeStatisticsOutput`.

## See Also
- [[ofx.md]] — static utility class with helper functions
- [[ofxObject.md]] — base class with `ExtremeStatistics` method
