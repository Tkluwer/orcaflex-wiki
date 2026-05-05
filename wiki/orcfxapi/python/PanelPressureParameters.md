---
title: "Python reference: PanelPressureParameters"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,PanelPressureParameters.htm"
toc_path: "Python interface|Python reference"
source_hash: "1ff827447584017bd6db276a3f5b66ac03c2a615.html"
topics: ["python", "api", "reference", "panel-pressure"]
entities_referenced: ["TPanelPressureParameters"]
concepts_referenced: ["python-interface", "panel-pressure"]
related_pages: ["orcfxapi/python/OrcaFlexVesselObject.md"]
last_ingested: "2026-05-05"
---
# Python reference: PanelPressureParameters

## Summary
`PanelPressureParameters` represents the C API `TPanelPressureParameters` structure. Specifies which components of water pressure to include in the panel pressure calculation.

## Key Content

### Construction
```python
PanelPressureParameters(IncludeHydrostaticPressure=True, IncludeDiffractionPressure=True, IncludeRadiationPressure=True)
```
Default includes all three components.

### Attributes
Same as `TPanelPressureParameters`: `IncludeHydrostaticPressure`, `IncludeDiffractionPressure`, `IncludeRadiationPressure`.
