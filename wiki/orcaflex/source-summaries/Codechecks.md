---
title: "Code checks"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Codechecks.htm"
toc_path: "Modelling, data and results|Lines|Code checks"
source_hash: "83d9c993a61ffd6728ce81974b0ce4ca55ecfcdd.html"
topics: [code checks, design standards, API, DNV, BSI, line results, compliance]
entities_referenced: [Line, Code Check]
concepts_referenced: [code checks, design codes, model-wide data, per-line-type data]
related_pages: [Codechecks,APIRP2RD.md, Codechecks,APISTD2RD.md, Codechecks,APIRP1111.md, Codechecks,DNVSTF101.md, Codechecks,DNVOSF201.md, Codechecks,PD8010.md, Codechecks,DNVfunctionalload.md, Codechecks,Propertiesreport.md, Lineresults,Codechecks.md]
last_ingested: "2026-05-05"
---
# Code checks

## Summary
OrcaFlex implements code checks to facilitate compliance verification against design standards published by API, DNV, and BSI. Each code check addresses a particular standard and consists of input data and named results. Code check input data do not influence the course of a simulation, so they can be edited after a simulation has completed without re-running.

## Key Content

### Overview
Standards organisations such as API, DNV, and BSI lay down design standards relevant to analysis work which may be carried out in OrcaFlex. To facilitate checking for compliance with these codes, OrcaFlex implements a number of **code checks**, each of which addresses a particular standard.

A code check consists of a set of input data and a number of named results. You would usually define the input values by consulting the corresponding code for guidance; having done so, and run your OrcaFlex simulation, the relevant output variables will be available for selection and reporting, at which point it should be clear whether or not that particular analysis meets the code requirements.

Note that the code check input data do not influence the course of a simulation. You can, therefore, edit these data *after* a simulation has completed without having to re-run the simulation.

### Implemented Code Checks
The code checks data form gathers together all input data related to code checks. The following code checks are implemented:

1. [[Codechecks,APIRP2RD.md|API RP 2RD]]
2. [[Codechecks,APISTD2RD.md|API STD 2RD]]
3. [[Codechecks,APIRP1111.md|API RP 1111]]
4. [[Codechecks,DNVSTF101.md|DNV ST F101]]
5. [[Codechecks,DNVOSF201.md|DNV OS F201]]
6. [[Codechecks,PD8010.md|PD 8010]]

### Data Form Structure
The data form has a number of different pages -- broadly speaking, one for each code check. The exception to this is the DNV functional load page, which contains data shared between the DNV ST F101 and DNV OS F201 code checks. Some of the code checks require a large amount of input data; data for these may in turn span multiple pages.

### Data Categories
The data fall into two main categories:

- **Model-wide**: Each value has only a single value which applies throughout.
- **Per line type**: Each value is associated with a specific line type and may take a different value for each line type in the model.

### Automation
To automate modifications to code check data, please refer to:
- Batch script: Examples of setting data (section on Code Checks)
- Text data files: Examples of setting data (section on Code Checks)

## Cross-References
- [[Lineresults,Codechecks.md|Line results: Code checks]] -- code check results available on lines
- [[Codechecks,APIRP2RD.md|Code checks: API RP 2RD]]
- [[Codechecks,APISTD2RD.md|Code checks: API STD 2RD]]
- [[Codechecks,APIRP1111.md|Code checks: API RP 1111]]
- [[Codechecks,DNVSTF101.md|Code checks: DNV ST F101]]
- [[Codechecks,DNVOSF201.md|Code checks: DNV OS F201]]
- [[Codechecks,PD8010.md|Code checks: PD 8010]]
- [[Codechecks,DNVfunctionalload.md|Code checks: DNV functional load]]
- [[Codechecks,Propertiesreport.md|Code checks: Properties report]]
