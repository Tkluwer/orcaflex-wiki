---
title: "TWaveScatterAutomationSpecification"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TWaveScatterAutomationSpecification.htm"
source_hash: "30447751cb2fca3d17af4abe2b8efb322d74f292.html"
topics: [struct, wave-scatter, automation, fatigue-analysis]
related_functions: ["C_SaveWaveScatterAutomationFiles"]
---
# TWaveScatterAutomationSpecification

## Purpose
The `TWaveScatterAutomationSpecification` structure is used to specify wave scatter automation file names when calling `C_SaveWaveScatterAutomationFiles`.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TWaveScatterAutomationSpecification)` before calling a function with a `TWaveScatterAutomationSpecification` parameter. |
| BatchScriptFileName | LPCTSTR | The file name of the batch script automation file. If `NULL` or `""`, no batch script file is written. |
| TextDataFilePath | LPCTSTR | The directory where text data files are written. If `NULL` or `""`, no text data files are written. |
| FatigueAnalysisFileName | LPCTSTR | The file name of the fatigue analysis file. If `NULL` or `""`, no fatigue analysis file is written. |
| FatigueLoadCaseSimulationPath | LPCTSTR | The path to the load case simulation files. Used to form relative paths when generating fatigue analysis data. |

## Unicode and ANSI
The Unicode structure name is `TWaveScatterAutomationSpecificationW` and the ANSI structure name is `TWaveScatterAutomationSpecificationA`.

## Used By
- [[C_SaveWaveScatterAutomationFiles]]
