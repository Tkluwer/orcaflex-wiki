---
title: "Python reference: OrcaFlexLineObject"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,OrcaFlexLineObject.htm"
toc_path: "Python interface|Python reference"
source_hash: "009be36fae8b53ce54e3f576313f8654966a1969.html"
topics: ["python", "api", "reference", "line", "range-graph", "shear7", "viva"]
entities_referenced: ["OrcaFlexLineObject", "OrcaFlexObject", "ArclengthRange", "Period", "ObjectExtra"]
concepts_referenced: ["python-interface", "range-graphs", "line-clashing", "shear7", "viva", "modal-analysis"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/Model.md", "orcfxapi/python/ObjectExtra.md", "orcfxapi/python/ArclengthRange.md"]
last_ingested: "2026-05-05"
---
# Python reference: OrcaFlexLineObject

## Summary
`OrcaFlexLineObject` subclasses `OrcaFlexObject` and adds line-specific methods: arc length queries, range graphs (with X-axis extraction), Euler buckling status, pre-bend geometry, lay azimuth setting, SHEAR7/VIVA file export, and line clashing reports.

## Key Content

### Construction
```python
line = model.CreateObject(OrcFxAPI.ObjectType.Line, "line2")  # New line
line = model["line2"]  # Existing line
```

### Line-Specific Methods

| Method/Property | Description |
|----------|-------------|
| `lineTypeAt(arclength)` | Returns the line type at given arc length position |
| `EulerBucklingLimitExceeded` | Boolean — whether line exceeded Euler buckling limit |
| `NearestNodeArclength(targetArclength)` | Arc length of nearest node to target |
| `NodeArclengths` | Array of reference arc lengths for all nodes |
| `NodeSeabedFrictionTargetPositions` | Seabed friction target positions for each node (requires prior calculation) |
| `NodePreBendGeometry` | Structured array with fields: `arclength`, `pos`, `orientation`, `attitude` per node |
| `SetLayAzimuthFromEndPositions()` | Sets lay azimuth from current end positions |

### Range Graphs
```python
RangeGraphXaxis(varName, arclengthRange=None, period=None)
```
Returns X-axis values only. `arclengthRange` optional for sub-section. `period` only used when line payout is non-zero.

```python
RangeGraph(varName, period=None, objectExtra=None, arclengthRange=None, stormDurationHours=None)
```
Returns object with attributes:
- **Static state / time domain / FD specified period**: `X`, `Min`, `Max`, `Mean`, `StdDev`, `Upper`, `Lower`
- **FD whole simulation**: `X`, `StaticValue`, `StdDev`, `Upper`, `Lower`. If `stormDurationHours` specified, also `MPM`

```python
RangeGraphCollated(varName, period=None, objectExtra=None, arclengthRange=None, restartModels=None)
```
Collated range graph across restart models. Returns same structure as `RangeGraph`.

### SHEAR7/VIVA File Export
All methods require statics calculation completed. Methods save via `C_SaveExternalProgramFile`:

| Method | Description |
|--------|-------------|
| `SaveShear7datFile(filename)` | SHEAR7 .dat file |
| `SaveShear7mdsFile(filename, firstMode, lastMode, includeCoupledObjects)` | SHEAR7 .mds file |
| `SaveShear7outFile(filename)` | SHEAR7 .out file |
| `SaveShear7pltFile(filename)` | SHEAR7 .plt file |
| `SaveShear7anmFile(filename)` | SHEAR7 animation file |
| `SaveShear7dmgFile(filename)` | SHEAR7 damage file |
| `SaveShear7fatFile(filename)` | SHEAR7 fatigue file |
| `SaveShear7strFile(filename)` | SHEAR7 stress file |
| `SaveShear7curvFile(filename)` | SHEAR7 curvature file |
| `SaveShear7zetahystFile(filename)` | SHEAR7 zeta hysteresis file |
| `SaveShear7sthFile(filename)` | SHEAR7 sth file |
| `SaveShear7dthFile(filename)` | SHEAR7 dth file |
| `SaveShear7cthFile(filename)` | SHEAR7 cth file |
| `SaveShear7out1File(filename)` | SHEAR7 out1 file |
| `SaveShear7out2File(filename)` | SHEAR7 out2 file |
| `SaveShear7allOutputFiles(basename)` | All SHEAR7 output files |
| `SaveVIVAInputFiles(dirname)` | VIVA input files |
| `SaveVIVAOutputFiles(basename)` | VIVA output files |
| `SaveVIVAModesFiles(dirname, firstMode, lastMode, includeCoupledObjects)` | VIVA modes files |

For `SaveShear7mdsFile` and `SaveVIVAModesFiles`:
- `firstMode=-1` → lowest numbered mode, `lastMode=-1` → highest numbered mode
- Mode classification: Transverse or Mostly Transverse = "transverse"; Inline or Mostly Inline = "inline"
- Direction determined by SHEAR7 data form "Response" setting
- `SaveVIVAModesFiles` always exports transverse modes (VIVA has no inline VIV)
- `includeCoupledObjects` determines whether coupled objects are included in modal analysis

### Line Clashing
```python
line.SaveLineClashingReport(filename, period=None)
line.SaveLineClashingReportMem(spreadsheetFileType=SpreadsheetFileType.Xlsx, period=None)
```
Saves line clashing report for specified period (or whole simulation if period is None). File types: .xlsx, .xls, .txt, .csv.
