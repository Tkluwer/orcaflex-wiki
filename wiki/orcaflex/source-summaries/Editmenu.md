---
title: "Edit menu"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Editmenu.htm"
toc_path: "User interface|Menus"
source_hash: "4402a6aad1a58cb84d5248511196426713857294.html"
topics: [user-interface, menus, edit, undo, redo, cut, copy, paste, delete, clipboard, select-all]
entities_referenced: []
concepts_referenced: [undo-redo, clipboard-operations, object-selection, editing-model-data, spreadsheet-editing]
related_pages: ["Menus.md", "Filemenu.md", "Modelmenu.md", "Calculationmenu.md", "Viewmenu.md", "Replaymenu.md", "Graphmenu.md", "Resultsmenu.md", "Toolsmenu.md", "Workspacemenu.md", "Windowmenu.md", "Helpmenu.md", "3Dviews.md", "Toolbar.md"]
last_ingested: "2026-05-05"
---
# Edit menu

## Summary
The Edit menu provides standard editing commands for OrcaFlex, including undo/redo, clipboard operations (cut, copy, paste), delete, and select all. These commands operate either on selected objects within 3D views or on spreadsheet cells, depending on which window is currently active. The copy command can copy entire objects to the clipboard as text for external use, and the paste command enables duplication of objects within the model.

## Key Content

### Undo / redo
Undo or redo actions that modify the model data.

### Cut
Copy the current selection to the clipboard and then delete it.

### Copy
If there is a currently selected object, then that object is copied to the clipboard. You can then use Edit | Paste to create duplicate copies of the object. The data for the object is copied to the clipboard in text form, from where it can be pasted into a word processor document.

**Note:** After pasting into a word processor, you will probably need to put the text into a fixed space font since most of the data are in tables.

If there is no currently selected object then the currently selected 3D view, text window, graph or spreadsheet is copied to the clipboard.

### Paste
Insert object from clipboard. This can be used to duplicate an object several times within the model. After selecting paste, the object is inserted at the next mouse click position in a 3D view.

If the current window is a spreadsheet then the contents of the clipboard are pasted into the spreadsheet.

### Delete
If the active window is a [[3Dviews.md|3D view]] then the currently selected object is deleted. Before the object is deleted, any connected objects are disconnected, and any graphs associated with the object are closed.

If the active window is a spreadsheet then the selected cells are cleared.

### Select all
Select all the cells in a spreadsheet.

## Cross-References
- [Selecting objects](Selectingobjects.htm)
- Edit | Paste (internal anchor link to #paste above)
- [[3Dviews.md|3D views]] -- for object deletion context
- [Spreadsheets](Spreadsheets.htm) -- spreadsheet context for select all, paste, delete
- [Graphs](Graphs.htm) -- graph windows referenced in copy
- [Text windows](Textwindows.htm) -- text windows referenced in copy
