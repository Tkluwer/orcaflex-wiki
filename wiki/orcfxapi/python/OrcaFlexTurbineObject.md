---
title: "Python reference: OrcaFlexTurbineObject"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,OrcaFlexTurbineObject.htm"
toc_path: "Python interface|Python reference"
source_hash: "ce8ab34e97da136c921e5312a322562226c93f4d.html"
topics: ["python", "api", "reference", "turbine"]
entities_referenced: ["OrcaFlexTurbineObject", "OrcaFlexObject", "Model"]
concepts_referenced: ["python-interface", "turbine", "range-graph"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/Model.md", "orcfxapi/python/Period.md", "orcfxapi/python/ObjectExtra.md", "orcfxapi/python/ArclengthRange.md"]
last_ingested: "2026-05-05"
---
# Python reference: OrcaFlexTurbineObject

## Summary
`OrcaFlexTurbineObject` is the Python interface representation of an OrcaFlex turbine. It subclasses `OrcaFlexObject`, inheriting all its attributes and methods, and adds turbine-specific methods for blade node queries and range graphs.

## Key Content

### Construction
A new `OrcaFlexTurbineObject` is created from a `Model` object:

```python
model = OrcFxAPI.Model()
turbine = model.CreateObject(OrcFxAPI.ObjectType.Turbine, "turbine2")
```

Or, where the turbine already exists:

```python
turbine = model["turbine2"]
```

### Attributes and methods

#### NearestBladeNodeArclength
```python
NearestBladeNodeArclength(targetArclength)
```
Returns the arc length of the nearest node to `targetArclength`.

#### BladeNodeArclengths
```python
BladeNodeArclengths
```
Returns an array containing the arc length of each node in a turbine blade.

#### RangeGraphXaxis
```python
RangeGraphXaxis(varName, arclengthRange=None, period=None)
```
Returns an array of the `RangeGraph` X values only. The `arclengthRange` parameter can be omitted or set to `None` for the entire turbine blade. The `period` parameter is not used.

#### RangeGraph
```python
RangeGraph(varName, period=None, objectExtra=None, arclengthRange=None, stormDurationHours=None)
```
- `varName`: name of the result variable required.
- `period`: a `Period` object; if omitted or `None`, the default depends on model state (see Python interface: Results).
- `objectExtra`: an `ObjectExtra` used to specify the blade index, and optionally the clearance line for line clearance results.
- `arclengthRange`: an `ArclengthRange` to specify a sub-section of the blade. If omitted, the range graph for the entire blade is returned.
- `stormDurationHours`: not used.

For static state, time domain dynamics, or frequency domain dynamics for specified period, the return object has attributes: `X`, `Min`, `Max`, `Mean`, `StdDev`, `Upper`, `Lower`:

```python
rangegraph = turbine.RangeGraph("Bend moment", objectExtra=OrcFxAPI.oeTurbine(1))
rangegraph_MaxValues = rangegraph.Max
```

For frequency domain dynamics of a specified period, the output is based on synthesised time histories.

If a progressHandler has been set, it will be called during this operation.

#### RangeGraphCollated
```python
RangeGraphCollated(varName, period=None, objectExtra=None, arclengthRange=None, restartModels=None)
```
Returns a range graph collated for the specified restart models.

- `varName`: name of the result variable required.
- `period`: if omitted, all sample times are returned. For a specified period, `OrcinaDefaultReal()` for `FromTime` or `ToTime` means the first sample of the first model or the last sample of the last model respectively.
- `objectExtra`: an `ObjectExtra` to specify the blade index and optionally the clearance line.
- `arclengthRange`: an `ArclengthRange` for a sub-section of the blade.
- `restartModels`: an iterable of integer indices specifying which models to include. Use `restartFileNames` to obtain file names and chain length. If omitted, all models in the restart chain are included.

If a progressHandler has been set, it will be called during this operation.

The return value is the same as for `RangeGraph`.

## Cross-References
- [[OrcaFlexObject.md|OrcaFlexObject]] — base class
- [[Model.md|Model]] — parent model object
- [[Period.md|Period]] — period specification
- [[ObjectExtra.md|ObjectExtra]] — object extra specification
- [[ArclengthRange.md|ArclengthRange]] — arc length range
