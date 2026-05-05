---
title: "MATLAB reference: ofxLinkedStatistics"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxLinkedStatistics"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxLinkedStatistics.htm"
source_hash: "df0e1eee4a9fb57665cffcfdeaf9aa03626c73a3.html"
topics: [matlab, linked-statistics, results]
related_functions: ["ofxObject.md"]
---
# MATLAB reference: ofxLinkedStatistics

## Description
The class `ofxLinkedStatistics` encapsulates the following C API functions: `C_OpenLinkedStatistics2`, `C_QueryLinkedStatistics`, `C_CalculateLinkedStatisticsTimeSeriesStatistics`, `C_CloseLinkedStatistics`.

## Construction
This class is not created directly but is returned by a call to the `ofxObject` function `LinkedStatistics`:

```matlab
linkedstats = line.LinkedStatistics({'Effective Tension', 'Bend Moment'}, ofx.oeArcLength(32.5))
```

## Methods

### Query
```matlab
queryStats = linkedstats.Query(varName, linkedVarName)
```
Queries linked statistics. `varName` and `linkedVarName` must have been included in the list passed to `LinkedStatistics`. Returns a structure representing `TStatisticsQuery`. Example:

```matlab
queryStats = linkedstats.Query('Effective Tension', 'Bend Moment')
```

### TimeSeriesStatistics
```matlab
timeseriesStats = linkedstats.TimeSeriesStatistics(varName)
```
Returns time series statistics. `varName` must be one of the result names passed to `LinkedStatistics`. Returns a structure representing `TTimeSeriesStatistics`. Calls `C_CalculateLinkedStatisticsTimeSeriesStatistics`.

## See Also
- [[ofxObject.md]] — base class with `LinkedStatistics` method
