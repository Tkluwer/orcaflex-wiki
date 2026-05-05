---
title: "Python reference: OrcaFlexVesselObject"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,OrcaFlexVesselObject.htm"
toc_path: "Python interface|Python reference"
source_hash: "41ab06a7da99e7eb994c15d99c4d211b91643801.html"
topics: ["python", "api", "reference", "vessel", "panel-pressure", "air-gap"]
entities_referenced: ["OrcaFlexVesselObject", "OrcaFlexObject", "Diffraction", "PanelPressureParameters", "Period"]
concepts_referenced: ["python-interface", "panel-pressure", "air-gap", "displacement-raos", "spectral-response"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/Diffraction.md", "orcfxapi/python/PanelPressureParameters.md"]
last_ingested: "2026-05-05"
---
# Python reference: OrcaFlexVesselObject

## Summary
`OrcaFlexVesselObject` subclasses `OrcaFlexObject` and adds vessel-specific methods: displacement RAO and spectral response spreadsheets, support geometry tables, air gap reports, air gap points specifications, and time domain panel pressure calculation.

## Key Content

### Construction
```python
vessel = model.CreateObject(OrcFxAPI.ObjectType.Vessel, "vessel2")  # New vessel
vessel = model["vessel2"]  # Existing vessel
```

### Spreadsheet Generation
```python
vessel.SaveDisplacementRAOsSpreadsheet(filename)
vessel.SaveDisplacementRAOsSpreadsheetMem(spreadsheetFileType=SpreadsheetFileType.Xlsx)
vessel.SaveSpectralResponseSpreadsheet(filename)
vessel.SaveSpectralResponseSpreadsheetMem(spreadsheetFileType=SpreadsheetFileType.Xlsx)
vessel.SaveSupportGeometryTable(filename)
vessel.SaveSupportGeometryTableMem(spreadsheetFileType=SpreadsheetFileType.Xlsx)
```
All support .xlsx, .xls, .txt, .csv based on file extension.

### Air Gap
```python
vessel.SaveAirGapReport(filename, period=None)
vessel.SaveAirGapReportMem(spreadsheetFileType=SpreadsheetFileType.Xlsx, period=None)
```
`period` can be `None` for whole simulation.

```python
vessel.AirGapPointsSpecifications
```
Returns iterable of time history specifications for user-defined air gap reporting points. Can be passed to `GetMultipleTimeHistories`.

### Panel Pressure Time History
```python
vessel.PanelPressureTimeHistory(diffraction, resultPanels, period=None, parameters=None)
```
Calculates time domain panel pressure results (`C_GetPanelPressureTimeHistory`).

**Requirements:**
- Vessel must belong to a time domain OrcaFlex model with complete simulation
- `diffraction`: `Diffraction` object of an OrcaWave model with the same vessel, completed calculation, and output option for intermediate results enabled
- `resultPanels`: iterable of 0-based panel indices (each 0 to `PanelCount-1`). Each must belong to this vessel

**Component Requirements:**
- **Diffraction component**: Non-zero contribution only if wave load (1st order) is in vessel's included effects
- **Radiation component**: Non-zero contribution only if:
  - Added mass and damping is in vessel's included effects
  - Logging sample interval equals the integration time step
  - If multibody group exists, it must include ALL diffraction bodies in same order as OrcaWave model
  - To neglect multibody effects, remove vessel from multibody group before simulation

**Performance Tip**: Radiation component is expensive. Use `threadCount` for parallel calculation and `progressHandler` for notifications.

Returns numpy array of shape `[N_t, N_rp]`.
