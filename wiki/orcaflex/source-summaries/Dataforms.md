---
title: "Data forms"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Dataforms.htm"
toc_path: "User interface|Data forms"
source_hash: "556cf72f0ad18d23da28c5fc73107f6191a2f7bd.html"
topics: [user-interface, data-forms, data-editing, object-properties, popup-menu, calculator]
entities_referenced: [3DBuoy, 6DBuoy, Vessel, Constraint, Turbine, Line, LineType, ClumpType, DragChainType, CodeCheck]
concepts_referenced: [modal-data-forms, modeless-data-forms, data-form-navigation, object-properties-report, connections-report, variable-data, data-names, variation-models, restart-analyses]
related_pages: ["Dataformediting.md", "Modelbrowser.md", "3Dviews.md", "Modelstates.md", "Variabledata.md", "Variationmodels.md", "Spreadsheets.md"]
last_ingested: "2026-05-05"
---
# Data forms

## Summary
Each object in the model has data items that define its properties, which are examined and edited on the object's data form. Data forms can be accessed via the model browser, by double-clicking an object in a 3D view, or by right-clicking an object in a 3D view and using the popup menu. If a simulation has proceeded beyond the statics complete state, most data items cannot be changed since they affect the calculation, but you can change things like the object's colour. Data forms provide control buttons, a popup menu with various facilities, object properties reports, and a built-in calculator.

## Key Content

### Accessing data forms
Each object in the model has data items that define its properties. The data are examined and edited on the object's data form, which can be accessed by various methods:

1. Use the [[Modelbrowser.md|model browser]].
2. Double-click the object in a [[3Dviews.md|3D view]].
3. Right-click the object in a 3D view and use the popup menu.

If a simulation has proceeded [[Modelstates.md|beyond the statics complete state]], then most data items cannot be changed since they affect the calculation, but you can change things like the object's colour.

### Control buttons

#### OK / Close
Closes the form.

Note that this button is captioned **OK** when data forms are modal, and **Close** when data forms are modeless (see Preferences page).

#### Cancel
Cancels the data changes made and then closes the form. When data forms are modeless, this button is not available.

#### Next
Displays the next form in sequence. Holding the `SHIFT` key down while clicking the **next** button displays the previous data form in sequence. You can also use the [[Mouseandkeyboardactions.md|keyboard shortcuts]] `F6` and `SHIFT+F6` for next and previous, respectively.

### Popup menu
The popup menu on a data form provides various facilities:

1. The data form can be printed, copied to the clipboard or exported to a file.
2. Access to the next and previous data form and to the [[Variabledata.md|variable data]] form.
3. When data forms are modeless you can close all other data forms. This can be useful to reduce clutter when many data forms are showing at once.
4. The data names for the selected data items (see Batchscript,Obtainingdatanames.htm).
5. The option to set data items to their default values.
6. The option (for [[Variationmodels.md|variation models]] and restart analyses only) to always mark selected data items as changed.
7. The option (for [[Variationmodels.md|variation models]] and restart analyses only) to restore selected data items to their original value in the parent model.
8. The connections report, a [[Spreadsheets.md|spreadsheet]] listing information about other objects connected to this object. Note that the same information, but for all objects in the model, can be displayed using the Model | Show connections report menu item.

### Object properties reports
On data forms of some objects, a report may be produced of the properties of that object. It can be opened from the popup menu or alternatively by pressing `ALT+ENTER`. The report displays properties such as weight, buoyancy, submerged weight etc.

These reports are available for general data, 3D buoys, 6D buoys, vessels, constraints, turbines, lines, line types, clump types, drag chain types and code checks.

| Note: | Compound object properties can also be reported for multiple objects, or for groups of objects. These compound object properties reports are invoked from the [[Modelbrowser.md|model browser]]. |

### Calculator
A simple calculator is available from any OrcaFlex data form. It can be opened from the popup menu or by pressing `CTRL+F12`. Numbers can be transferred to and from it with standard Windows copy (`CTRL+C`) and paste (`CTRL+V`). The calculator can also be closed by pressing `CTRL+F12` -- if you do this then the value in the calculator is transferred to the active edit cell.

## Cross-References
- [[Dataformediting.md|Data form editing]]
- [[Modelbrowser.md|Model browser]]
- [[3Dviews.md|3D views]]
- [[Modelstates.md|Model states]]
- [[Variabledata.md|Variable data]]
- [[Variationmodels.md|Variation models]]
- [[Spreadsheets.md|Spreadsheets]]
- [[Mouseandkeyboardactions.md|Mouse and keyboard actions]]
- [Compound object properties report](Compoundobjectpropertiesreport.htm)
- [Data names for batch script](Batchscript,Obtainingdatanames.htm)
- [Restart analyses](Restartanalyses.htm)
- [Model | Show connections report](Modelmenu.htm#MenuModelShowConnectionsReport) -- via Model menu
- [Preferences -- modal/modeless data forms](Preferences.htm#ModalDataForms)
