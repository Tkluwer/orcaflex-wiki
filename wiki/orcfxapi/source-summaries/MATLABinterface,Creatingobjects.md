---
title: "MATLAB interface: Creating objects"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABinterface,Creatingobjects.htm"
toc_path: "MATLAB interface"
source_hash: "12e2d0b6aad1df2e721a93d3f5f796c6d86db5a3.html"
topics: ["matlab-interface", "object-creation", "model-building", "ofxModel", "ofxObject"]
entities_referenced: ["ofxModel", "ofxObject", "OrcaFlexObject"]
concepts_referenced: ["model-creation", "object-creation", "object-deletion", "object-access"]
related_pages: ["MATLABinterface,Introduction.md", "MATLABinterface,Anexample.md", "MATLABinterface,Runningmodels.md"]
last_ingested: "2026-05-05"
---
# MATLAB interface: Creating objects

## Summary
This page documents how to create, access, and delete objects within an OrcaFlex model using the MATLAB interface. It covers the `ofxModel` constructor for creating empty models, accessing built-in objects like environment and general, retrieving objects by name, listing all objects via the `objects` property, creating new objects with `CreateObject`, and deleting objects with `DestroyObject`. References to the underlying C API functions are provided.

## Key Content

### Creating an empty model
To create an empty OrcaFlex model, create an instance of the MATLAB interface class `ofxModel` with no parameters:

```matlab
model = ofxModel
```

The empty model contains some objects created for you, including the environment and the general model objects. These can be accessed using the following code:

```matlab
general = model.general
environment = model.environment
```

### Accessing existing objects
If an existing model is opened then the model objects within can be accessed from the MATLAB model like this:

```matlab
line = model('LineName')
linetype = model('LineType1')
```

### Listing all objects
A cell array of all the objects existing in an OrcaFlex model is returned by calling:

```matlab
modelobjects = model.objects

modelobjects = 

1x7 cell array

Columns 1 through 6

    {1x1 ofxObject}    {1x1 ofxObject}    {1x1 ofxObject}    {1x1 ofxObject}    {1x1 ofxObject}    {1x1 ofxObject}

Column 7

    {1x1 ofxObject}

modelobjects{2}.Name

ans =

    'Environment'
```

These objects are instances of `OrcaFlexObject` or one of its subclasses, according to the object type requested.

### Building a cell array of names
The following code uses MATLAB's `cellfun` function to build a cell array of object names:

```matlab
names = cellfun(@(obj) obj.Name, model.objects, 'UniformOutput', false)

names = 

1x7 cell array

Columns 1 through 6

    {'General'}    {'Environment'}    {'Friction coeffi...'}    {'Line contact data'}    {'Code checks'}    {'SHEAR7 data'}

Column 7

    {'VIVA data'}

names{3}

ans =

    'Friction coefficients'
```

### Creating new objects
To create new objects in the model, you need to call `ofxModel.CreateObject` which itself calls the C API `C_CreateObject` function. The MATLAB interface `CreateObject` function also allows you to specify an object name in the same function call. For example, MATLAB code to create a line type, a line and a vessel is shown below:

```matlab
linetype = model.CreateObject(ofx.otLineType, 'Line type1')
line = model.CreateObject(ofx.otLine, 'Line1')
vessel = model.CreateObject(ofx.otVessel, 'FPSO1')
```

### Deleting objects
Objects can be deleted from the model using the following code (see `ofxModel.DestroyObject`):

```matlab
model.DestroyObject('Line1')
```

or, by object reference:

```matlab
model.DestroyObject(line)
```

## Cross-References
- [[MATLABinterface,Introduction.md|MATLAB interface: Introduction]]
- [[MATLABinterface,Anexample.md|MATLAB interface: An example]]
- [[MATLABinterface,Runningmodels.md|MATLAB interface: Running models]]
- `ofxModel` reference (not yet ingested)
- `ofxObject`/`OrcaFlexObject` reference (not yet ingested)
- `C_CreateObject` function (not yet ingested)
