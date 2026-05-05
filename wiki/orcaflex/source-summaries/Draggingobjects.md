---
title: "Dragging objects"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Draggingobjects.htm"
toc_path: "User interface|3D views"
source_hash: "60a4d3e3cc82b31d9bdff0cb2128a20823385dba.html"
topics: [user-interface, 3d-views, object-dragging, drag-and-drop, object-locking, object-relocation]
entities_referenced: []
concepts_referenced: [object-dragging, drag-minimum-distance, object-locking, child-objects, global-coordinates, model-states, local-coordinates]
related_pages: ["3Dviews.md", "Selectingobjects.md", "Modelbrowser.md", "Modelstates.md"]
last_ingested: "2026-05-05"
---
# Dragging objects

## Summary
Unlocked objects in a 3D view can be dragged to relocate them by pressing and holding the mouse button while moving the mouse. The current coordinates are shown in the status bar during the drag. Objects must be moved a minimum distance (configured in preferences) before the drag starts, preventing accidental movement. Locked objects are protected from dragging but can still be repositioned via their data form. Dragging is only allowed in reset or statics complete states and when the object is not locked. Child objects move relative to their parent's local origin; other objects move in the global coordinate frame.

## Key Content

### How dragging works
An unlocked object may be dragged to relocate it by pressing the mouse button down and holding it down while moving the mouse. When the mouse button is released, then the object will be positioned at the new location. The current coordinates of the object are shown in the status bar during the drag operation.

| Note: | Objects must be dragged a certain minimum distance (as specified on the preferences form) before the drag operation is started. This prevents accidental movement of objects when double-clicking etc. |

### Locking and coordinate frames
Objects may be locked to prevent unintended drag operations moving them. Their coordinates may still be edited on their data form.

| Note: | Child objects that are connected are moved relative to their parent's local origin. Other objects are moved in the global coordinate frame. |

### Restrictions
Dragging is only allowed in reset or statics complete states, and when the object is not locked.

## Cross-References
- [[3Dviews.md|3D views]]
- [[Selectingobjects.md|Selecting objects]]
- [[Modelbrowser.md|Model browser]]
- [[Modelstates.md|Model states]]
- [[Mouseandkeyboardactions.md|Mouse and keyboard actions]]
- [Tools menu -- lock/unlock objects](Toolsmenu.htm#MenuToolsLockUnlockObjects)
- [Status bar](Statusbar.htm)
- [Preferences](Preferences.htm)
- [[Dataforms.md|Data forms]]
