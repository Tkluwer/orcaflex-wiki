---
title: "MATLAB interface: Introduction"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABinterface,Introduction.htm"
toc_path: "MATLAB interface"
source_hash: "99bf3ed66320b9bebe525126f31075b844859a0e.html"
topics: ["matlab-interface", "introduction", "syntax", "comparison"]
entities_referenced: ["ofxModel", "ofx"]
concepts_referenced: ["matlab-interface-overview", "1-based-indexing", "class-naming", "constants"]
related_pages: ["MATLABinterface,Anexample.md", "MATLABinterface,Installation.md", "MATLABinterface,Creatingobjects.md", "MATLABinterface,Objectdata.md", "MATLABinterface,Runningmodels.md", "MATLABinterface,Results.md"]
last_ingested: "2026-05-05"
---
# MATLAB interface: Introduction

## Summary
This page introduces the MATLAB OrcaFlex interface, a set of M-files and a MATLAB Mex file that provide access to the OrcaFlex API from the MATLAB environment. It highlights key differences from the Python interface: 1-based indexing (vs Python's 0-based), use of `()` brackets for indexed data (vs `[]`), `ofx` class prefix (vs `OrcFxAPI`), and the `ofx` static class for constants and global functions. A short example script demonstrates creating a line, running a simulation, and extracting range graph results.

## Key Content

### Overview
The MATLAB OrcaFlex interface is a set of M-files and a MATLAB Mex file that provide access to the OrcaFlex API from within the MATLAB environment. The MATLAB OrcaFlex interface offers the same features and advantages over the C API as does the Python OrcaFlex interface, see the Python introduction for more information.

### Differences from the Python interface
The MATLAB interface uses similar syntax and usage patterns as the Python interface but there are some differences, the main ones are:

1. Indexed data items require () not [] brackets.
2. Indexing is 1 based (the Python interface uses zero based indexing).
3. Class names are prefixed with 'ofx' rather than 'OrcFxAPI'.
4. OrcaFlex constants and global functions are contained in the static class ofx.

### Example script
The following example script adds a line to an empty model, sets its length, runs and saves the simulation, and then displays the maximum effective tension values occurring during the simulation:

```matlab
model = ofxModel; % Create a new model
line = model.CreateObject(ofx.otLine, 'MyLine'); % Create a line and give it a name
line.Length(1) = 125.0; % Set the length of the first section
model.RunSimulation;
model.SaveSimulation('Test.sim');
rangeResults = line.RangeGraph('Effective Tension'); 
rangeResults.Max % display the range graph maximum values
```

See MATLAB interface: Example for a more comprehensive example.

## Cross-References
- [[MATLABinterface,Anexample.md|MATLAB interface: Example]]
- [[MATLABinterface,Installation.md|MATLAB interface: Installation]]
- [[MATLABinterface,Creatingobjects.md|MATLAB interface: Creating objects]]
- [[MATLABinterface,Objectdata.md|MATLAB interface: Object data]]
- [[MATLABinterface,Runningmodels.md|MATLAB interface: Running models]]
- [[MATLABinterface,Results.md|MATLAB interface: Results]]
- Python interface introduction (not yet ingested: Pythoninterface,Introduction.htm)
