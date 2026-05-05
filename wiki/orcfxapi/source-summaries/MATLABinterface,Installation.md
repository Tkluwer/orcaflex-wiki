---
title: "MATLAB interface: Installation"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABinterface,Installation.htm"
toc_path: "MATLAB interface"
source_hash: "38fcc30e51c12a7845262f3e58aae56231f84d97.html"
topics: ["matlab-interface", "installation", "setup", "configuration"]
entities_referenced: ["ofxModel"]
concepts_referenced: ["matlab-path", "startup-file", "installation", "requirements"]
related_pages: ["MATLABinterface,Introduction.md"]
last_ingested: "2026-05-05"
---
# MATLAB interface: Installation

## Summary
This page covers the requirements and installation procedure for the MATLAB interface to OrcaFlex. It documents the MATLAB version requirement (R2017b or later), the location of the interface files within the OrcaFlex installation directory, and the steps to add the interface to the MATLAB search path. A simple test command is provided to verify the installation.

## Key Content

### Requirements
The OrcaFlex interface to MATLAB requires MATLAB version R2017b or later.

### Installing the MATLAB interface to OrcaFlex
The MATLAB OrcaFlex interface files are included on the OrcaFlex installation CD and are installed when OrcaFlex is installed. The MATLAB OrcaFlex interface files are installed into a folder named OrcFxAPI/MATLAB inside the OrcaFlex installation directory.

### Configuration within MATLAB
The MATLAB OrcaFlex interface files should be added to the MATLAB search path in order for MATLAB to find them. This is done as follows:

```matlab
addpath 'C:\Program Files (x86)\Orcina\OrcaFlex\<version>\OrcFxAPI\MATLAB'
```

If the files are installed in a different location on your system you will need to use the appropriate path.

This only adds the path for the current MATLAB session. To include the path for every session you must include this addpath command in a 'startup.m' file which MATLAB always runs when it is started. See the MATLAB documentation for startup.m.

Once you have added the location of the MATLAB OrcaFlex interface to the MATLAB search path you are ready to start. Create a model as a test:

```matlab
model = ofxModel
```

This should result in the following output (the handle number will differ):

```matlab
model = ofxModel
ofxModel: handle = 12345678
```

## Cross-References
- [[MATLABinterface,Introduction.md|MATLAB interface: Introduction]]
- MATLAB documentation for startup.m (external: http://uk.mathworks.com/help/matlab/matlab_env/startup-options.html)
