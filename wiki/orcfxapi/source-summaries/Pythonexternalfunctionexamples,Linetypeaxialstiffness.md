---
title: "Python external function examples: Line type axial stiffness"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Linetypeaxialstiffness.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "8824e511a16e4bf9356cbaf83dfe407604856608.html"
topics: ["python-external-functions", "examples", "axial-stiffness", "line-type", "instancing", "performance", "calculate-nominal-value"]
entities_referenced: ["Line", "LineType"]
concepts_referenced: ["axial-stiffness", "calculate-nominal-value", "line-type-stiffness", "wall-tension", "node-instantaneous-data", "strain", "segment-instancing"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctions,InstantaneousCalculationData.md", "Pythonexternalfunctionexamples,Introduction.md", "Pythonexternalfunctionexamples,Linetypebendstiffness.md", "Externallycalculatedaxialstiffness.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Line type axial stiffness

## Summary
This page documents a Python external function example implementing linear axial stiffness (EA) as an external function rather than a direct line type value. It covers the key differences from standard external functions: per-segment instancing (one instance per line segment, which can be numerous), the separate `CalculateNominalValue` and `Calculate` methods (nominal stiffness for drawing, wall tension for simulation), and the use of strain values from line node instantaneous calculation data. Performance considerations for Python vs native code are discussed, with a recommendation to prototype in Python and port to native for production workloads.

## Key Content

### Overview
In this example we present a linear axial stiffness, but implemented using an external function, rather than directly specifying an EA value for an OrcaFlex line type. This example comprises only an OrcaFlex data file, `LinearEA.dat`. The Python code is embedded within the data file. You can access the script from the OrcaFlex variable data item. The OrcaFlex pop out editor presents the code in a separate window, with syntax highlighting, which makes for easier reading.

For an overview of the OrcaFlex line model, and the details of precisely where within OrcaFlex your axial stiffness external function is applied, see the line type stiffnesses section.

### Instancing and run time considerations
An instance of the `LinearEA` class is created for each line segment that is assigned a line type using our variable data for axial stiffness. The number of line segments in a model is often large, and so there can be very many instances of your external function, if your line type is used for a lot of the line in the model. Because of this possibility, implementation of line type stiffness by external functions can be more sensitive to the slower execution speed of Python compared to native code.

Our recommendation for line type stiffness external functions is that initial development of mathematical models and test cases can be done in Python, taking advantage of its readability and short development cycle. When moving from that initial development phase to full analysis workloads using line type stiffness external functions for many load cases with large numbers of line segments, a port of your code to a native external function could offer improved run time.

### Code details
The `LinearEA` class has both `Calculate` and `CalculateNominalValue` methods, which OrcaFlex calls for different purposes. The call to `CalculateNominalValue` comes first. For OrcaFlex line objects using a line type that uses our external function for axial stiffness, the nominal value of stiffness is used to draw those lines. Within `CalculateNominalValue`, we assign a constant EA to `info.Value`.

Method `Calculate` should be familiar from other external function examples. For a class that implements an axial stiffness, we assign the wall tension in the line segment to `info.Value`. For emphasis we repeat that the value given to OrcaFlex in `Calculate` is a tension, not a stiffness.

Our function is implementing an axial stiffness. In order to calculate the tension in a line segment, we require a strain value as input to the tension calculation. OrcaFlex provides strain values as part of the node instantaneous calculation data. Each instance of the external function presents strain values for the line segment that it represents. Each line segment has a line node at either end. Of those two nodes, it is the line node closer to End A of the OrcaFlex line which hosts the external function for the segment.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctions,InstantaneousCalculationData.md|Instantaneous Calculation Data]]
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- [[Pythonexternalfunctionexamples,Linetypebendstiffness.md|Line Type Bend Stiffness]]
- [[Externallycalculatedaxialstiffness.md|Externally Calculated Axial Stiffness]] -- native version
