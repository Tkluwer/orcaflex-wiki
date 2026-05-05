---
title: "Program windows"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Programwindows.htm"
toc_path: "User interface|Introduction"
source_hash: "aa4871e17cedeafd037bb52d3aa1f86b872736a5.html"
topics: [user-interface, windows, 3d-views, graphs, spreadsheets, text-windows, data-forms, dialogs]
entities_referenced: []
concepts_referenced: [window-management, model-states, child-windows, temporary-windows]
related_pages: ["Menus.md", "Toolbar.md", "3Dviews.md", "Modelstates.md", "Statusbar.md", "Windowmenu.md"]
last_ingested: "2026-05-05"
---
# Program windows

## Summary
This page describes the OrcaFlex main window and its constituent parts: menus, toolbar, status bar, and child windows (3D views, graphs, spreadsheets, and text windows). It explains that temporary windows (data forms and dialogs) are modal -- you must dismiss them before interacting with other parts of the program. The window caption shows the program version and current model file name. Available actions depend on the current model state. Child windows can be tiled side-by-side within the main window.

## Key Content

### Main window
OrcaFlex is based upon a main window that contains the menus, a toolbar, a status bar and usually at least one 3D view. The window caption shows the program version and the file name for the current model.

![The OrcaFlex main window](../image/175/OrcaFlexMainWindow.png)

**Figure:** The OrcaFlex main window

### Child windows
Within this main window, any number of child windows can be placed which may be:

| Window Type | Purpose |
|-------------|---------|
| 3D view windows | showing 3D pictorial views of the model |
| Graph windows | showing results in graphical form |
| Spreadsheet windows | showing results in numerical form |
| Text windows | reporting status |

### Temporary windows
Additional temporary windows are popped up, such as data forms for each object in the model (allowing data to be viewed and modified) and dialog windows (used to specify details for program actions such as loading and saving files). While one of these temporary windows is present you can only work inside that window -- you must dismiss the temporary window before you can use other windows, the menus or toolbar.

### Model state dependency
The actions that you can perform at any time depend on the current model state.

### Arranging Windows
3D view, graph, spreadsheet and text windows may be tiled so that they sit side-by-side, but they must remain within the bounds of the main window. The windows are automatically rearranged every time a new window is created.

## Cross-References
- [[Menus.md|Menus]]
- [[Toolbar.md|Toolbar]]
- [[3Dviews.md|3D views]]
- [[Modelstates.md|Model states]]
- [[Statusbar.md|Status bar]]
- [Graph windows](Graphs.htm)
- [Spreadsheet windows](Spreadsheets.htm)
- [Text windows](Textwindows.htm)
- [Data forms](Dataforms.htm)
- [[Windowmenu.md|Window menu]] -- tiling and adding windows
