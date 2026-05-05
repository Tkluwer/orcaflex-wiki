---
title: "Workspace menu"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Workspacemenu.htm"
toc_path: "User interface|Menus"
source_hash: "332af330192b7a4bc983890d8f69fe89fd3f15b3.html"
topics: [user-interface, menus, workspaces, window-layout, save-workspace, open-workspace, default-workspace, graph-axes]
entities_referenced: []
concepts_referenced: [workspaces, window-layouts, default-workspaces, graph-axes-ranges]
related_pages: ["Menus.md", "Filemenu.md", "Editmenu.md", "Modelmenu.md", "Calculationmenu.md", "Viewmenu.md", "Replaymenu.md", "Graphmenu.md", "Resultsmenu.md", "Toolsmenu.md", "Windowmenu.md", "Helpmenu.md", "Programwindows.md"]
last_ingested: "2026-05-05"
---
# Workspace menu

## Summary
The Workspace menu manages saved window layouts (workspaces) in OrcaFlex. Workspaces store the arrangement of 3D views, graphs, and spreadsheet windows. The menu provides commands for opening and saving workspace files, an option to preserve graph axes ranges, and commands to set, use, and remove default workspaces that are automatically applied when opening simulation files (file-level defaults) or when opening any file in a folder (folder-level defaults). A most-recently-used list provides quick access to recently saved workspaces.

## Key Content

### Open workspace
Open a previously saved workspace file and restore the window layout described in that workspace file.

### Save workspace
Save the current window layout to a workspace file.

### Preserve axes ranges
If this option is checked then graph axes ranges will be written to the workspace file. When the workspace is subsequently opened, those axes ranges will be restored.

If this option is *not* checked then graph axes ranges are not written to the workspace file and, when the workspace is subsequently opened, axes ranges are instead chosen based on the extent of the curves shown in the graph.

### Make default for this file, Make default for this folder
Make the current window layout the default workspace for the current simulation file or for the current folder, respectively. The default workspace for a simulation file will be restored whenever you open that file. The default workspace for a folder will be restored whenever you open any simulation file in that folder.

If a default workspace exists for both a file and the folder containing the file, then the default for the file is used.

### Use file default, Use folder default
Apply the default workspace to the current model, useful if you have changed the window layout and wish to restore the default workspace layout without reloading the model.

### Remove file default, Remove folder default
Delete the default workspace.

### Most recent files
A list of the most recently saved workspaces in the directory which contains the current model. Selecting an item on the list causes the workspace to be loaded.

## Cross-References
- [Workspaces](Workspaces.htm) -- workspace files and default workspaces
