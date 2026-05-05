---
title: "Move selected objects wizard"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Moveselectedobjectswizard.htm"
toc_path: "User interface|Model browser"
source_hash: "9896baf224b5f3afe0e532efa31355856cf47e8e.html"
topics: [user interface, model browser, wizard, move objects, rotate objects, displacement, rotation]
entities_referenced: [Line, Buoy, Vessel, Shape, Link, Winch]
concepts_referenced: [move selected objects wizard, object selection, model browser selection, displacement, polar displacement, new position, horizontal rotation, general rotation, connection points, environment data]
related_pages: []
last_ingested: "2026-05-05"
---
# Move selected objects wizard

## Summary
This page documents the move selected objects wizard, which allows moving and rotating multiple objects together from within the model browser. It covers object selection methods, the points list (including per-connection-point inclusion/exclusion), and the five move specification methods: displacement, polar displacement, new position, horizontal rotation, and general rotation. Important notes clarify that environment data are not modified by rotations, and that line lay azimuth handling differs between horizontal and general rotations.

## Key Content

### Overview
This wizard allows you to move and rotate a number of objects all together. It is most useful for multiple objects, a group or a number of groups, or even the entire model.

To use the wizard, first open the model browser, select the objects to move, then click **move selected objects** on the browser's edit menu (also on the popup menu).

### Selecting Objects
Before using the wizard, select objects in the model browser. Methods include:

1. Select a single object.
2. Select multiple objects using CTRL+click (add) and SHIFT+click (extend selection).
3. Select an object type category in types view mode (e.g. the **Lines** category to move all lines).
4. Select a group in groups view mode (moves all objects in that group).
5. Select the entire model: in groups view, select the "Model" item listed first.

There is no limitation to the type of selections you can make. If you wish to move 2 groups, select both with CTRL+click and open the wizard.

**Note:** If your selection includes a category containing other objects (e.g. a group or an object type), all objects in that category will be moved.

### Points
The wizard shows a list of the points associated with each selected object. For objects like buoys, vessels and shapes, a single point is shown. For objects like lines, links and winches with multiple connection points, the list shows each connection point with its global coordinates.

For each point, you have the option of including or excluding it in the move operation. This is useful if, for example, you want to move only end A connection points and leave end B unchanged.

### Move Methods
There are five methods of specifying how the objects are moved:

1. **Displacement**: Specify a position change (displacement) applied to all included points.
2. **Polar displacement**: Specify a direction and distance for the position change.
3. **New position**: Define a reference point and its new position; the same displacement is applied to all other included points.
4. **Horizontal rotation**: Rotate the included points in the horizontal plane through a specified angle about a specified central point.
5. **General rotation**: Rotate the included points through a specified angle around a specified axis (defined by a point and a direction via azimuth/declination).

**Notes:**
- For both horizontal and general rotations, environment data (e.g. wave and current directions, seabed direction etc.) are not modified.
- For a horizontal rotation, line lay azimuth and end A azimuth for prescribed starting shape are modified by the angle of rotation. However, for a general rotation these data are not modified.

### Moving the Objects
Once you have decided which objects to include and how the move is specified, click the **move** button to execute.

## Cross-References
- Modelbrowser.htm -- model browser, selecting objects, move selected objects
- Modelbrowserviews.htm -- model browser views (types view, groups view)
- Linedata,Statics.htm -- line lay azimuth
- Linedata,Prescribedstartingshape.htm -- end A azimuth for prescribed starting shape
