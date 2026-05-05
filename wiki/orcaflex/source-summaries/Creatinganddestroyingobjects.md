---
title: "Creating and destroying objects"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Creatinganddestroyingobjects.htm"
toc_path: "User interface|3D views"
source_hash: "8a395890ad66d2e4aae4d79095f65ac59ef73f1a.html"
topics: [object-creation, object-destruction, copy-paste, 3d-views, toolbar, model-states, user-interface]
entities_referenced: []
concepts_referenced: [object-creation, object-destruction, copy-paste-objects, model-states-dependency, undo, toolbar-new-object]
related_pages: ["Modelstates.md", "Modelbrowser.md", "3Dviews.md"]
last_ingested: "2026-05-05"
---
# Creating and destroying objects

## Summary
This page describes how to create and destroy objects in an OrcaFlex model using the mouse. Objects can be created via the toolbar new-object buttons, the Model | New object menu, or by copying (CTRL+C) and pasting (CTRL+V) existing objects. Objects are placed at the position of the next mouse click in a 3D view. Objects can be destroyed by selecting them and pressing DELETE, with undo available for mistaken deletions. These operations are only available when the model is in reset or statics complete state.

## Key Content

### State requirement
When the model is in reset or statics complete state, then you can create and destroy objects using the mouse.

### Creating a new object
To create a new object, click on the appropriate new object button on the toolbar or select the Model | New object menu item. The mouse cursor changes to show this. A new object of that type is created at the position of the next click on a 3D view.

### Creating by copying
You can also create a new object by copying an existing one. To do this select the object and press **CTRL+C** to take a copy of it. You can now press **CTRL+V** (more than once if you want more than one copy) -- again the mouse cursor changes and the copy object is pasted at the position of the next mouse click in a 3D view. This method of creating a new object is particularly useful if you want an almost identical object -- you can create a copy of it and then just change the data that you want to differ.

### Destroying an object
To destroy an object, simply select it and then press the **DELETE** key. Note that, if you do this by mistake, you can undo the action.

## Cross-References
- [[Modelstates.md|Model states]] -- governs when objects can be created/destroyed
- [Model menu -- new object](Modelmenu.htm#MenuModelNewObject) -- menu item for creating new objects
- [Toolbar](Toolbar.htm) -- toolbar buttons including new object buttons
- [3D views](3Dviews.htm) -- where new objects are placed on mouse click
- [Edit menu -- undo/redo](Editmenu.htm#MenuEditUndoRedo) -- to undo mistaken deletions
- [[Modelbrowser.md|Model browser]] -- alternative way to manage objects
