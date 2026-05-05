---
title: "Introduction"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Introduction.htm"
toc_path: "Introduction"
source_hash: "6445bcab91e12186cb077f186bf3379c7a885bbd.html"
topics: ["api", "introduction", "dll", "linking"]
entities_referenced: []
concepts_referenced: ["orcina-api-dll", "language-interfaces"]
related_pages: ["orcfxapi/source-summaries/Overview.md", "orcfxapi/source-summaries/Python.md", "orcfxapi/source-summaries/MATLAB.md", "orcfxapi/source-summaries/C++.md", "orcfxapi/source-summaries/Delphi.md"]
last_ingested: "2026-05-05"
---
# Introduction

## Summary
OrcFxAPI is the programming interface for OrcaFlex, provided as a Windows DLL (`OrcFxAPI.dll`). It allows external programs to drive a subset of OrcaFlex's facilities. The DLL supports both 32-bit and 64-bit processes and requires a machine with OrcaFlex successfully installed (it shares the same dongle-based security module). Language interfaces are provided for Python, MATLAB, C++, and Delphi.

## Key Content

### What OrcFxAPI Is
OrcaFlex can be driven via a programming interface in addition to its normal Windows GUI usage. This interface is provided as a Windows dynamic link library (DLL) named `OrcFxAPI.dll`. It supports both 32-bit and 64-bit processes.

### Requirements
To use the DLL, you must use a computer that has had OrcaFlex installed successfully. The DLL is protected with the same security module (dongle) as OrcaFlex and uses some other shared files.

### Language Support
Instructions on how to link to the DLL are provided for:
- **Python** — recommended for automation and scripting tasks
- **MATLAB** — recommended for automation and scripting tasks
- **C++** — recommended for integrating OrcaFlex with other software
- **Delphi** — recommended for integrating OrcaFlex with other software

### Copyright
Copyright Orcina Ltd. 1987-2026. All rights reserved.
