---
title: "General data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "c0c6850019a8f0476548b3f12b181a955e41fa4f.html"
topics: [general-data, model-type, units, SI-units, US-units, user-defined-units, inertial-mass, non-inertial-systems, comments, restart-analysis, variation-models, gravitational-acceleration]
entities_referenced: [General]
concepts_referenced: [general-data, model-type, standard-model, variation-model, restart-analysis, parent-model, restart-from, units-system, SI-units, US-units, user-defined-units, inertial-mass, non-inertial-systems, gravitational-acceleration, dimensional-analysis, data-conversion]
related_pages: ["Generaldata,Reset.md", "Generaldata,Logging.md", "Themodel.md", "Datafiles.md"]
last_ingested: "2026-05-05"
---
# General data

## Summary
This page describes the General data form, which specifies data that apply to the whole OrcaFlex model. It covers model type (standard, variation, or restart analysis), parent file name (for variation and restart models), the restart-from time setting, comments (free-form notes), and the units system. The units section is substantial, documenting SI, US, and user-defined unit systems, the concept of inertial vs non-inertial mass units, automatic unit conversion when changing systems, and the dimensional notation ($L$, $M$, $F$, $T$) used throughout OrcaFlex documentation.

## Key Content

### Model type
Displays the type of the current model: **standard**, variation model or restart analysis. This property of the model is fixed when the model is created (e.g. via the file menu) and cannot be directly modified subsequently.

### Parent file name
This displays the parent OrcaFlex model from which the current variation model or restart analysis was created from. This property cannot be directly modified and is only visible for variation and restart models.

### Restart from
For a restart analysis, this is the simulation time in the parent model from which this model restarts.

If a value of ~ is specified, then this model restarts from the end of parent analysis. Otherwise this is a mid-simulation restart.

**Note:** If a mid-simulation restart is specified, then the parent model must record restart state at the time specified here.

### Show restart parent information
Pressing this button activates the corresponding action on the model menu.

### Comments
A free form multi-line text field that can be used to store notes about the model. OrcaFlex does not use this text.

### Units
The **units system** may be chosen to be **SI**, **US** or **user**. Units are defined for length, mass, force, time and temperature, and the value of gravitational acceleration $g$ is also given.

Selecting the **SI** or **US** system will fix the units of length, mass, force, time and temperature and the value of $g$. SI gives length in metres, mass in tonnes, force in kN, time in seconds and temperature in Celsius; US gives length in feet, mass in kips, force in kips, time in seconds and temperature in Fahrenheit.

If neither the SI nor the US systems meets your requirements, then the **user**-defined option gives complete flexibility: you may select individually from the length, mass, force, time and temperature units on offer and also specify a value for $g$.

If the units are changed, then OrcaFlex converts all the existing data in the model from the old units into the new ones.

### Dimensional notation
In this documentation, we generally avoid using specific units. Instead, the dimensions of data items are denoted by $L$ (length), $M$ (mass), $F$ (force), and $T$ (time). For example, density has dimensions $M/L^3$, so tonnes/m^3 in SI units or kips/ft^3 in US units.

### Inertial mass and non-inertial systems
**Note:** For any given set of length, force and time units, there is a corresponding **inertial** mass unit, which is the mass that would be accelerated at 1 unit of acceleration when one unit of force was applied. For example in the US units system the unit of acceleration is 1 ft/s^2 and the unit of force is 1 kip force, so the inertial mass unit is 1 kiloslug (= 1000 slugs = approximately 32000 pounds mass), since a 1 kip force applied to a 1000 slug mass would give an acceleration of 1 ft/s^2.

**Note:** US units, and many of the possible user-defined units systems, are **non-inertial systems**: they use mass units that are **not** the inertial mass unit for their length, force and time units. You should be aware that this help document assumes, as do most text books, that any terms involving mass units (so mass, moment of inertia, density etc.) are expressed in the inertial mass unit, **not** the non-inertial mass unit used by the unit system. OrcaFlex automatically allows for this when you use US units or any user defined system which is non-inertial.

## Cross-References
- [[Generaldata,Reset.md|General data: Reset]] -- line reset representation settings
- [[Generaldata,Logging.md|General data: Logging]] -- logging settings
- [Variation models](Variationmodels.htm)
- [Restart analyses](Restartanalyses.htm)
- [File menu](Filemenu.htm) -- where model type is set at creation
- [Model menu -- show restart parent information](Modelmenu.htm#MenuModelShowRestartParentInformation)
