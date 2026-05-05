---
title: "Python reference: OrcaFlex6DBuoyObject"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,OrcaFlex6DBuoyObject.htm"
toc_path: "Python interface|Python reference"
source_hash: "00c600cc120a6d71e7c843ac6a916c1347e99052.html"
topics: ["python", "api", "reference", "6d-buoy"]
entities_referenced: ["OrcaFlex6DBuoyObject", "OrcaFlexObject", "Model"]
concepts_referenced: ["python-interface", "6d-buoy"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/Model.md"]
last_ingested: "2026-05-05"
---
# Python reference: OrcaFlex6DBuoyObject

## Summary
`OrcaFlex6DBuoyObject` is the Python interface representation of an OrcaFlex 6D buoy. It subclasses `OrcaFlexObject`, inheriting all its attributes and methods, and adds 6D buoy specific methods for support geometry reporting.

## Key Content

### Construction
A new `OrcaFlex6DBuoyObject` is created from a `Model` object:

```python
model = OrcFxAPI.Model()
buoy = model.CreateObject(OrcFxAPI.ObjectType.Buoy6D, "buoy2")
```

Or, where the 6D buoy already exists:

```python
buoy = model["buoy2"]
```

### Attributes and methods

#### SaveSupportGeometryTable
```python
buoy.SaveSupportGeometryTable(filename)
```
Saves the support geometry report to `filename`. The file can be an Excel spreadsheet (`.xlsx` or `.xls`), a tab delimited file (`.txt`), or a comma separated file (`.csv`). The format is determined by the file extension. Implemented via `C_SaveSpreadsheet`.

#### SaveSupportGeometryTableMem
```python
buoy.SaveSupportGeometryTableMem(spreadsheetFileType=SpreadsheetFileType.Xlsx)
```
Saves the support geometry report, returning it as a `bytearray` object. The `spreadsheetFileType` parameter can be `SpreadsheetFileType.Csv`, `SpreadsheetFileType.Tab`, or `SpreadsheetFileType.Xlsx`. Implemented via `C_SaveSpreadsheetMem`.

## Cross-References
- [[OrcaFlexObject.md|OrcaFlexObject]] — base class
- [[Model.md|Model]] — parent model object
