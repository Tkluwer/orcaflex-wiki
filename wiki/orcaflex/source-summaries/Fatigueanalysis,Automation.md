---
title: "Fatigue analysis: Automation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Automation.htm"
toc_path: "Fatigue analysis"
source_hash: "273352d4370c76bab58fa5f72a9e262fd8d3462a.html"
topics: ["fatigue analysis", "automation", "YAML", "batch script", "programming interface", "OrcFxAPI"]
entities_referenced: []
concepts_referenced: ["YAML text fatigue files", "batch script", "batch processing", "OrcaFlex spreadsheet", "OrcFxAPI", "fatigue analysis automation"]
related_pages: ["Fatigueanalysis,Data.md", "Textdatafiles.md", "Textdatafiles,Automatinggeneration.md", "Automation,Batchprocessing.md", "Batchscript,Introduction.md", "Batchscript,Scriptcommands.md", "Batchscript,Automatingscriptgeneration.md", "Automation,Introduction.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Automation

## Summary
This page describes the three methods available for automating OrcaFlex fatigue analyses: YAML text files, batch scripting, and the OrcaFlex programming interface (OrcFxAPI). YAML files follow the same convention as OrcaFlex data file automation, batch scripts provide dedicated fatigue commands, and the programming interfaces support full programmatic control. A critical note covers the YAML comment line required for batch processing to distinguish fatigue files from model files.

## Key Content

### YAML text files
The YAML format fatigue files can be used for automation in exactly the same manner as OrcaFlex data files. In particular the OrcaFlex spreadsheet provides a simple, yet effective, facility for automating the production of text fatigue files.

A typical text fatigue file would load a base file, and then make a small number of modifications. For example:

```
# Type: Fatigue
BaseFile: base.ftg
RadialPosition[1]: Inner
```

**Note:** The comment line in the above example is needed if you are going to batch process YAML text files. Without the comment line, the batch processing code assumes that the YAML file specifies an OrcaFlex model rather than a fatigue analysis.

### Batch script
The batch script facility includes a number of commands for fatigue analysis automation. The available commands are: **Select**, **Load**, **Save**, **Run** and **NewFatigue**. Assignment using the `Name = Value` syntax is also supported.

The following contrived example illustrates all these commands.

```
NewFatigue
  DamageCalculation = "Homogeneous pipe stress"
  AnalysisType = Rainflow
  ArclengthIntervalsCount = 1
  FromArclength[1] = 0.0
  ToArclength[1] = 30.0
  SCF[0] = 1.5
  SNcurveCount = 2
  SNcurveName[2] = ProjectSteel
  Select SNcurve ProjectSteel
    SNDataEnduranceLimit = 0.0
Save fatigue.ftg

Load base.ftg
  RadialPosition[1] = Outer
Run outer.ftg

Load base.ftg
  RadialPosition[1] = Inner
Run inner.ftg
```

The OrcaFlex spreadsheet facility for automating script file generation can be used to generate batch script files for fatigue.

### OrcaFlex programming interface
The C/C++, Delphi, Python and MATLAB programming interfaces to OrcaFlex all support automation of fatigue analysis. As with all other functionality, the Python and MATLAB interfaces are the easiest to use.

## Cross-References
- [[Textdatafiles.md|OrcaFlex data files]] -- automation of YAML text files
- [[Textdatafiles,Automatinggeneration.md|OrcaFlex spreadsheet]] -- automating production of text fatigue files
- [[Automation,Batchprocessing.md|Batch processing]]
- [[Batchscript,Introduction.md|Batch script introduction]]
- [[Batchscript,Scriptcommands.md|Batch script commands]]
- [[Batchscript,Automatingscriptgeneration.md|Automating script generation]]
- [[Automation,Introduction.md|Automation introduction]] -- OrcFxAPI programming interfaces
