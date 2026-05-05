---
title: "View parameters"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Viewparameters.htm"
toc_path: "User interface|3D views"
source_hash: "c488f70ffe4a83a5ab9899b7bc71b04e3ca77ce4.html"
topics: [user-interface, 3d-views, view-parameters, view-centre, view-azimuth, view-elevation, view-size, wire-frame, shaded-graphics, graphics-mode, fill-mode, projection-mode, perspective, orthographic, disturbance-vessel, sea-surface, default-view]
entities_referenced: [Vessel, 6DBuoy, Shape]
concepts_referenced: [view-parameters, view-centre, view-azimuth, view-elevation, view-gamma, view-size, graphics-mode, wire-frame, shaded-graphics, fill-mode, projection-mode, perspective-projection, orthographic-projection, disturbance-vessel, sea-surface-disturbance, default-view]
related_pages: ["3Dviews.md", "Viewcontrol.md", "Navigatingin3Dviews.md", "Shadedgraphics.md", "Printing,copyingandexportingviews.md", "Environment,Drawing.md"]
last_ingested: "2026-05-05"
---
# View parameters

## Summary
This page documents all the configurable parameters that determine what is shown in an OrcaFlex 3D view window: relative-to host, view size, view centre coordinates, view angles (azimuth, elevation, gamma), window size, graphics mode (wire frame vs shaded), fill mode (solid vs mesh), projection mode (perspective vs parallel), disturbance vessel and position, and default view settings. Parameters can be set relative to global coordinates or relative to any vessel, 6D buoy, or shape object for tracking-camera effects. The page also explains how to set and reset the default view that new 3D windows inherit.

## Key Content

### Relative to
The view parameters can be given relative to **global** or relative to any vessel, 6D buoy or shape object in the model. Relative to global gives the view from a fixed camera position. Relative to an object gives the view from a camera that moves with that object. This moving camera can be useful when modelling systems such as towed cases, where you want a view that tracks along with the overall movement of the model.

### Size
The diameter of the view area. This is the length of the smaller of the 2 sides of the view window. This parameter must be greater than zero.

**Example:** If the window on screen is wider than it is high, and view size = 100 then an object 100 units high would just fill the height of the window.

### Centre
The coordinates, either global or object-relative, of the centre of the window.

### Azimuth, elevation and gamma
These determine the direction (from the view centre) from which the model is viewed and the rotation about this direction. The azimuth angle is measured from the $x$ direction towards the $y$ direction of the **relative-to** object. The elevation angle is then measured positive upwards from there. The view shown is that seen when looking from this direction, i.e. by a viewer who is in that direction from the view centre. The gamma angle rotates about this view direction.

**Example:** View elevation = +90 degrees means looking in plan view from above, and view elevation = 0 degrees, view azimuth = 270 degrees (or -90 degrees) means a standard elevation view, looking along the Y axis.

### Window size
You can adjust the size of a 3D view window either by dragging the window border, or by setting its window size on the view parameters form. The latter is sometimes useful when exporting a view or exporting a replay video, since it makes it easier to export multiple files and produce videos with identical dimensions.

### Graphics mode
Can be either of:

1. **Wire frame**: the model is represented using an isometric wire frame projection.
2. **Shaded**: the model is represented as a collection of solid objects with lighting, shading, perspective and hidden line removal.

### Fill mode
Available only for the shaded graphics mode. Can be either of the following:

1. **Solid**: the mesh triangles used to represent the model are opaque, giving the effect of solid objects. (You can specify some translucency for seabed drawing and plane shapes.)
2. **Mesh**: the mesh triangles are transparent, with only their edges visible.

The default setting is **solid**. The **mesh** option may sometimes be useful for complex models, since it gives you the ability to look inside and through objects that otherwise are solid.

### Projection mode
Available only for shaded graphics mode. Can be either of the following:

1. **Perspective**: the model is represented with perspective projection, giving a sense of depth.
2. **Parallel**: the model is represented with orthographic projection, maintaining the relative proportions of objects.

The default setting is **perspective**. The **parallel** option helps to preserve the viewpoint when switching between wire frame and shaded modes, as the wire frame mode is effectively parallel.

### Disturbance vessel
Specifies that the sea surface will be drawn as if disturbed by the presence of this vessel. If **(none)** is selected, or there are no vessels in the model, the sea surface will be drawn without disturbance.

### Disturbance position
The position on the sea surface at which the disturbance due to a vessel will be computed. This is only required if the sea state RAOs are being interpolated on *direction and period only*. The reason that the position is needed is that interpolation on direction and period only requires an initial position from which to construct its direction and period interpolation grid, the same grid then being used to compute the disturbance at all other points on the sea surface.

### Default view
Each model has its own default view parameters that are saved with the model data. Whenever a new 3D view is created, it starts with this default view. You can set an existing 3D view to the default view by using the **reset to default view** command (on the view menu or popup menu).

To set the default view parameters, first set up a 3D view to the default view that you want and then use the **set as default view** command (on the view menu or popup menu). You may find the calculated based on the model extent drawing option useful here, to set a default view sized such that the entire model is displayed.

## Cross-References
- [[3Dviews.md|3D views]] -- overview of 3D view windows
- [[Viewcontrol.md|View control]] -- toolbar buttons and keyboard shortcuts for adjusting parameters
- [[Navigatingin3Dviews.md|Navigating in 3D views]]
- [[Shadedgraphics.md|Shaded graphics]]
- [[Printing,copyingandexportingviews.md|Printing, copying and exporting views]]
- [View menu](Viewmenu.htm) -- edit view parameters menu item, set as default view, reset to default view
- [Vessels](Vessels.htm)
- [6D buoys](6Dbuoys.htm)
- [Shapes](Shapes.htm)
- [General data -- Drawing](Generaldata,Drawing.htm) -- default view parameters, calculated based on model extent
- [Environment -- Drawing](Environment,Drawing.htm) -- seabed translucency, plane shape translucency
- [Replays](Replays.htm) -- export replay video
- [Sea state disturbance RAOs](Vesseltypes,SeastatedisturbanceRAOs.htm) -- sea state interpolation
