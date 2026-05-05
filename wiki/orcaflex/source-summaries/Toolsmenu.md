---
title: "Tools menu"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Toolsmenu.htm"
toc_path: "User interface|Menus"
source_hash: "80de33c2ca3c4a8f02c2fd5c87371ee942eac5b8.html"
topics: [user-interface, menus, tools, lock-objects, unlock-objects, thread-count, parallel-processing, speed-index, text-data-files, preferences]
entities_referenced: []
concepts_referenced: [object-locking, parallel-processing, execution-threads, speed-index, text-data-file-conversion, program-preferences]
related_pages: ["Menus.md", "Filemenu.md", "Editmenu.md", "Modelmenu.md", "Calculationmenu.md", "Viewmenu.md", "Replaymenu.md", "Graphmenu.md", "Resultsmenu.md", "Workspacemenu.md", "Windowmenu.md", "Helpmenu.md", "3Dviews.md", "Modelbrowser.md", "Datafiles.md"]
last_ingested: "2026-05-05"
---
# Tools menu

## Summary
The Tools menu contains utility and configuration commands for OrcaFlex. It provides object locking/unlocking (to prevent accidental dragging or connecting), thread count control for parallel processing, a speed index calculator for benchmarking machine performance, a batch text data file converter for cross-version compatibility, and access to the program preferences dialog for customizing OrcaFlex behavior.

## Key Content

### Lock / unlock selected object
Locking an object prevents it from being accidentally dragged or connected with the mouse on [[3Dviews.md|3D views]], for example if you nudge the mouse slightly while trying to double-click. Lock / unlock selected object determines whether or not the currently selected object is locked. Locked objects may still have their positions edited on their data forms. The status of each object's lock is shown in the [[Modelbrowser.md|model browser]].

### Lock / unlock all objects
Lock or unlock all objects in the model.

### Set thread count
Allows you to change the number of *execution threads* used by OrcaFlex for parallel processing.

### Calculate speed index
The speed index is an approximate measure of how quickly a machine can perform OrcaFlex simulations. Larger values correspond to faster machines. The speed index is also reported by Distributed OrcaFlex.

The index is calculated by performing a series of floating point calculations that are representative of the calculations performed by OrcaFlex itself. The value reported is meant only to give an estimate of the relative performance of similar machines: it is always preferable, if possible, to compare actual OrcaFlex simulation run times for models representative of your typical use.

### Convert text data files
This tool allows you to convert multiple text data files to be compatible with the current OrcaFlex version.

### Preferences
Allows you to control various program settings so that you can customise OrcaFlex to the way you prefer to work.

## Cross-References
- [[Draggingobjects.md|Dragging objects]]
- [[Connectingobjects.md|Connecting objects]]
- [[3Dviews.md|3D views]]
- [[Dataforms.md|Data forms]]
- [[Modelbrowser.md|Model browser]] -- shows lock status
- [[Parallelprocessing.md|Parallel processing]]
- [[DistributedOrcaFlex.md|Distributed OrcaFlex]]
- [[Datafiles.md|Data files -- convert text data files]] ([[Datafiles.md#ConvertTextDataFiles]])
- [[Preferences.md|Preferences]]
