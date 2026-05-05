---
title: "Python interface: Creating objects"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythoninterface,Creatingobjects.htm"
toc_path: "Python interface"
source_hash: "3ebb10823737e54f2fe3f852a2864b88486388c2.html"
topics: ["python", "api", "objects", "model", "creation"]
entities_referenced: ["Model", "OrcaFlexObject"]
concepts_referenced: ["python-interface", "object-creation"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Introduction.md", "orcfxapi/source-summaries/Pythoninterface,Objectdata.md", "orcfxapi/python/Model.md", "orcfxapi/python/OrcaFlexObject.md"]
last_ingested: "2026-05-05"
---
# Python interface: Creating objects

## Summary
How to create and access OrcaFlex model objects via the Python interface. Covers creating an empty model, accessing built-in objects (general, environment), accessing objects by name, enumerating all objects, and creating new objects with `CreateObject`.

## Key Content

### Creating an Empty Model
Create an empty OrcaFlex model by instantiating the `Model` class with no parameters:

```python
import OrcFxAPI
model = OrcFxAPI.Model()
```

### Built-in Objects
The empty model already contains some objects created automatically. The environment and general model objects are available as properties:

```python
general = model.general
environment = model.environment
```

### Accessing Existing Objects
If an existing model is opened, objects within can be accessed by name:

```python
line = model["MyLineName"]
linetype = model["LineType1"]
```

### Enumerating All Objects
A list of all objects in a model is returned by:

```python
modelobjects = model.objects
```

These objects are instances of `OrcaFlexObject` or one of its subclasses, according to the object type.

### Creating New Objects
To add objects, call the `CreateObject` method (which wraps the C API `C_CreateObject` function). The Python method also allows setting an object name in the same call:

```python
linetype = model.CreateObject(OrcFxAPI.ObjectType.LineType, "Line type1")
line = model.CreateObject(OrcFxAPI.ObjectType.Line, "Line1")
vessel = model.CreateObject(OrcFxAPI.ObjectType.Vessel, "FPSO1")
```
