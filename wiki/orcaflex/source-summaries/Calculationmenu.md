---
title: "Calculation menu"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Calculationmenu.htm"
toc_path: "User interface|Menus"
source_hash: "4625c4e174a5f4e9b15194be049eeb89344b26c7.html"
topics: [user-interface, menus, calculation, statics, dynamic-simulation, batch-processing, line-setup-wizard, wave-scatter-conversion, post-calculation-actions, warnings]
entities_referenced: [Winch, Vessel]
concepts_referenced: [statics-analysis, dynamic-analysis, batch-processing, simulation-stages, post-calculation-actions, parallel-processing, warnings, line-setup-wizard, wave-scatter-conversion]
related_pages: ["Menus.md", "Filemenu.md", "Editmenu.md", "Modelmenu.md", "Viewmenu.md", "Replaymenu.md", "Graphmenu.md", "Resultsmenu.md", "Toolsmenu.md", "Workspacemenu.md", "Windowmenu.md", "Helpmenu.md", "Staticanalysis.md", "Dynamicanalysis,Timedomainsolution.md", "Modelstates.md", "Statusbar.md", "Toolbar.md"]
last_ingested: "2026-05-05"
---
# Calculation menu

## Summary
The Calculation menu provides all commands for executing and controlling analyses in OrcaFlex. It covers statics calculations, dynamic simulation control (run, pause, extend, reset), post-calculation actions, warning review, and various analysis tools including the line setup wizard, wave scatter conversion, and batch processing. It is the primary interface for running simulations and managing the computational workflow.

## Key Content

### Statics
Start the [[Staticanalysis.md|statics calculation]]. Progress and any error messages that occur are reported in the statics progress window. The statics calculation can be interrupted by clicking the reset button.

### Run dynamic simulation
Start a dynamic simulation. If necessary, OrcaFlex will automatically do a statics calculation first. During the simulation, the [[Statusbar.md|status bar]] shows the current simulation time and an estimate of the time that the simulation will take, and all 3D view windows and graphs are updated at regular intervals.

### Pause dynamic simulation
Pause the simulation. To save the results of a part-run simulation you need to pause it first. The simulation can be restarted by clicking the run button.

### Extend dynamic simulation
This facility is only available when the current simulation is either paused or completed. It adds another stage to the current simulation, without having to reset. You are asked to specify the length of the new stage. You can then continue the simulation, without having to restart it from the beginning. This is particularly useful if you find that a simulation has not been run for long enough.

Note that data for the new stage, e.g. for winch control and vessel prescribed motion, are initially set to be the same as for the previous stage. However, the data for the new stage can be edited because the new stage has not yet started.

### Reset
Reset the model, discarding any existing results. The model can then be edited or a new model loaded.

### Execute post calculation actions
Executes any post calculation actions that are defined, for the purpose of debugging those actions.

### View warnings
Display a window allowing you to review all warnings displayed by OrcaFlex during a calculation (statics or dynamics).

This feature is particularly useful for simulations run in batch mode or by Distributed OrcaFlex, where user intervention is not desirable and warnings are not displayed.

### Line setup wizard
Open the line setup wizard. The wizard is only available when the current simulation is in reset state.

### Wave scatter conversion
Open the wave scatter conversion form. This is a tool to convert a scatter table of sea states to a scatter table of regular (i.e. individual) waves.

### Batch processing
Open the batch processing form, used for performing multiple unattended analyses.

## Cross-References
- [[Staticanalysis.md|Statics calculation]]
- [[Statusbar.md|Status bar]] -- shows simulation time and estimates
- [[Dynamicanalysis,Timedomainsolution.md|Dynamic simulation]] -- the simulation started by Run
- [[Modelstates.md|Model states]] -- paused, completed, reset states
- [Text windows -- Statics progress window](Textwindows.htm#StaticsProgressWindow)
- [Extend simulation -- simulation stages](Dynamicanalysis.htm#SimulationStages)
- [Winch control](Winches,Control.htm)
- [Vessel prescribed motion](Vesseldata,Prescribedmotion.htm)
- [Post calculation actions](Generaldata,Postcalculationactions.htm)
- [Batch mode](Automation,Batchprocessing.htm)
- [Distributed OrcaFlex](DistributedOrcaFlex.htm)
- [Line setup wizard](Linesetupwizard.htm)
- [Wave scatter conversion](Wavescatterconversion,Introduction.htm)
