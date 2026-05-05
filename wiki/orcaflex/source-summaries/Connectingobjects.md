---
title: "Connecting objects"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Connectingobjects.htm"
toc_path: "User interface|3D views"
source_hash: "3f7a25f0ab4e28d6fd4e3371e3bb5428f054d1df.html"
topics: [user-interface, 3d-views, connections, object-connections, parent-child, mouse-operations]
entities_referenced: [Vessel, Line, Link]
concepts_referenced: [object-connections, parent-objects, child-objects, connection-drawing, fixed-points, anchors, seabed-snapping]
related_pages: ["3Dviews.md", "Modelbrowser.md"]
last_ingested: "2026-05-05"
---
# Connecting objects

## Summary
This page describes how to connect child objects (lines, links, etc.) to parent objects using the mouse in a 3D view. The connection is made by clicking the child connection, then CTRL+clicking the parent object. The page also explains how to free a child (CTRL+click on sea surface), connect to a fixed point (CTRL+click on global axes), and connect to an anchor (CTRL+click on seabed grid). Connection status is indicated on the status bar and drawn in the parent object's colour.

## Key Content

### Connecting child objects to parent objects
Child objects (e.g. lines, links, etc.) can be connected to parent objects using the mouse in a 3D view. First, click on the child connection that you want to use. Then hold down the CTRL key while clicking on the parent object -- the two will then be connected together. This operation is only permitted for parent/child object pairs, for example connecting a line to a vessel. The connection is indicated in the status bar and is drawn in the colour of the parent object to show the connection.

### Freeing a child (disconnecting)
To **free** a child -- i.e. to disconnect it -- select it and then CTRL+click on the sea surface.

### Connecting to a fixed point
To connect to a **fixed point**, select the connection and then CTRL+click on the global axes.

### Connecting to an anchor
To connect an object to an **anchor** (a fixed point with a coordinate relative to the seabed), select it and then CTRL+click on the seabed grid. If the object is close to the seabed then it snaps onto the seabed. This allows an object to be placed exactly on the seabed. If you require an anchor coordinate close to, but not on the seabed, connect the object to the seabed at a distance and then drag it nearer or edit its coordinate in the object data form.

## Cross-References
- [Object connections](Objectconnections.htm)
- [[3Dviews.md|3D views]]
- [How objects are drawn -- connection drawing](Howobjectsaredrawn.htm#ConnectionDrawing)
- [Data forms](Dataforms.htm)
