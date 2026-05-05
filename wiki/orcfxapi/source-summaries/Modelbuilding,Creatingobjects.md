---
title: "Model building: Creating objects"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Modelbuilding,Creatingobjects.htm"
toc_path: "Model building"
source_hash: "10839279de58cea40541b8e360b298e00f9ee4fd.html"
topics: ["model-building", "object-creation", "api-usage"]
entities_referenced: ["C_CreateModel", "C_ClearModel", "C_LoadData", "C_CreateObject"]
concepts_referenced: ["model-building", "object-creation", "object-types", "variable-data-set-objects"]
related_pages: ["Modelbuilding,Introduction.md", "Modelbuilding,Settingthedata.md", "Modelbuilding,Morecomplexdata.md", "Modelbuilding,Anexample.md"]
last_ingested: "2026-05-05"
---
# Model building: Creating objects

## Summary
This page describes the first stage of building an OrcaFlex model through the API: creating objects. It covers three ways to start a model (create empty, clear existing, or load from a data file) and explains how to create objects using `C_CreateObject` with the appropriate object type constants. The page also notes that creating a line before a line type will automatically create a line type, and that variable data set objects can be created using their specific object type constants.

## Key Content

The first stage of model building is to create an empty model. This is done with a call to `C_CreateModel`. Alternatively you may have already created a model and wish to re-use it. In this case call `C_ClearModel` which deletes all objects and returns the general and environment data to their default values. As yet another variant on this theme you may wish to start from a partially built model. This can be done with a call to `C_LoadData` which loads the specified data file into your model.

Then you will need to create all the objects which your model requires using the `C_CreateObject` function.

You may wish to create type objects before their associated objects. For example if you create a line before you have created a line type then a line type is automatically created. If you know how many line types you need it is easier to create them in a loop before you start creating lines.

`C_CreateObject` takes a parameter called `ObjectType` which determines which type of object is created. This parameter should be one of the object type constants defined in `OrcFxAPI.h`. For example to create a vessel pass `otVessel` for this parameter. Note that you can create variable data set objects by using the variable data set object types. For example to create a variable bending stiffness object use the `otBendingStiffness` object type parameter.

## Cross-References

- C_CreateModel -- referenced but page not yet ingested
- C_ClearModel -- referenced but page not yet ingested
- C_LoadData -- referenced but page not yet ingested
- C_CreateObject (including #C_CreateObject_ObjectType anchor) -- referenced but page not yet ingested
