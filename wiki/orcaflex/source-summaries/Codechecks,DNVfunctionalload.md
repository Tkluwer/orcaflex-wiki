---
title: "Code checks: DNV functional load"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Codechecks,DNVfunctionalload.htm"
toc_path: "Modelling, data and results|Lines|Code checks"
source_hash: "81d6830a036ac7301eb2893bef2ac454f32836a3.html"
topics: [code checks, DNV, functional load, environmental load, load separation, static state, simulation file]
entities_referenced: [Line, Code Check]
concepts_referenced: [functional load, environmental load, load separation, static state, simulation file, DNV ST F101, DNV OS F201]
related_pages: [Codechecks.md, Codechecks,DNVSTF101.md, Codechecks,DNVOSF201.md, Simulationfiles.md, Relativepaths.md]
last_ingested: "2026-05-05"
---
# Code checks: DNV functional load

## Summary
Defines how the functional load case is specified for use in the DNV ST F101 and DNV OS F201 code checks, which require separation of functional load from environmental load. The functional load can be specified by either the current model's static state or by reference to an external simulation file. This page contains data shared between both DNV code checks.

## Key Content

### Functional load specified by
To facilitate the requirement to separate the functional load from the environmental load, in the DNV ST F101 and DNV OS F201 code checks, you must specify the functional load case. This is done by selecting either **current model** or **simulation file**.

If **current model** is selected then the static state of the currently active model will be used as the functional load case.

If **simulation file** is selected then you must supply the path (either full path or relative) of a simulation file which represents the functional load case. Typically this will be a static state simulation. If you do specify a dynamic simulation file, the dynamic part will be ignored: the functional loads will be calculated from the static state.

### Requirements for the Functional Load Case
The functional load case should only include contributions from functional loads, i.e. loads arising from the physical existence of the system, so it should not include any form of environmental loading, such as drag from wind and current or a static vessel initial position representing a mean offset due to wave, wind and current.

If the functional load is specified by a simulation file, the file model must be consistent with the currently active model. Any line for which a DNV ST F101 or DNV OS F201 code check result is required must exist, with the same name, in both the currently active model and the functional load case, and must have the same segmentation in both models.

## Cross-References
- [[Codechecks.md|Code checks]] -- overview of all code checks
- [[Codechecks,DNVSTF101.md|Code checks: DNV ST F101]] -- uses this functional load specification
- [[Codechecks,DNVOSF201.md|Code checks: DNV OS F201]] -- uses this functional load specification
- [[Simulationfiles.md|Simulation files]]
- [[Relativepaths.md|Relative paths]]
