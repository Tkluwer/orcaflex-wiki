---
title: "File menu"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Filemenu.htm"
toc_path: "User interface|Menus"
source_hash: "00a96ce54662700bd40e4c752f309f17e66c232b.html"
topics: [user-interface, menus, file-operations, new, open, save, print, export, data-files, simulation-files, distributed-orcaflex]
entities_referenced: []
concepts_referenced: [data-files, simulation-files, binary-file-format, text-file-format, restart-analysis, variation-models, libraries, file-comparison, distributed-computing]
related_pages: ["Datafiles.md", "Modelstates.md", "Menus.md", "Calculationmenu.md"]
last_ingested: "2026-05-05"
---
# File menu

## Summary
This page documents every item on the OrcaFlex File menu. The menu provides commands for creating new models (including variation models and restart analyses), opening and saving data files (.dat, .yml), simulation files (.sim), and OrcaWave results files (.owr), opening data from simulation files, comparing two models' data, copying file path information to the clipboard, submitting files to Distributed OrcaFlex, managing printers, printing views/graphs/spreadsheets, accessing most-recently-used files, and exiting the program.

## Key Content

### New
Deletes all objects from the model and resets data to default values.

### New variation model
Deletes all objects from the model and creates a new variation model, tracking changes against a parent model selected by the user.

### New restart analysis
Deletes all objects from the model and creates a new restart analysis, restarting from a parent model selected by the user.

### Open
Open an OrcaFlex file -- either a data file (.dat or .yml), simulation file (.sim) or OrcaWave results file (.owr).

You can also open an OrcaFlex file from Windows Explorer by dragging and dropping onto the OrcaFlex window, or by double-clicking on the file.

If you open a data file then OrcaFlex reads in the data, whereas if you select a simulation file then OrcaFlex reads in both the data and the simulation results. To read just the data from a simulation file, you can use the open data menu item.

### Save
Save an OrcaFlex file -- either a data file (.dat or .yml) or a simulation file (.sim) -- to the currently selected file name. If a file of that name already exists then it is overwritten.

If calculation results (either statics or dynamics) are available then a simulation file will be saved. Otherwise a data file will be saved.

**Note:** You cannot save a dynamic simulation while it is running -- you must pause the simulation first.

### Save as
This is the same as save but allows you to specify the file name to save to.

When saving data you can choose either the binary file format (.dat) or the text file format (.yml) from the _save as type_ drop down list.

### Open data
Read the data from an existing data file, simulation file or OrcaWave results file, replacing the existing model. If a simulation file is specified then OrcaFlex reads just the data from it, ignoring the simulation results in the file.

### Save data
Save the data to the currently selected file name, using extension .dat or .yml. If a file of that name already exists then it is overwritten.

### Save data as
This is the same as save data but allows you to specify the file name to save to.

You can choose either the binary file format (.dat) or the text file format (.yml) from the _save as type_ drop down list.

### Compare data
Compares the data of two OrcaFlex models.

### Open containing folder
Opens a file explorer window and selects the current file.

### Copy to clipboard
Opens a sub-menu that allows you to copy the following text to the clipboard:

- **File name**: the name of the current file, excluding any drive and directory components
- **Full path**: the full path of the current file
- **Directory**: the directory which contains the current file

### Properties
Displays the system file properties dialog for the current file. This is mainly intended to make it easier to find the full path for files with long names.

### Submit to Distributed OrcaFlex
Submit the current file for processing by Distributed OrcaFlex. For this option to be available, either the Distributed OrcaFlex viewer or client must also be installed on the machine.

### Selected printer
Allows you to change the selected printer.

### Printer setup
Opens the Windows **printer setup** dialog.

### Print
Display the print form dialog, allowing you to print 3D views, graphs, spreadsheets or text Windows.

### Most recent files
List of the most recently used files. Selecting an item on the list causes the file to be opened.

### Exit
Close OrcaFlex.

## Cross-References
- [[Datafiles.md|Data files]] (.dat/.yml formats)
- [Simulation files](Simulationfiles.htm) (.sim format)
- [OrcaWave results files](Importinghydrodynamicdata,OrcaWave.htm) (.owr format)
- [Variation models](Variationmodels.htm)
- [Restart analyses](Restartanalyses.htm)
- [Installing OrcaFlex -- Orcina shell extension](InstallingOrcaFlex.htm#OrcinaShellExtension)
- [[Calculationmenu.md|Calculation menu -- pause simulation]]
- [Comparing data](Comparingdata.htm)
- [Distributed OrcaFlex](https://www.orcina.com/support/distributedorcaflex/)
- [[3Dviews.md|3D views]] (for printing)
- [Graphs](Graphs.htm) (for printing)
- [Spreadsheets](Spreadsheets.htm) (for printing)
- [Text windows](Textwindows.htm) (for printing)
