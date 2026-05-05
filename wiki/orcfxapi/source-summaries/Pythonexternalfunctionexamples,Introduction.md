---
title: "Python external function examples: Introduction"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Introduction.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "83be0573aec15fff64de2e4e4228ed23d0c5e6fd.html"
topics: ["python-external-functions", "examples", "introduction", "python-setup", "embedded-python"]
entities_referenced: []
concepts_referenced: ["python-external-functions", "python-installation", "embedded-python", "exercises"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctionexamples,Currentfunctions.md", "Pythonexternalfunctionexamples,Externallycalculatedvesselmotion.md", "Pythonexternalfunctionexamples,Linetypeaxialstiffness.md", "Pythonexternalfunctionexamples,Linetypebendstiffness.md", "Pythonexternalfunctionexamples,Linestressexternalresult.md", "Pythonexternalfunctionexamples,Wingangledepthcontrol.md", "Pythonexternalfunctionexamples,Dynamicpositioningsystem.md", "Pythonexternalfunctionexamples,PIDcontroller.md", "Pythonexternalfunctionexamples,Vesselclearanceexternalresult.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Introduction

## Summary
This page introduces the collection of Python external function examples provided with OrcaFlex. It lists all 10 example categories (current functions through PID controller) and recommends starting with the current function examples as they progress from the simplest possible external function. The page also covers two distinct Python setup use cases: users who want to create/edit Python external functions (recommend shared Python installation) and users who only want to run models containing external functions (recommend OrcaFlex embedded Python).

## Key Content

### Overview
Writing external functions can be a complex task with a steep learning curve. We provide a number of examples of external functions which are intended to make the learning process more accessible.

Each example is contained in a separate directory. Initially you should start with the current function examples. These start with the simplest possible example of an external function, and progressively introduce more functionality. The remaining examples cover more complex aspects of external function coding.

The ZIP file contains the code for all of the examples. Each individual example, or collection of related examples, is described in one of the following topics in this section:

1. Current functions
2. Current functions used elsewhere
3. Externally calculated vessel motion
4. Vessel clearance external result
5. Line type axial stiffness
6. Line type bend stiffness
7. Line stress external result
8. Wing angle depth control
9. Dynamic positioning system
10. PID controller

## Running or writing Python external functions
Our recommendations for Python set up are different for these two external function use cases:

1. Users who wish to create their own external functions, or to modify existing functions, therefore users who intend to edit some Python code.
2. Users who want to run OrcaFlex models that contain external function variable data items, but who do not intend to edit any Python code themselves.

For both cases we direct you to our documentation for Python interface installation. However, users who do not intend to edit any Python code may find that the section on OrcaFlex embedded Python is the most relevant section.

For users who wish to create or edit Python external functions, we recommend that you do *not* install the OrcaFlex embedded Python, and instead follow the general instructions so that the end result is a Python installation on your machine that both users and OrcaFlex will share.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctionexamples,Currentfunctions.md|Current Functions Example]]
- [[Pythonexternalfunctionexamples,Currentfunctionsusedelsewhere.md|Current Functions Used Elsewhere]]
- [[Pythonexternalfunctionexamples,Externallycalculatedvesselmotion.md|Vessel Motion Example]]
- [[Pythonexternalfunctionexamples,Vesselclearanceexternalresult.md|Vessel Clearance External Result]]
- [[Pythonexternalfunctionexamples,Linetypeaxialstiffness.md|Line Type Axial Stiffness]]
- [[Pythonexternalfunctionexamples,Linetypebendstiffness.md|Line Type Bend Stiffness]]
- [[Pythonexternalfunctionexamples,Linestressexternalresult.md|Line Stress External Result]]
- [[Pythonexternalfunctionexamples,Wingangledepthcontrol.md|Wing Angle Depth Control]]
- [[Pythonexternalfunctionexamples,Dynamicpositioningsystem.md|Dynamic Positioning System]]
- [[Pythonexternalfunctionexamples,PIDcontroller.md|PID Controller]]
