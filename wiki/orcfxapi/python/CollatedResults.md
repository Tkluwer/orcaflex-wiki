---
title: "Python reference: CollatedResults"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,CollatedResults.htm"
toc_path: "Python interface|Python reference"
source_hash: "9a0ea7ad22d97ac2ae13d32120f6022f817c5815.html"
topics: ["python", "api", "reference", "collated-results", "restart-analysis"]
entities_referenced: ["CollatedResults", "Model", "OrcaFlexObject"]
concepts_referenced: ["python-interface", "restart-analysis", "collated-results"]
related_pages: ["orcfxapi/python/Model.md", "orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/Period.md", "orcfxapi/python/ObjectExtra.md", "orcfxapi/python/ArclengthRange.md", "orcfxapi/python/OrcFxAPImodule.md"]
last_ingested: "2026-05-05"
---
# Python reference: CollatedResults

## Summary
`CollatedResults` implements a Python `with` statement context manager to support extraction of collated results from chains of restart analyses. It allows sharing the same period and restart model selection across multiple result extraction calls, and can be more efficient than individual `TimeHistoryCollated` / `RangeGraphCollated` calls.

## Key Content

### Individual Extraction vs CollatedResults
Individual extraction:
```python
model = OrcFxAPI.Model("restart.sim")
riser = model["Riser1"]
period = OrcFxAPI.SpecifiedPeriod(10.0, 250.0)
Te = riser.TimeHistoryCollated("Effective tension", period, OrcFxAPI.oeEndA)
BM = riser.TimeHistoryCollated("Bend moment", period, OrcFxAPI.oeEndA)
TeRangeGraph = riser.RangeGraphCollated("Effective tension", period)
BMRangeGraph = riser.RangeGraphCollated("Bend moment", period)
```

Using `CollatedResults`:
```python
model = OrcFxAPI.Model("restart.sim")
riser = model["Riser1"]
with OrcFxAPI.CollatedResults(model, OrcFxAPI.SpecifiedPeriod(10.0, 250.0)) as collatedResults:
    Te = collatedResults.TimeHistory(riser, "Effective tension", OrcFxAPI.oeEndA)
    BM = collatedResults.TimeHistory(riser, "Bend moment", OrcFxAPI.oeEndA)
    TeRangeGraph = collatedResults.RangeGraph(riser, "Effective tension")
    BMRangeGraph = collatedResults.RangeGraph(riser, "Bend moment")
```

Individual `TimeHistoryCollated` / `RangeGraphCollated` calls internally create temporary `CollatedResults` instances. Using `CollatedResults` explicitly shares one instance and lets you specify `period` and `restartModels` once only.

### Construction
```python
CollatedResults(model, period=None, restartModels=None)
```
- `model`: a `Model` instance representing the latest model in the restart chain.
- `period`: if omitted, all sample times are returned. For a specified period, `OrcinaDefaultReal()` for `FromTime`/`ToTime` means first sample of first model / last sample of last model.
- `restartModels`: an iterable of integer indices specifying which models to include. Use `restartFileNames` to obtain file names and chain length. If omitted, all models are included.

### Attributes and methods

#### sampleCount
The number of samples in a time history, determined by the constructor's `period` and `restartModels` arguments.

#### SampleTimes
```python
SampleTimes()
```
Returns an array of sample times falling within the specified period, collated for the specified restart models.

#### TimeHistory
```python
TimeHistory(obj, varNames, objectExtra=None)
```
Returns time histories for the specified variable name(s), collated for the specified restart models. `obj` is an `OrcaFlexObject` instance. `objectExtra` is only required for specific results.

#### GetMultipleTimeHistories
```python
GetMultipleTimeHistories(specification)
```
Returns time histories for the specified variables, collated for the specified restart models. Usually more efficient than multiple `TimeHistory` calls. `specification` is an iterable where each element is obtained via `TimeHistorySpecification`. Returns a 2D numpy array: rows correspond to the time axis, each column is a specified variable.

#### RangeGraph
```python
RangeGraph(obj, varName, objectExtra=None, arclengthRange=None)
```
Returns a range graph collated for the specified restart models.

- `obj`: an `OrcaFlexObject` instance (line or turbine).
- `varName`: name of the result variable.
- For a line: `objectExtra` is only required for specific varNames (see `C_RangeGraph4`).
- For a turbine: `objectExtra` specifies the blade index and optionally the clearance line.
- `arclengthRange`: an `ArclengthRange` for a sub-section; if omitted, the entire line/blade is used.

The return value is the same as for `RangeGraph`.

## Cross-References
- [[Model.md|Model]] — model and restart chain
- [[OrcaFlexObject.md|OrcaFlexObject]] — object for result extraction
- [[Period.md|Period]] — period specification
- [[ObjectExtra.md|ObjectExtra]] — object extra specification
- [[ArclengthRange.md|ArclengthRange]] — arc length range
- [[OrcFxAPImodule.md|OrcFxAPI module]] — TimeHistorySpecification helper
