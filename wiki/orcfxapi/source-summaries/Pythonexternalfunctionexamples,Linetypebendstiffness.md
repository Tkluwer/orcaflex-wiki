---
title: "Python external function examples: Line type bend stiffness"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Linetypebendstiffness.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "8432a6ba6b32640243cdaa63142394ff8a272cf3.html"
topics: ["python-external-functions", "examples", "bend-stiffness", "line-type", "euler-buckling", "bend-moment", "curvature"]
entities_referenced: ["Line", "LineType"]
concepts_referenced: ["bend-stiffness", "calculate-nominal-value", "bend-moment-components", "curvature", "euler-buckling-limit", "data-name", "vdnXBendMomentIn"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctionexamples,Linetypeaxialstiffness.md", "Pythonexternalfunctionexamples,Introduction.md", "Externallycalculatedbendstiffness.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Line type bend stiffness

## Summary
This page documents a Python external function example implementing linear line type bending stiffness (EI). It shares many features with the axial stiffness example, with one key difference: the nominal stiffness value returned is used for Euler buckling limit calculation. The `Calculate` method must determine which of four bend moment components (x-in, y-in, x-out, y-out) is being requested via `info.DataName` and return the corresponding bend moment (stiffness times curvature). The page references the OrcFxAPI attribute names (`vdnXBendMomentIn` etc.) and the curvature component dictionary for indexing.

## Key Content

### Overview
In this example we present a linear line type bending stiffness, implemented by external function. Inside the sub-folder there is only OrcaFlex data file `LinearEI.dat`, the external function code is embedded in the data file.

This example has a lot of common features with the line type axial stiffness example. You should read the documentation page for that example, while referring to either the axial or the bend stiffness example data file, before continuing to read here.

One difference between this bend stiffness and the axial stiffness example is that the nominal bend stiffness value returned by our function is used in the OrcaFlex calculation of Euler buckling limit for your line segments. This is an important consideration when you are deciding what value to return to the program, so we mention this usage explicitly.

### Code details
Our comments in this section that go beyond the documentation for the axial stiffness script are all relevant to the `Calculate` method in our `LinearEI` class. In `Calculate`, we assign a moment to `info.Value`, by multiplying the EI from our script by curvature values provided by OrcaFlex.

OrcaFlex reports results for line curvature and bend moment at line ends and mid-segment points. However, the line bending calculations during simulation require bend moments at line nodes. For an overview of the OrcaFlex line model, and the details of precisely where within OrcaFlex your bend stiffness external function is applied, see the line type stiffnesses section.

In the line model documentation, we note that each mid-node should calculate four components of bend moment. Those four bend moment components correspond to the keys of dictionary `curvComponent`. We hope that the OrcFxAPI attribute names, such as `vdnXBendMomentIn`, make it clear which of the node moment components is required at each evaluation. The `info.DataName` attribute contains this request from OrcaFlex, and in our example script is used to index into the dictionary `curvComponent`.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctionexamples,Linetypeaxialstiffness.md|Line Type Axial Stiffness]]
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- [[Externallycalculatedbendstiffness.md|Externally Calculated Bend Stiffness]] -- native version
