---
title: "How objects are drawn"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Howobjectsaredrawn.htm"
toc_path: "User interface|3D views"
source_hash: "a6ea997165ced6844f73b8c0bb5d74e2ba73d8cb.html"
topics: [user-interface, 3d-views, drawing, wire-frame, shaded-graphics, object-representation, connections, name-labels, pen-colour, line-style, hiding-objects]
entities_referenced: [Vessel, Line, 3DBuoy, 6DBuoy, Winch, Link, Shape, Constraint, Turbine, Clump, DragChain, FlexJoint, MorisonElement, Support, Wing, CoverType]
concepts_referenced: [wire-frame-drawing, shaded-drawing, connection-symbols, name-labels, pen-colour, line-style, object-visibility, hidden-objects, connection-colouring, covered-sections, global-axes, local-axes, node-axes, view-preferences, view-filters]
related_pages: ["3Dviews.md", "Shadedgraphics.md", "Viewfilters.md", "Modelbrowser.md", "Connectingobjects.md", "Preferences.md", "Coordinatesystems.md"]
last_ingested: "2026-05-05"
---
# How objects are drawn

## Summary
This page details how every OrcaFlex object type is visually represented in both wire frame and shaded 3D views. Wire frame objects are drawn as lines, grids, or wire frames with configurable pen colour, width, and style; shaded objects are drawn as solid 3D geometry (cylinders, ellipsoids, filled shapes, or imported 3D models). Connections are drawn as small coloured shapes (triangles for end A/first connection, circles for end B/last, squares for mid-line/intermediate) with colour indicating the parent object, fixed endpoint, or anchored status. The page also covers name label colour options, connection symbol semantics, and the three-tier system for controlling what is drawn: per-object hiding, global view preferences, and per-view view filters.

## Key Content

### Wire frame drawing
Objects are drawn as a series of connected lines -- a wire frame -- with the pen colour, line width and style (solid, dashed etc.) defined by the object's drawing data. You can change the pen colours etc. for an object at any time by editing the drawing data for that object. To change the pen colour, click the colour button on the data form and select the new colour.

**Note:** In Windows, a line width of zero does **not** mean "do not draw" -- it means draw with the minimum line width. To suppress drawing either set the line style to be clear or else hide the object.

In a wire frame view, the various specific objects are drawn as follows:

1. The various coordinate systems can be drawn as small triplets of lines showing their origin and the orientation of their axes. The wave, current and wind directions can be drawn as arrows in the top right-hand corner of 3D views. You can control both what is drawn and the drawing data used.
2. The seabed is drawn as a grid using the seabed pen.
3. The sea surface is drawn as a grid or as a single line. This is controlled by the user's choice of **surface type** specified on the drawing page on the environment data form. If the type is set to **single line** then one line is drawn, aligned in the primary wave direction (that of the first wave train). If the type is set to **grid** then a grid of lines is drawn, aligned with the primary wave direction. This line or grid is drawn using the sea surface pen.
4. Shapes are drawn either as wire frames (blocks, cylinders and curved plates) or as a grid (planes). As well as controlling the pen colour, width and style, you can also control the number of lines used to draw a shape.
5. Vessels are drawn as a wire frame of edges and vertices defined on the vessel and vessel types data forms.
6. 3D buoys are drawn as a single vertical line of length equal to the height of the buoy.
7. 6D buoys are drawn as a wire frame of edges and vertices. Spar buoys and towed fish are represented by a stack of cylinders and are drawn accordingly, with a choice of square or circular cylinders. Lumped buoys have no defined geometry, so the vertices and edges or panels are explicitly user-defined on the buoy data form.
8. 6D buoy wings are drawn as rectangles in either the 6D buoy pen or the wing type pen as determined by the wing type data.
9. Lines are drawn as a series of straight lines, one for each segment, joining points drawn at each node. Separate pens are used for the segments and nodes, so you can, for example, increase the pen width used for the nodes to make them more visible. There is also, on the line data form, a choice of which pen to use to draw the segments.
10. Clumps are drawn as a thin vertical bar.
11. Drag chains are drawn using the colour and line style specified on the attachment types form. The hanging part of the chain is drawn as a line, of length equal to the hanging length and at the angle calculated using the above theory. The supported part of the chain (if any is supported) is separately drawn as a blob at the seabed, directly beneath the node. The drag chain drawing therefore directly reflects the way in which the chain is modelled.
12. Flex joints are drawn as a circular blob using the colour and line style specified on the attachment types form.
13. Links and winches are drawn as straight line segments joining the connection points.
14. Constraints are drawn as a pair of axes representing the in-frame and the out-frame, using the colour and line style specified on the constraint data form. The axis labels are drawn in user-specified colours which indicate whether individual degrees of freedom are free, fixed or imposed. If appropriate, then the coordinate mapping associated with a curvilinear constraint is drawn as a series of straight line segments representing the gridlines of the mapping.
15. Support cylinders are drawn as a straight line. The cylinder length is defined by the support type. Optionally the support cylinder ends can be drawn as circles with the support type diameter.
16. Morison elements are drawn as a straight line, with length defined by the element data.
17. Full field wind is drawn as a 2D grid using the wind pen, representing a slice, in the vertical $yz$ plane, of the full 3D wind field at the wind origin. Optionally, the wind field can also be drawn as arrows, representing the wind vectors on a series of user-specified $yz$ planes. The size, and colour, of these arrows is determined by the wind speed at each position and the vector field scale.
18. Line covered sections are not fully-fledged physical objects in the model; instead, the height of the cover is defined on a per arc length basis when the line is at some datum, as-buried, position. The covering material has no lateral extent and so cannot be drawn as a 3-dimensional object. Instead, it is drawn as a curve in the same vertical plane as the line (which moves horizontally with the line), to be interpreted as a rough representation of how close the line is to exiting the top of the cover. To make the drawing easier to visualise, the covered section is shown to form a closed loop down to, and along, the seabed. This is for cosmetic purposes only, and you should not necessarily read any physical significance into it.

**Notes:**
- Covered sections are only drawn in the wire frame view. The pen used for the drawing is determined by the cover type associated with the covered section.
- Any covered section for which the cover height has been set to N/A will not be drawn.
- Since the drawing does not take into account deformations of the seabed in the presence of the line, it is technically possible (although extremely unlikely) for the top of the cover to be defined beneath the seabed (as drawn in the 3D view). OrcaFlex ignores this for purposes of the drawing: the top of the cover will never be drawn below the seabed.
- Cover types with multiple layers can also be drawn.
- Some nodes can be buried under multiple covered sections simultaneously. Each covered section will be drawn separately in this case.

### Connections
All OrcaFlex model objects can be connected to other objects, and we use the terminology that a *child* object is connected *to* a *parent* object. To denote the possible connection points on child objects in a wire frame drawing, we draw them as the following small shapes:

- On a line or a link, end A is drawn as a triangle, end B as a circle. Mid-line connections are drawn as squares.
- Similarly for a winch, the first connection is drawn as a triangle, the last as a circle, and the others as squares.
- For all other objects, we draw triangles.

Their colour is determined by the nature of the connection:

- If the connection is made to a parent object, it is drawn in the colour of the parent object.
- A **fixed** connection is drawn in the colour of the global axes.
- An **anchored** connection is drawn in the seabed colour.

**Notes:**
- Connection drawing can be disabled from the preferences form, from the view menu, or by a view filter.
- Connections are only drawn when the model is in reset or statics complete state.

### Shaded drawing
For shaded views the various objects are drawn as follows:

1. View axes and global axes are drawn as small triplets of lines showing their origin and the orientation of their axes. The wave, current and wind directions can be drawn as arrows in the top right-hand corner of 3D views. You can control both what is drawn and the drawing data used.
2. The seabed is drawn with a solid pen colour, or as a procedurally textured surface. The surface can be drawn with a user-specified level of translucency.
3. The sea surface is drawn using a physically based rendering approach, modelling both refracted and reflected light. Small ripples can be added to the surface.
4. Shapes are drawn as solid objects and planes allow for user-specified levels of translucency. Alternatively shapes can be represented by an imported 3D model.
5. Vessels are drawn as a solid, filled-in shape based on the wire frame data. Alternatively vessels can be represented by an imported 3D model.
6. 3D buoys and clumps are drawn as an ellipsoid with the specified volume and height.
7. Lumped 6D buoys are drawn as a solid, filled-in shape based on their wire frame data. Spar buoys and towed fish are drawn as solid objects using the specified cylinder geometry. Alternatively 6D buoys can be represented by an imported 3D model.
8. 6D buoy wings are drawn as plates using their specified span and chord. Alternatively they can be represented by an imported 3D model.
9. Lines are drawn as a series of cylinders, one for each segment using the outer contact diameter as specified on the line type data form. There is also, on the line data form, a choice of which pen to use to draw the segments.
10. Drag chains are drawn as a chain with bar diameter derived from the drag chain's effective diameter.
11. Flex joints are drawn as cylinders with radius $2R$ and length $4R$ where $R$ is the radius of the node to which the flex joint is attached.
12. Links and winches are drawn as a series of cylinders joining the connection points. The diameter of the cylinders can be specified on the object's data form. Intermediate winch connections points are (optionally) drawn as spheres.
13. Constraints are drawn as a pair of axes representing the in-frame and the out-frame, using the colour and line style specified on the constraint data form. The axis labels are drawn in user-specified colours which indicate whether individual degrees of freedom are free, fixed or imposed. If appropriate, then the coordinate mapping associated with a curvilinear constraint is drawn as a series of cylinders representing the gridlines of the mapping. The diameter of the cylinders can be specified on the constraint's data form.
14. Support cylinders are drawn as cylinders with length and diameter defined by the support type.
15. Morison elements are drawn as cylinders, with length defined by the element data and diameter defined by the shaded drawing diameter of the element type. If a value of ~ is specified then the diameter is taken to be the normal drag diameter.
16. Full field wind can optionally be drawn as arrows, representing the wind vectors on a series of user-specified $yz$ planes. The size, and colour, of these arrows is determined by the wind speed at each position and the vector field scale.
17. Line covered sections are not drawn in the shaded drawing view.

### Name labels
There is a choice for which colour is used to draw the name label of each object:

1. **Object colour**: the name label is drawn using the pen colour.
2. **Specified colour**: the name label is drawn using a colour of your choice.

It may be easier to identify objects when the name label is drawn in the object's pen colour. However, in a shaded view this can make the name label hard to read, so you may want to specify a different contrasting colour instead.

The size of the name labels is controlled by the label scale.

### Customising drawing

1. You can choose, in the model browser and on the all objects data form, to hide objects, in which case they are not drawn in any wire frame or shaded views. Note that this does not exclude them from the OrcaFlex calculation: they have the same effect on the model, whether they are drawn or not.
2. Different aspects of the drawing (e.g. local axes, node axes, name labels, etc.) can be shown or hidden using the view preferences.
3. For more fine-grained control of all aspects of model drawing, view filters, which use pattern matching techniques, can be applied to individual view windows.

## Cross-References
- [[3Dviews.md|3D views]] -- wire frame and shaded 3D view modes
- [[Shadedgraphics.md|Shaded graphics]] -- PBR sea surface, sky, seabed rendering details
- [[Viewfilters.md|View filters]] -- per-view fine-grained drawing control
- [[Modelbrowser.md|Model browser]] -- show/hide objects
- [[Connectingobjects.md|Object connections]] -- connection types and colours
- [[Coordinatesystems.md|Coordinate systems]] -- global axes, local axes
- [Preferences](Preferences.htm) -- 3D view axes, draw connections, label scale
- [View menu](Viewmenu.htm) -- Axes and labels menu
- [Environment](Environment.htm) -- seabed, sea surface
- [Environment -- Drawing](Environment,Drawing.htm) -- seabed pen, sea surface pen, surface type, seabed type, translucency, ripples, wind pen, full field wind drawing
- [Vessels](Vessels.htm) -- vessel drawing
- [Vessel data -- Drawing](Vesseldata,Drawing.htm) -- vessel vertices and edges
- [Vessel types -- Drawing](Vesseltypes,Drawing.htm) -- vessel type wire frame data
- [Vessel types -- Shaded drawing](Vesseltypes,Shadeddrawing.htm) -- imported 3D models for vessels
- [3D buoys](3Dbuoys.htm)
- [6D buoys](6Dbuoys.htm)
- [6D buoys -- Spar buoy and towed fish properties](6Dbuoys,Sparbuoyandtowedfishproperties.htm)
- [6D buoys -- Lumped buoy drawing](6Dbuoys,Lumpedbuoydrawing.htm)
- [6D buoys -- Shaded drawing](6Dbuoys,Shadeddrawing.htm)
- [6D buoys -- Wings](6Dbuoys,Wings.htm)
- [Lines](Lines.htm)
- [Line data -- Drawing](Linedata,Drawing.htm)
- [Line data -- Seabed](Linedata,Seabed.htm) -- covered sections
- [Line types -- Contact data](Linetypes,Contactdata.htm) -- outer contact diameter
- [Shapes](Shapes.htm)
- [Shapes -- Blocks](Shapes,Blocks.htm)
- [Shapes -- Cylinders](Shapes,Cylinders.htm)
- [Shapes -- Curved plates](Shapes,Curvedplates.htm)
- [Shapes -- Planes](Shapes,Planes.htm)
- [Shapes -- Drawing](Shapes,Drawing.htm)
- [Links](Links.htm)
- [Winches](Winches.htm)
- [Constraints](Constraints.htm)
- [Constraints -- Drawing](Constraints,Drawing.htm)
- [Constraints -- Curvilinear coordinates](Constraints,Curvilinearcoordinates.htm)
- [Supports -- Modelling](Supports,Modelling.htm)
- [Supports -- Support type data](Supports,Supporttypedata.htm)
- [Morison elements](Morisonelements.htm)
- [Attachments -- Clumps](Attachments,Clumps.htm)
- [Attachments -- Drag chains](Attachments,Dragchains.htm)
- [Attachments -- Flex joints](Attachments,Flexjoints.htm)
- [Attachment types](Attachmenttypes.htm)
- [Cover types](Covertypes.htm)
- [All objects data form](Allobjectsdataform.htm)
- [Environment -- Wind data](Environment,Winddata.htm) -- full field wind
- [Model states](Modelstates.htm) -- connection drawing depends on state
