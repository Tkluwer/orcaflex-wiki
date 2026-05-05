---
title: "General data: Drawing"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Drawing.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "24eef838bf1b2e655b956420421cd07cc84b129e.html"
topics: [drawing, 3d-view, pen, compass, north-direction, default-view, view-parameters]
entities_referenced: []
concepts_referenced: [3d-views, view-parameters, north-direction, azimuth, compass, default-view, global-axes, view-axes, scale-bar]
related_pages: []
last_ingested: "2026-05-05"
---
# General data: Drawing

## Summary
This page covers drawing-related settings on the general data form. It controls the pen properties for drawing global axes, view axes, scale bar, and compass in 3D views, the north direction (which also controls display of a compass on plan views), and the default view parameters for newly opened 3D view windows.

## Key Content

### Pen
The pen properties (width, style and colour) used to draw the global axes, the view axes, the scale bar and the compass in 3D views.

### North direction
If this direction is defined (i.e. set to a value other than '~'), then a compass is drawn on the 3D view. The compass is only drawn for plan views.

The direction is an azimuth direction, so a value of 0 degrees represents the positive $X$ direction, 90 degrees the positive $Y$ direction, etc.

### Default view parameters
The default view parameters determine the default view for this model: when a new 3D view window is opened it will start with these view parameters.

### Default view parameter specification
Determines the way in which the default view parameters are defined.

The **specified** option makes the default view parameters available for you to set directly. A convenient way to obtain these values is to first set up the desired view in a 3D view window and then apply the **set as default view** menu item. This action will fill out the default view parameters with the settings for the current 3D view.

The **calculated based on the model extent** option sets the default view to a wire frame view, in elevation, and sized so that the entire model will be displayed. The size is chosen automatically by OrcaFlex; no further data are required.

## Cross-References
- 3D views
- View parameters
- Direction conventions (azimuth)
- Preferences (global axes, view axes, scale bar)
- View menu (set as default view)
