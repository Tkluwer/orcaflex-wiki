---
title: "Python interface: Results"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythoninterface,Results.htm"
toc_path: "Python interface"
source_hash: "643bcda7f8475028da563e96763aa6274fed6bb1.html"
topics: ["python", "api", "results", "time-history", "range-graph"]
entities_referenced: ["OrcaFlexLineObject", "OrcaFlexObject", "TPeriod", "TObjectExtra2", "TArclengthRange"]
concepts_referenced: ["time-history-extraction", "range-graphs"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Runningmodels.md", "orcfxapi/python/Period.md", "orcfxapi/python/ObjectExtra.md", "orcfxapi/python/ArclengthRange.md"]
last_ingested: "2026-05-05"
---
# Python interface: Results

## Summary
How to extract time history results and range graphs from OrcaFlex models via the Python interface. Covers the `TimeHistory` and `RangeGraph` methods, parameter specification (variable names, periods, object extras, arc length ranges), and helper functions for constructing API objects.

## Key Content

### Time Histories
To obtain a time history for a variable:

```python
timehistory = myobject.TimeHistory(variableName, period, objectExtra)
```

**Parameters:**
- `variableName` — the name of the variable from the OrcaFlex select results form. Available result variable names can be obtained via:
  ```python
  resultVars = myobject.vars(ResultType.TimeHistory, objectExtra)
  ```
- `period` — a `Period` object. Use `Period(PeriodNum.WholeSimulation)` for the whole simulation, or `SpecifiedPeriod(fromtime, totime)` for a subset. If omitted, the default depends on model state: `Period(PeriodNum.StaticState)` in static state, `Period(PeriodNum.WholeSimulation)` when simulation stopped.
- `objectExtra` — an `ObjectExtra` object representing the C API `TObjectExtra2` structure.

### Time History Examples

Line end moment for `EndA` for the whole simulation:
```python
EndMoment_TH = line.TimeHistory("End Moment", None, OrcFxAPI.oeEndA)
```

Bend moment at a specified arc length for a specified period:
```python
BendMoment_TH = line.TimeHistory("Bend Moment", OrcFxAPI.SpecifiedPeriod(-1.5, 3.4), OrcFxAPI.oeArcLength(34.5))
```

### Range Graphs
Range graphs are obtained from line objects with the `RangeGraph` function:

```python
RangeGraphResults = line.RangeGraph(variableName, period, objectExtra, arclengthRange)
```

Parameters `variableName`, `period`, and `objectExtra` are as described for time histories. `arclengthRange` is optional — an `ArclengthRange` object representing the C API `TArclengthRange`.

The function returns an object whose attributes are the desired range graph arrays:
```python
max_values = RangeGraphResults.Max
```

### Range Graph Examples

Range graph of curvature for the whole simulation:
```python
RangeGraphResults = line.RangeGraph("Curvature")
```

Bend moment range graph for a specified period:
```python
RangeGraphResults = line.RangeGraph("Bend Moment", OrcFxAPI.SpecifiedPeriod(5.0, 7.0))
```
