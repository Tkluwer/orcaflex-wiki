---
title: "Python reference: OrcaFlexWizardObject"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,OrcaFlexWizardObject.htm"
toc_path: "Python interface|Python reference"
source_hash: "0e6f51c9faddf798da607afb75aa2fc8c79e175b.html"
topics: ["python", "api", "reference", "wizard"]
entities_referenced: ["OrcaFlexWizardObject", "OrcaFlexObject", "Model"]
concepts_referenced: ["python-interface", "line-type-wizard", "plasticity-wizard"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/Model.md"]
last_ingested: "2026-05-05"
---
# Python reference: OrcaFlexWizardObject

## Summary
`OrcaFlexWizardObject` is the Python interface representation used for a line type or a bending stiffness variable data source. It exists to provide access to the C API function `C_InvokeWizard`, which operates on either a line type or a bending stiffness variable data source. It subclasses `OrcaFlexObject`.

## Key Content

### Construction
A new `OrcaFlexWizardObject` is created from a `Model` object:

```python
lineType = model.CreateObject(ObjectType.LineType, "Line type1")
```

Where the line type already exists:

```python
lineType = model["Line type1"]
```

For a bending stiffness variable data item:

```python
stiffness1 = model.CreateObject(ObjectType.BendingStiffness, "Bending stiffness1")
stiffness2 = model["Bending Stiffness2"]  # refer to existing object
```

### Attributes and methods

#### InvokeWizard (for a line type)
```python
lineType.InvokeWizard()
```
Invokes the line type wizard. Before calling, set the line type wizard data items. Example for a rope/wire line type:

```python
lineType = model["Line type1"]
lineType.WizardCalculation = "Rope/wire"
lineType.RopeNominalDiameter = 0.03
lineType.RopeConstruction = "6x19 wire with fibre core"
lineType.InvokeWizard()
```

#### InvokeWizard (for a bending stiffness variable data source)
```python
stiffness.InvokeWizard()
```
Invokes the plasticity wizard. Before calling, set the appropriate data items. Example:

```python
stiffness = model["Bending stiffness1"]
stiffness.StressOD = 0.30
stiffness.StressID = 0.27
stiffness.Type = "Stress-strain table"
stiffness.Strain = [0, 1, 5]
stiffness.Stress = [0, 380000, 400000]
stiffness.InvokeWizard()
stiffness.Hysteretic = False
```

Calls the C API function `C_InvokeWizard`.

## Cross-References
- [[OrcaFlexObject.md|OrcaFlexObject]] — base class
- [[Model.md|Model]] — parent model object
