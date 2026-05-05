---
title: "Wave scatter conversion: Introduction"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Wavescatterconversion,Introduction.htm"
toc_path: "Modelling, data and results|Environment|Wave scatter conversion"
source_hash: "a63d8b0491e00e025eec36502a783d1c350e06bb.html"
topics: [wave scatter conversion, introduction, sea state scatter, regular wave scatter, Longuet-Higgins, file operations, .sct files]
entities_referenced: ["Environment"]
concepts_referenced: ["wave scatter conversion", "sea state scatter table", "regular wave scatter table", "Longuet-Higgins formula", "spectral moments", "joint probability density", ".sct file format", "text data files", "batch scripts", "fatigue analysis"]
related_pages: ["Wavescatterconversion,Data.md", "Wavescatterconversion,Output.md", "Wavescatterconversion,Theory.md"]
last_ingested: "2026-05-05"
---
# Wave scatter conversion: Introduction

## Summary
This page introduces the wave scatter conversion tool in OrcaFlex, which converts a scatter table of sea states (significant wave height and period) into a scatter table of regular (individual) waves using the Longuet-Higgins (1983) formula. It describes the tool as a self-contained sub-program, accessible from the calculation menu, with its own file menu commands (New, Open, Save, Save As, etc.) for managing `.sct` files, and the ability to export text data files, batch scripts, and fatigue analysis files.

## Key Content

The wave scatter conversion tool converts a scatter table of sea states to a scatter table of regular (i.e. individual) waves. The conversion method uses the formula of Longuet-Higgins, 1983. This gives the joint probability density of individual waves in a random sea. This probability density is determined by the first 3 spectral moments $m_0$, $m_1$ and $m_2$ using the formula of Longuet-Higgins, 1983. Full details of the calculations involved are given in the theory section.

One of the most useful features of the tool is the ability to create text data files, batch scripts and fatigue analysis files corresponding to the calculated regular wave scatter table.

As an alternative you can enter the regular wave scatter table directly, allowing you to take advantage of the automatic export of text data files, batch scripts and fatigue analysis files.

The wave scatter conversion tool is run by selecting the **wave scatter conversion** command from the OrcaFlex calculation menu. It is essentially a self-contained sub-program within OrcaFlex, with its own menus, data and output. Any OrcaFlex process active in the main window is paused until the wave scatter form is closed. The wave scatter conversion tool has no effect on existing OrcaFlex data.

### File menu commands
The commands on the file menu allow you to save, and then reload, the data relating to the wave scatter conversion.

#### New
Clears previously entered data and resets it to default values.

#### Open
Open a wave scatter file (`.sct`).

#### Save
Save the data to the currently selected file name (shown in title bar of the window).

#### Save As
This is the same as save, but allows you to specify the file name to save to.

#### Open containing folder
Opens a file explorer window and selects the current file.

#### Copy to clipboard
Opens a sub-menu that allows you to copy the following text to the clipboard:

1. **File name**: the name of the current file, excluding any drive and directory components
2. **Full path**: the full path of the current file
3. **Directory**: the directory which contains the current file

#### Properties
Displays the system file properties dialog for the current file. This is mainly intended to make it easier to find the full path for files with long names.

#### Most recent files list
List of the most recently used files. Selecting an item on the list causes the file to be loaded.

#### Exit
Closes the wave scatter form.

## Cross-References
- [[Wavescatterconversion,Data.md|Wave scatter conversion: Data]] -- data input for the conversion tool
- [[Wavescatterconversion,Output.md|Wave scatter conversion: Output]] -- output and automation
- [[Wavescatterconversion,Theory.md|Wave scatter conversion: Theory]] -- Longuet-Higgins theory details

The following pages are referenced from this source but have not yet been ingested:
- Referencesandlinks.htm (Longuet-Higgins 1983)
- Textdatafiles.htm (text data files)
- Calculationmenu.htm (calculation menu)
