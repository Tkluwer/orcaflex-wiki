---
title: "Model browser views"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modelbrowserviews.htm"
toc_path: "User interface|Model browser"
source_hash: "b6db5f70dacb0762aa8070a3a1bddfb63b975a1d.html"
topics: [user-interface, model-browser, browser-groups, browser-views, types-view, groups-view, object-hierarchy]
entities_referenced: []
concepts_referenced: [browser-groups, types-view, groups-view, object-hierarchy, drag-and-drop-grouping, model-organization, data-form-cycle-order]
related_pages: ["Modelbrowser.md", "Dataforms.md", "Mouseandkeyboardactions.md"]
last_ingested: "2026-05-05"
---
# Model browser views

## Summary
The model browser supports two viewing modes: types view (the traditional view where objects are arranged in categories by type) and groups view (a customisable hierarchical arrangement where users can create browser groups containing objects of any type). Switching between views is done via the "view by groups" popup menu item or with `CTRL+ALT+G`. The groups view supports drag-and-drop to add objects to groups, bulk actions on all objects in a group, and determines the order when cycling through data forms with the next/previous buttons.

## Key Content

### Two viewing modes
There are two ways of viewing objects in the [[Modelbrowser.md|model browser]]: by **types** or by **groups**. You can switch between views with the **view by groups** item on the popup menu.

### Types view
This is the traditional model browser view. The browser has a number of categories containing objects of the same type. For example all the lines are contained in a category named "Lines". Objects can be reordered within a category but they cannot be moved to a different category.

### Groups view
This view allows you to customise how the objects are arranged in the model browser. You can add any number of browser groups to the browser. These groups are simply categories in the browser tree, which can contain any number of objects (of any type) or other groups. In this way a hierarchical structure for the model can be created.

To add a group, select the **Edit | Add group** menu item or use the popup menu. Groups can be renamed in the same way as other objects. Objects of any type can be added to a group by dragging the objects onto the group. Any number of objects can be added to a group in one operation by selecting them all and then dragging them. This multiple selection is performed using the standard Windows key presses `CTRL`+click to add to a selection and `SHIFT`+click to extend a selection. Groups can be dragged into other groups and so a hierarchical structure for the model can be created.

As well as allowing you the freedom to structure your model however you like, the groups view allows you to perform the same action (e.g. delete, copy, hide, show, locate) on all objects in a group. The grouping structure is also used when cycling through data forms -- clicking the [[Dataforms.md|next]] button takes you to the next object in the groups view.

## Cross-References
- [[Modelbrowser.md|Model browser]]
- [[Dataforms.md|Data forms]] -- next button cycles according to groups view order
- [[Mouseandkeyboardactions.md|Mouse and keyboard actions]] -- `CTRL+ALT+G` shortcut
- [Edit menu](Editmenu.htm) -- Add group
