---
title: "MATLAB reference: ofxWizardObject"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxWizardObject < ofxObject"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxWizardObject.htm"
source_hash: "3bf1e881bb6f2378a3ba992da2cd6f6aa2b195d0.html"
topics: [matlab, wizard, line-type, bending-stiffness, plasticity]
related_functions: ["ofxObject.md", "ofxModel.md"]
---
# MATLAB reference: ofxWizardObject

## Description
The class `ofxWizardObject` is the MATLAB interface representation of a line type object or a bending stiffness variable data source object. The reason for its existence is purely to provide access to the C API function `C_InvokeWizard` which operates on these two object types.

This class subclasses `ofxObject` so offers the same Properties and functions, with the addition of the wizard specific function described here.

## Construction
```matlab
linetype = model.CreateObject(ofx.otLineType, 'lt 1')       % Create new line type
linetype = model('lt 1')                                      % Existing line type

bs1 = model.CreateObject(ofx.otBendingStiffness, 'Bending Stiffness1') % Create new bending stiffness
bs2 = model('Bending Stiffness2')                                       % Existing bending stiffness
```

## Properties and functions

### InvokeWizard (for a line type)
```matlab
linetype.InvokeWizard
```
Invokes the line type wizard in OrcaFlex. Before calling, set line type wizard data items:

```matlab
linetype = model.CreateObject(ofx.otLineType)
linetype.WizardCalculation = 'Rope/wire'
linetype.RopeNominalDiameter = 0.03
linetype.RopeConstruction = '6x19 wire with fibre core'
linetype.InvokeWizard
```

### InvokeWizard (for a bending stiffness variable data source)
```matlab
bendingstiffness.InvokeWizard
```
Invokes the plasticity wizard in OrcaFlex. Before calling, set appropriate data items:

```matlab
bs = model.CreateObject(ofx.otBendingStiffness, 'Bending Stiffness1')
bs.StressOD = 0.30
bs.StressID = 0.27
bs.Type = 'Stress-strain table'
bs.Strain = [0, 1, 5]
bs.Stress = [0, 380000, 400000]
bs.InvokeWizard
bs.Hysteretic = 'No'
```

## See Also
- [[ofxObject.md]] — base class for all OrcaFlex objects
- [[ofxModel.md]] — parent model
