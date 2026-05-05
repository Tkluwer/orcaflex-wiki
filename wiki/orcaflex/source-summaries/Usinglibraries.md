---
title: "Using libraries"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Usinglibraries.htm"
toc_path: "User interface|Libraries"
source_hash: "846d1bc7d444bf4703042e33403291a65185b05f.html"
topics: [libraries, model browser, object import, copy objects, QA]
entities_referenced: [Line Type]
concepts_referenced: [library usage, model browser panes, object import, duplicate name handling, drag-and-drop import]
related_pages: ["Libraries.md", "Buildingalibrary.md"]
last_ingested: "2026-05-05"
---
# Using libraries

## Summary
This page provides a step-by-step visual walkthrough of using OrcaFlex libraries to import objects from one model into another via the model browser. It covers opening a library, selecting objects (with Windows standard multi-select), importing them using the button, drag-and-drop, or menu commands, and notes on viewing (but not editing) library object data, handling of name collisions, and resizing the model browser panes.

## Key Content

### Workflow
Libraries allow you to easily import objects from one OrcaFlex model to another. To do this:

1. Run OrcaFlex and open the model browser (button, Model | Model browser menu item, or F6).
2. Open a library file by clicking the open button on the model browser (or using the popup menu with a docked model browser) and selecting your data file. The model browser shows two panes: left pane (current model), right pane (library).
3. Select the required objects and click the import button, or drag objects from the right pane to the left pane, or use the Library | Import menu item.
4. You can select multiple objects and import them all at once using standard Windows key presses: CTRL+click to add to a selection, SHIFT+click to extend a selection.
5. Once you have imported the required objects, close the library by selecting Library | Close on the model browser.

### Key Points
- Because library files are simply ordinary OrcaFlex data files, you can temporarily treat any OrcaFlex data file as a library. This allows you to import objects from one data file to another.
- You can re-size the model browser by dragging its border. You can also control the relative sizes of its two panes by dragging the right border of the left pane.
- You can view, but not edit, the data for a library object by double-clicking it in the model browser or by selecting it and using the popup menu.
- When an object is imported from a library, the current model may already have an object of that name. In this case OrcaFlex automatically gives the object a new name based on the old name.

## Cross-References
- [[Libraries.md|Libraries]] -- concept overview
- [[Buildingalibrary.md|Building a library]] -- how to build library files
- Modelbrowser.htm -- model browser
- Modelmenu.htm -- Model | Model browser
