---
title: "Model browser"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modelbrowser.htm"
toc_path: "User interface|Model browser"
source_hash: "81f7e22e8b75424bbe7051c433cace02290aee39.html"
topics: [user-interface, model-browser, object-management, 3d-views, drag-and-drop]
entities_referenced: [Vessel, Line, 6DBuoy, 3DBuoy, Winch, Link, Shape, Constraint, Turbine]
concepts_referenced: [object-selection, browser-groups, browser-views, object-locking, object-visibility, model-reordering, mooring-stiffness]
related_pages: ["3Dviews.md", "Modelmenu.md", "Toolbar.md", "Menus.md"]
last_ingested: "2026-05-05"
---
# Model browser

## Summary
The model browser is the primary tool for viewing and managing all objects in an OrcaFlex model. It displays objects arranged by type (or by user-defined groups), provides context menus for adding, editing, renaming, deleting, cutting/copying/pasting, locking/unlocking, showing/hiding, and reordering objects. It supports multi-select operations, drag-and-drop reordering and importing from libraries, and can be displayed as a floating or docked window. The browser is opened via toolbar button, menu item (Model | Model browser), or F6 shortcut.

## Key Content

### Accessing the model browser
To display the model browser, use the model browser button or the Model | Model browser menu item or use the keyboard shortcuts (F6 to open the model browser).

![Model browser](../image/175/ModelBrowser.png)

**Figure:** Model browser

### Symbols used in the object list
The model browser consists of a list of all the objects in the model, arranged into categories according to object type. Several symbols are used:

| Symbol | Meaning |
|--------|---------|
| Folder icon | **Categories** can be opened, to show their contents, or closed, to simplify viewing a complex model. |
| Item icon | **Objects**. Use double click to view or edit the object's data. |
| Key icon | **Locked**. These objects cannot be dragged by the mouse in the 3D view. |

### Selecting objects
You can navigate the list and select the object required by clicking with the mouse, or with the arrow keys. If the list is longer than the window then you can either enlarge the window or use the scroll bar.

**Note:** You can act (e.g. delete, copy, hide, show, locate) on multiple objects at once by selecting all the objects you want to apply the action. To select more than one object, use the standard Windows key presses CTRL+click to add to a selection and SHIFT+click to extend a selection. Or, if all the objects are in a browser group, simply select the group.

### Model browser facilities
The model browser menus, and its popup menu, provide the following model management facilities.

#### Library
The Library menu facilities allow you to open a second data file. You can then import objects from that second file into the current model. You can also import using drag and drop with the mouse.

#### Add
Add a new object to the model.

#### View by groups
When checked the browser shows the groups view, otherwise the types view is shown.

#### Edit
Open the selected object's data form. This action can also be invoked by double-clicking an item, or by selecting it and pressing ENTER.

#### Move selected objects
Opens the move selected objects wizard.

#### Sort selected objects by name
Reorders the selected objects into either ascending or descending order, by name.

#### Rename
Rename the selected object.

#### Locate
Finds and highlights the selected object in any open 3D view windows. This is useful in complex models where many objects are on the 3D view. The highlighting method is determined by the locate object method preference.

#### Compare
Compares data for the two selected objects. The objects can be simple OrcaFlex objects (e.g. vessels, lines etc.) or browser groups. The compare data configuration is used to perform the comparison.

#### Lock/unlock
Lock or unlock the selected object.

#### Show/hide
Control whether or not the selected object is drawn on 3D views.

#### Report mooring stiffness
Calculates and reports the mooring stiffness for the selected vessels.

#### Properties
Shows the object properties form for the selected object. If multiple objects are selected then compound object properties are reported.

#### Show all objects/hide all objects
Control whether or not _all_ objects are, collectively, drawn on 3D views.

#### Expand all/collapse all
Expands or collapses all top level containers in the current browser view.

#### Cut/copy
Cut or copy the selected object to the clipboard.

#### Paste
Paste an object from the clipboard into the model.

#### Delete
Delete the selected object from the model.

#### Floating, dock left, dock right
Determines whether the model browser is a separate, floating, top-level window or is docked inside the main OrcaFlex window.

#### Reordering
You can use drag and drop with the mouse to reorder objects in the model. This is useful if you are working on the static position of one particular line -- you can drag it up to the top of the list of lines, so that it will be tackled first when OrcaFlex does the static analysis.

#### Switch to main window
The browser's Window menu (only visible for a **floating** browser) enables you to switch focus to the main form without closing the browser window. A corresponding command on the main form's Window menu switches focus back. The keyboard shortcut for this, SHIFT+F6, is available regardless of whether the browser is floating or docked.

## Cross-References
- [[Modelmenu.md|Model menu]] -- Model browser menu item
- [[3Dviews.md|3D views]]
- [Model browser views](Modelbrowserviews.htm)
- [Libraries](Libraries.htm)
- [Using libraries](Usinglibraries.htm)
- [Move selected objects wizard](Moveselectedobjectswizard.htm)
- [Preferences -- locate object method](Preferences.htm#PreferencesLocateObjectMethod)
- [Comparing data](Comparingdata.htm)
- [Lock/unlock objects](Toolsmenu.htm#MenuToolsLockUnlockObjects)
- [How objects are drawn](Howobjectsaredrawn.htm)
- [Vessel mooring stiffness calculation](Vesselmooringstiffnesscalculation.htm)
- [Data forms -- object properties](Dataforms.htm#DataFormProperties)
- [Compound object properties report](Compoundobjectpropertiesreport.htm)
- [Mouse and keyboard actions](Mouseandkeyboardactions.htm)
