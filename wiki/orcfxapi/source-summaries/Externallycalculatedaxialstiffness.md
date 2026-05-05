---
title: "Externally calculated axial stiffness"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Externallycalculatedaxialstiffness.htm"
toc_path: "External functions|Native external functions"
source_hash: "ed23b2d3de18d04c2b6d83c6c415be29df1cbda4.html"
topics: ["external-functions", "native-external-functions", "axial-stiffness", "line-type", "statics", "instancing"]
entities_referenced: ["TExtFnInfo", "LineType"]
concepts_referenced: ["external-function-instancing", "nominal-axial-stiffness", "statics-update", "wall-tension", "model-state"]
related_pages: ["Nativeexternalfunctions.md", "Nativeexternalfunctions,Threadsafety.md", "Nativeexternalfunctions,Instantaneouscalculationdata.md"]
last_ingested: "2026-05-05"
---
# Externally calculated axial stiffness

## Summary
This page documents how OrcaFlex line types allow axial stiffness data to be externally calculated via native external functions. Unlike most external functions, which have a one-to-one mapping between data items and external function instances, axial stiffness instances are created per-node due to the fact that many nodes across multiple lines may share a single line type. The external function must support a special nominal value call and is required to update during statics, unlike most other external functions.

## Key Content

### Overview
OrcaFlex line types allow the axial stiffness data to be externally calculated. The procedure involved is more complicated than for other external functions and is described in detail below.

OrcaFlex lines are made up of sections and each section has properties as specified by an OrcaFlex line type. In turn, each section is represented by a number of nodes and segments. Each segment therefore has an axial spring stiffness based on the line type axial stiffness value. It is the **wall tension** in these axial springs that the external function implements.

### External function instancing
For other external functions in OrcaFlex there is a one-to-one relationship between data items specified to be externally calculated and instances of an external function record (`TExtFnInfo`). Externally calculated axial stiffness deviates from this pattern.

The axial stiffness data are specified on the line type form in OrcaFlex. There may be many nodes in potentially many different lines which use the properties of any single line type. Because of this each node in a section with externally calculated axial stiffness has a separate instance of an external function record.

### Nominal axial stiffness
The OrcaFlex calculation needs to know a *nominal* value of axial stiffness for various auxiliary requirements. To cater for this a special call to the external function is made with `lpExtFnInfo->Action` set to `eaCalculateNominalValue`. With this value of Action the external function is requested to return the nominal value of axial stiffness in the `lpExtFnInfo->Value` field.

The value you return should typically be the axial stiffness corresponding to zero strain. If the stiffness is nonlinear then you need to choose a single representative value.

> **Note:** This nominal value call uses different instancing from the other calls to the external function. The nominal value is assumed to be unique to each line type and so the call is made once for each line type with externally calculated axial stiffness. Accordingly the `lpExtFnInfo->ObjectHandle` parameter identifies a line type.
>
> When `lpExtFnInfo->ObjectHandle` identifies a line type then the Action parameter is never equal to `eaCalculate`. The call sequence for line type objects is `eaInitialise`, `eaCalculateNominalValue` and then `eaFinalise`.

## Statics
The other types of external function in OrcaFlex are typically not updated during statics. Axial stiffness external functions differ in that they are required to update their values during statics.

Externally calculated axial stiffness allows you to implement sophisticated dynamic behaviour, such as hysteresis or rate dependence, etc. For such relationships you would typically disable hysteretic or other history-dependent effects during statics. To achieve this you can call `C_GetModelState` -- the model is calculating statics if this returns `msCalculatingStatics`.

## Cross-References
- [[Nativeexternalfunctions.md|Native External Functions]] -- main native external functions page
- [[Nativeexternalfunctions,Threadsafety.md|Thread Safety]] -- thread safety considerations
- [[Nativeexternalfunctions,Instantaneouscalculationdata.md|Instantaneous Calculation Data]]
- `TExtFnInfo` struct (not yet ingested)
- `C_GetModelState` function (not yet ingested)
