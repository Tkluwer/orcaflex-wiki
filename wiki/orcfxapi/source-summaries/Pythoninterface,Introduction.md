---
title: "Python interface: Introduction"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythoninterface,Introduction.htm"
toc_path: "Python interface"
source_hash: "dde7481276f0d97370f837dea3eb2ddd0481abb4.html"
topics: ["python", "api", "introduction", "interface"]
entities_referenced: ["Model", "OrcaFlexObject"]
concepts_referenced: ["python-interface", "orcaflex-model"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Installation.md", "orcfxapi/source-summaries/Pythoninterface,Creatingobjects.md", "orcfxapi/source-summaries/Pythoninterface,Objectdata.md", "orcfxapi/source-summaries/Pythoninterface,Results.md", "orcfxapi/source-summaries/Pythoninterface,Runningmodels.md"]
last_ingested: "2026-05-05"
---
# Python interface: Introduction

## Summary
The Python interface to OrcaFlex is a wrapper around the OrcFxAPI DLL that offers significant convenience over the raw C API. Functions that require multiple C API calls with error checking are wrapped into single calls. Object data names can be used directly as Python attribute names. A detailed introduction with source code is available for download from the Orcina website.

## Key Content

### Why Python
Python is an object-orientated, dynamically typed scripting language which offers many advantages for accessing the OrcaFlex API:
- **Interpreted** — no compile or link step required before running scripts
- **Automatic memory management** — the interpreter handles memory management and type casting
- **No variable declarations** — variables need not be declared before use

### How the Python Interface Works
The Python interface wraps the OrcFxAPI DLL and passes function calls onto the C API. Key convenience features:
- Multiple separate C API calls (with error checks) are wrapped into single function calls
- Setting object data is simplified — the interface handles differences in data types
- OrcaFlex object data names can be used as attribute names on Python interface objects

These features make the Python interface a good choice for productive development of pre- and post-processing applications.

### Quick Example
The following script adds a line to an empty model, sets its length, runs and saves the simulation, and displays the maximum effective tension values:

```python
import OrcFxAPI
model = OrcFxAPI.Model() # Create a new model
line = model.CreateObject(OrcFxAPI.ObjectType.Line, "MyLine")
line.Length[0] = 125.0 # Set the length of the first section
model.RunSimulation()
model.SaveSimulation("Test.sim")
# Extract range graph results
rangeResults = line.RangeGraph("Effective Tension")
print rangeResults.Max # display the range graph maximum values
```

### Training Material
A detailed introduction to the Python interface, including source code, is available for download from the Orcina website.
