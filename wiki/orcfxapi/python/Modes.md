---
title: "Python reference: Modes"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,Modes.htm"
toc_path: "Python interface|Python reference"
source_hash: "834d6465e23a1a615cdc6c783c8c88c28fff45c0.html"
topics: ["python", "api", "reference", "modal-analysis", "modes", "dynamics"]
entities_referenced: ["Modes", "ModalAnalysisSpecification"]
concepts_referenced: ["python-interface", "modal-analysis"]
related_pages: ["orcfxapi/python/Model.md", "orcfxapi/python/OrcaFlexLineObject.md"]
last_ingested: "2026-05-05"
---
# Python reference: Modes

## Summary
`Modes` is the Python interface to an OrcaFlex modal analysis. The analysis is performed during construction (via `C_CreateModes`), and the resulting object can be queried for mode periods, mode shapes, mode details, and mode loads. Supports both single line and whole system analysis.

## Key Content

### Construction
```python
Modes(obj, specification=None)
```
Performs a modal analysis for `obj`, which can be either a line (single line analysis) or a model (whole system analysis).

#### ModalAnalysisSpecification
```python
ModalAnalysisSpecification(calculateShapes=True, firstMode=-1, lastMode=-1,
                           includeCoupledObjects=False, anglesReportedInRadians=False)
```
- **calculateShapes**: Whether mode shapes are calculated.
- **firstMode** / **lastMode**: Which modes to extract. -1 for firstMode = lowest; -1 for lastMode = highest. Defaults (-1, -1) extract all modes.
- **includeCoupledObjects**: Whether coupled objects are included in single line analysis. Ignored for whole system analyses.
- **anglesReportedInRadians**: Whether rotational DOF mode shape offsets are in radians (True) or degrees (False).

If `specification` is omitted, the default `ModalAnalysisSpecification` is used. All three are equivalent:
```python
Modes(line)
Modes(line, ModalAnalysisSpecification())
Modes(line, ModalAnalysisSpecification(True, -1, -1, False, False))
```

### Attributes

#### dofCount
Number of degrees of freedom. See `C_CreateModes`.

#### modeCount
Number of modes extracted.

#### nodeNumber, dof, owner
Arrays containing the node number, DOF identifier, and associated object for each DOF. Via `C_GetModeDegreeOfFreedomDetails` and `C_GetModeDegreeOfFreedomOwners`.

#### modeNumber, period
Arrays containing mode number and period for each extracted mode. Via `C_GetModeSummary`.

### Methods

#### modeDetails
```python
modeDetails(index)
```
Returns mode number, period, and mode shape for the mode at `index`. Return value attributes:
- `modeNumber`, `period`
- `shapeWrtGlobal`, `shapeWrtLocal` — arrays of length `dofCount`
- `modeType` — e.g. `ModeType.Transverse`, `ModeType.Inline`
- `percentageInInlineDirection`, `percentageInAxialDirection`, `percentageInTransverseDirection`, `percentageInRotationalDirection`
- `mass`, `stiffness`

```python
modes = Modes(line)
mode = modes.modeDetails(0)
period = mode.period
shapeWrtGlobal = mode.shapeWrtGlobal
modeType = mode.modeType
```

List comprehension for all modes:
```python
modeDetails = [modes.modeDetails(index) for index in range(modes.modeCount)]
```

> **Note:** Modal mass and stiffness are only reported if angles are in radians. Otherwise they return `OrcinaNullReal()`.

#### modeLoadOutputPoints
Array of objects specifying each mode load output point. Each has attributes `owner` (line object) and `arclength`.

#### modeLoad
```python
modeLoad(index)
```
Returns mode load for the mode at `index` as an array indexed like `modeLoadOutputPoints`. Each item has:
- `force`: three translational components (x-shear, y-shear, tension)
- `moment`: three rotational components (x-bend moment, y-bend moment, torque)

## Cross-References
- [[OrcaFlexLineObject.md|OrcaFlexLineObject]] — line objects for single line modal analysis
- [[Model.md|Model]] — whole system model for modal analysis
- C API: `C_CreateModes`, `C_GetModeDegreeOfFreedomDetails`, `C_GetModeDegreeOfFreedomOwners`, `C_GetModeSummary`, `C_GetModeDetails`
