---
title: "Preferences"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Preferences.htm"
toc_path: "User interface"
source_hash: "45d178048efbf9616b23e460eaba1ee7ac152663.html"
topics: [user-interface, preferences, 3d-views, video-export, output, axes, labels, drawing, track-changes, data-forms, messages, batch-processing]
entities_referenced: [Vessel, 6DBuoy, Line, Turbine, Shape, Wing, Constraint, MorisonElement, Support]
concepts_referenced: [view-rotation-increment, refresh-interval, drawing-timeout, locate-object-method, anti-aliasing, video-codec, jpeg-compression, default-file-types, modal-data-forms, track-changes, batch-auto-save, out-of-balance-forces, modeless-data-forms]
related_pages: ["3Dviews.md", "Modelbrowser.md", "Replays.md", "Dataforms.md", "Shadedgraphics.md", "Variationmodels.md", "Restartanalyses.md"]
last_ingested: "2026-05-05"
---
# Preferences

## Summary
OrcaFlex has numerous customisable settings accessible from the Tools | Preferences menu. These cover: 3D view behaviour (minimum drag distance, rotation increment, refresh rate, drawing timeout, background colour, locate object method), axes and label display options (view axes, scale bar, global axes, environment axes, local axes, node axes, support cylinder axes, origins, name labels, connections, out-of-balance forces, label scale, anti-aliasing), video export codec settings (separate for shaded and wire frame graphics), output formatting (JPEG quality, decimal digits, program details, monochrome), default file types for exports, re-enabling disabled warning messages, track changes options, and miscellaneous settings (splash screen, statics progress window, file name display, modal/modeless data forms, batch auto-save).

## Key Content

### 3D view

#### Minimum mouse drag distance
Object positions are not updated until the mouse has been dragged at least this distance (in pixels). This prevents accidental changes to object positions. To make a small movement, drag away and then back again, or edit the coordinate directly in the object's edit data form.

#### View rotation increment
Each click on a 3D view rotation button increments or decrements the view azimuth or elevation by this amount.

#### Refresh interval
During a calculation, all 3D view and graph windows are updated at the rate specified. Different refresh intervals can be used for static and dynamic calculations.

**Warning:** The update frequency of 3D views and graphs can have an impact on calculation time. Be careful not to set the refresh intervals to be too short.

#### Drawing timeout
This sets the maximum amount of time that OrcaFlex will allow for the following 3D view drawing tasks:

1. **The wire frame sea surface:** this limit will commonly only affect models with a high sea surface grid density and/or number of wave components. 3D views with a disturbance vessel may be more prone to timing out due to the extra computational effort required to calculate the shape of the disturbed sea surface.

2. **The coordinate mapping for curvilinear constraints:** coordinate mappings that have time-dependence are much more likely to timeout when being drawn in the 3D view.

3. **The full field wind bounding box drawing:** if the full field wind is periodic and the bounding box drawing is enabled, then the series of wind boxes in the 3D view can become too large, leading to timeout.

If a drawing task exceeds the permitted time, then that part of the 3D view will not be displayed. A value of zero means that OrcaFlex will never timeout the drawing.

#### Background colour
This sets the background colour of all 3D view windows.

#### Locate object method
Can be either **flash object** or **hide other objects**. It determines what method the locate action in the model browser uses.

1. When the **flash object** preference is set then the locate action repeatedly draws and hides the object on the 3D view, like a blinking cursor.

2. When the **hide other objects** preference is set then the locate action temporarily hides all other objects.

Normally the default setting of **flash object** is sufficient to locate objects. However, if the model you are searching for is obscured by other objects then this method may not help you to locate the object. In this case you should use the **hide other objects** preference.

### Axes and labels
A number of different sets of axes and labels can be selected, either on the preferences form or via the view menu, for display on 3D views. These are as follows.

#### View axes
The view axes show the same directions as the global axes, but are drawn in the top right-hand corner of 3D views, rather than at the global origin.

#### Scale bar
Determines whether a scale bar is drawn in 3D views.

**Note:** The scale bar is not drawn for shaded graphics views because perspective would make it meaningless.

#### Global axes
Determines whether the global axes are drawn, at the model's global origin (0,0,0).

#### Environment axes
Determines whether the wave, current and wind directions are drawn in the 3D view. When multiple wave trains are present, the first wave train is the primary one, and its direction is drawn using the sea surface pen; the remaining wave train directions are all drawn in the secondary wave direction pen colour.

#### Local axes
Determines whether local axes for vessels, buoys, wings, Morison elements, line supports, line connections, turbines, shapes and wind are shown. Drawing the local axes on the 3D view helps you check the orientations of these objects.

**Note:** Local axes are not drawn for shaded graphics views.

#### Node axes
Determines whether axes for individual line nodes and turbine blade nodes are shown.

#### Support cylinder axes
Determines whether axes for individual cylinders within line supports are shown.

#### Origins
Determines whether indicator marks are drawn at the origins of vessels and 6D buoys.

**Note:** Origins are not drawn for shaded graphics views.

#### Name labels
Determines whether text labels are drawn to identify each object in the model. The size of the text can be controlled by the label scale preference.

#### Connections
Determines whether symbols are drawn to represent connections.

#### Out-of-balance forces
If selected, then in the static analysis (not during the simulation) there are extra lines drawn on the 3D view, representing the out-of-balance force acting on each vessel and buoy. This preference is sometimes useful for static analysis, since it enables you to see how far a buoy or vessel is from being in equilibrium.

The force is drawn as a line, starting at the force's effective point of application, the length of which represents the magnitude of the force. The scaling is piecewise linear and based on the view size of the 3D view. Lines up to viewsize/2 long mean forces up to 10 force units and lines from viewsize/2 to viewsize mean forces from 10 to 1000 force units.

**Note:** Out-of-balance forces are not drawn for shaded graphics views.

#### Label scale
Determines the size of name labels and label shape text. A value of 100% gives the default size.

#### Anti aliasing max sample count
For shaded graphics views, this specifies the maximum number of samples used per pixel in multi sample anti-aliasing (MSAA). OrcaFlex will choose the highest supported sample count on your machine equal to or less than this value. Set the max sample count to 1 to disable MSAA.

A higher sample count will improve the image quality, at a performance cost.

Typical sample counts are powers of 2 such as 2, 4 or 8. We would not advise setting the max sample count greater than 8. The improvement in quality at these levels is unlikely to be discernible, and the performance may be significantly impacted. In any case, very few graphics cards support values greater than 8.

### Video
The video preferences allow you to control the compression algorithm used to export video. The software which performs this compression is called a codec. Because the wire frame and shaded graphics modes produce very different images, they require different types of codec.

#### Shaded graphics codec
The run-length encoding which works well for wire frame graphics is not suitable for shaded replays, and in fact there is no suitable built-in codec in Windows. We recommend using an MPEG-4 codec, many of which are available. In our experience the freely available (licensed under the GPL) **XVID** codec performs very well. The shaded graphics topic has more information about the XVID codec.

You can choose to use other codecs that are installed on your machine. Should you do so then you must also specify the following information:

1. **Codec 4 character code**. Codecs are identified by unique codes, 4 characters long. Good alternatives to XVID include DIVX and the 3ivx codec (character code 3IV2).

2. **Padding**. MPEG-4 codecs commonly require round number frame sizes (width and height in pixels). For example XVID requires frame sizes to be multiples of 8. When OrcaFlex exports the video it ensures that the frame sizes are a multiple of this number. If you are unsure of what number to use for your codec, we recommend trying 8 -- this usually works.

3. **Colour depth**. Some MPEG-4 codecs require a specific colour depth. If you are unsure of what value to use then we recommend trying 32 bit or 16 bit colour depth.

#### Wire frame graphics codec
**Run-length encoding** is the default setting and is usually the best choice. This codec offers good compression rates for OrcaFlex wire frame video. The AVI files produced using this codec can be played on most Windows PCs.

If you choose **uncompressed** then each frame of the video is stored as an uncompressed bitmap. This means that the AVI file produced can be extremely large.

### Output

#### JPEG compression quality
A value between 1 and 100 that determines the quality of exported JPEG files. Lower values have poorer visual quality, but greater compression (i.e. smaller file size). Higher values have better visual quality, but less compression (i.e. larger file size).

#### Minimum digits after decimal separator
Controls the formatting of floating point values. OrcaFlex attempts to show at least the specified number of digits after the decimal separator. This may not always be achieved if there are too many digits before the decimal separator, or if engineering notation is used.

#### Add program/file details to output
If this is checked then external output includes text with details of the program version, file name, file modified time etc.

#### Monochrome output
If this is checked then external output (clipboard, exported images, printing etc.) is in black and white. This is useful with black and white printers, since otherwise pale colours may be drawn in very light grey and may be hard to see.

### Default file types
OrcaFlex outputs files of a wide variety of formats. For example, spreadsheets can be output in Excel, comma-separated or tab-delimited formats. When you save a file, you can select which format to use with the *save as type* drop-down on the standard file dialog. The default file types preferences allow you to control which file format is first selected when a file dialog opens.

### Messages
A number of OrcaFlex warning messages can be disabled by checking *don't show this message again* on the warning message form. Once a message has been disabled, it will not be shown again. These messages can be re-enabled by checking the appropriate box on this page.

### Track changes

#### Output browser group structure when tracking changes
Changes to the browser group structure are not change tracked. Often, the order of objects in the browser does not change, which means that writing this information to the variation YAML text data file would take up a lot of space in a file which might otherwise be quite concise. This preference allows you to choose whether or not to export this information when saving a YAML text data file for a variation model or restart analysis.

#### Modified data colour
The colour used to highlight tracked changes on data forms.

#### Potentially ignored data colour
Some model data can potentially be ignored during a restart analysis because it is instead overridden by the inherited state at the end of the parent simulation. One class of potentially ignored data are the position coordinates of model objects; in this case, the default behaviour is for the objects to continue from where they left off in the parent simulation, rather than snap back to whatever position the reset model data would dictate. Often, it is possible to prevent such potentially ignored data from actually being ignored by marking it as changed or otherwise specifying a new value for that data.

### Miscellaneous

#### Show splash screen
Determines whether OrcaFlex displays its *splash screen* when it starts up.

#### Show statics progress window when statics fails
Determines whether the statics progress window is shown automatically when statics calculations fail.

#### Display full file name in window caption
Determines how OrcaFlex displays the current file name in the main window caption. If the full file name is displayed (i.e. when the preference is checked), it may be truncated awkwardly, especially with very deep directory structures. If the preference is not checked, then only the final file name part of the full path is displayed. The full path to the file is always available using File | Properties.

#### Data forms are shown
Determines whether data forms are modal or modeless. If data forms are modal then, while a data form is showing, you cannot interact with other parts of the user interface, e.g. view windows, model browser, etc. If data forms are modeless then you can interact with other parts of the user interface while a data form is showing. When data forms are modeless you can view multiple data forms simultaneously.

#### Batch auto save
If this is enabled then simulations run in batch mode are automatically stored to simulation files at the specified regular auto-save interval. This is useful if your computer is prone to failure (for example because of overnight power failures), since the part-run simulation file can be loaded and continued rather than having to re-run the whole simulation from scratch. The auto-save interval should be neither too short, since then OrcaFlex will then waste a lot of time repeatedly storing away the results, nor too long, since then a lot of simulation work will be lost if a failure occurs.

## Cross-References
- [Tools menu -- preferences](Toolsmenu.htm#MenuToolsPreferences)
- [View control](Viewcontrol.htm)
- [[Viewparameters.md|View parameters]] -- view azimuth, elevation, disturbance vessel, disturbance position, graphics mode, fill mode, projection mode
- [How objects are drawn -- connections](Howobjectsaredrawn.htm#ConnectionDrawing)
- [Environment -- sea surface grid density](Environment,Drawing.htm#SeaSurfaceGridDensity)
- [Environment -- wave data](Environment,Wavedata.htm) -- number of wave components
- [Constraints -- curvilinear coordinates](Constraints,Curvilinearcoordinates.htm)
- [Environment -- wind data (full field)](Environment,Winddata.htm#WindFullField)
- [Environment -- wind drawing](Environment,Drawing.htm#FullFieldWindDrawing)
- [[Shadedgraphics.md|Shaded graphics]]
- [[Replays.md|Replays]] -- export video
- [[Modelbrowser.md|Model browser]] -- locate action
- [Coordinate systems](Coordinatesystems.htm)
- [Vessel data -- origin drawing](Vesseldata,Origindrawing.htm)
- [6D buoys -- origin drawing](6Dbuoys,Origindrawing.htm)
- [Support cylinder axes](Supports,Modelling.htm)
- [Shapes -- labels](Shapes,Labels.htm)
- [Data forms](Dataforms.htm)
- [File menu -- properties](Filemenu.htm#MenuFileProperties)
- [[Variationmodels.md|Variation models]] -- change tracking, parent models
- [[Restartanalyses.md|Restart analyses]] -- potentially ignored data
- [View menu -- axes](Viewmenu.htm#MenuViewAxes)
- [Text windows -- statics progress](Textwindows.htm#StaticsProgressWindow)
- [[Modelstates.md|Model states]] -- reset state
