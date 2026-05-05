---
title: "View filters"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Viewfilters.htm"
toc_path: "User interface|3D views"
source_hash: "6bcf5a3113ec7d0c27737ea5e970d90229ae462d.html"
topics: [user-interface, 3d-views, view-filters, regular-expressions, PCRE, pattern-matching, object-visibility, drawing-control, YAML]
entities_referenced: [Vessel, 6DBuoy, Line, Turbine, Shape, Constraint, MorisonElement, Winch, Link, Support]
concepts_referenced: [view-filters, regular-expressions, PCRE, pattern-matching, filter-algorithm, include-exclude, drawing-properties, view-axes, node-axes, local-axes, global-axes, object-visibility, name-labels, connections, compass, YAML-format]
related_pages: ["3Dviews.md", "Viewfilterexamples.md", "Howobjectsaredrawn.md", "Modelbrowser.md", "Preferences.md"]
last_ingested: "2026-05-05"
---
# View filters

## Summary
View filters provide fine-grained, per-view control over which aspects of the OrcaFlex model are drawn in 3D view windows. They use regular expression pattern matching (PCRE flavour) against object names and types, applied sequentially as include/exclude actions to determine the final drawing state for each property (e.g. whether an object is shown, whether axes are drawn, whether name labels appear). Each 3D view window has its own filter, saved as a YAML `.vflt` file that can also be embedded in workspace files. The page also documents a built-in testing/debugging tool with pattern matching and filter audit capabilities.

## Key Content

### Overview
For complex or large models, 3D views can be excessively cluttered. OrcaFlex offers facilities to allow control over which aspects of the model are drawn:

1. Individual objects can be hidden. The hidden state is part of the object's data and so impacts all views. This state is saved to and loaded from data files.
2. Different drawing aspects (e.g. local axes, node axes, name labels, etc.) can be shown or hidden using the view preferences. Because these are preferences they persist in the user profile, rather than in data files. Again, changes to view preferences impact all views.
3. View filters allow fine-grained control of all aspects of model drawing, and can be applied to individual view windows. View filters are an advanced feature based on regular expression pattern matching, and do have a significant learning curve.

**Note:** Because view filters are an advanced feature with significant complexity, we recommend that you read through the view filter examples.

### View filter data
The view filter data for a specific 3D view window is opened using the view filter button on the view window's toolbar, or via Menu | Edit view filter.

View filter data is associated with, and owned by, the view window to which it is applied. Each view window has its own filter, and therefore each view window can use a different filter. However, if you wish to apply a filter to all view windows, you can use the **apply to all views** button.

You can save view filters using the file menu or save button on the toolbar. View filter files can be opened in a similar way. View filter files are YAML format text files that by default use a `.vflt` file extension. Any view filter data, for each view window, is included in workspace files when they are saved.

The data are defined by a number of filter items. Each item specifies the **property** which is to be filtered, the **action** to perform (exclude or include) and the regular expression **patterns** that are matched against object names and object types.

### Property
The property specifies which aspect of drawing is to be filtered. This can be one of the following values:

| Property name | Effect |
|---------------|--------|
| Shown | Whether the entire object is drawn |
| View axes | Whether view axes are drawn. These show the same directions as the global axes, but are drawn in the top right-hand corner of 3D views. |
| Scale bar | Whether the scale bar is drawn. |
| Global axes | Whether the global axes are drawn, at the model's global origin (0,0,0). |
| Environment axes | Whether the wave, current and wind directions are drawn. |
| Local axes | Whether local axes for vessels, buoys, wings, Morison elements, line supports, line connections, turbines, shapes and wind are shown. |
| Node axes | Whether axes for individual line nodes and turbine blade nodes are shown. |
| Support cylinder axes | Whether axes for individual cylinders within line supports are shown. |
| Origins | Whether indicator marks are drawn at the origins of vessels and 6D buoys. |
| Name labels | Whether text labels are drawn to identify each object in the model. |
| Connections | Whether symbols are drawn to represent connections. |
| Out of balance forces | Whether, during static analysis, lines representing the out-of-balance force acting on vessels and buoys are drawn. |
| Compass | Whether the compass is drawn. |

**Note:** The compass can only be drawn if the north direction is defined, and is only drawn in plan view.

### Action
Either **include** or **exclude**. This determines how the filter acts when the patterns match. For example, consider the *shown* property. If the patterns match, and the action is *include*, then the object will be drawn. If the action is *exclude*, then the object will not be drawn.

### Name and type patterns
These are regular expression patterns that are matched with object name and object type, respectively. If both patterns match then the action will be applied.

Pattern matching ignores letter case, and an empty pattern matches any text.

OrcaFlex uses the PCRE flavour of regular expression. The PCRE version used by OrcaFlex is displayed in the about window.

Most properties apply to individual objects and so the pattern matching is against the object's unique name, and its type. However, some properties apply model wide and so the name and type do not need to be used to filter. For such properties a value of *global* is used for both name and type, although you never need to filter for this value. Model wide properties should always be used with empty name and type patterns. The model wide properties are: view axes, scale bar, global axes, environment axes and compass.

### Filtering algorithm
The filter items are processed sequentially to update the drawing state (a boolean true or false) for each specific property of each object which potentially can draw this property. The final value of this drawing state determines whether or not the property is drawn.

#### Initialise state
A boolean state flag is set to its default value, as follows:

| Property name | Default |
|---------------|---------|
| Shown | Determined by object data (hidden) |
| Compass | Determined by object data (north direction) |
| All other properties | *GUI*: determined by view preferences. *API*: determined by view parameters (TViewParameters) |

#### Iterate over filter items
1. Each filter item in the list is evaluated in order.
2. Only items that explicitly specify the property under consideration are relevant; others are ignored.

#### Pattern matching
For items specifying the property, two regular expression matches are performed:

1. Object name is matched against the item's name pattern.
2. Object type is matched against the item's type pattern.

The item is considered a match only if both regex tests succeed.

**Note:** As well as the named objects in your model, some additional parts of the drawing are named, e.g. sea, seabed, etc. The full list of such names can be discovered by using the **populate text with object names** button on the **pattern matching** page of the **test and audit** form, as introduced below. Similarly, the full list of object types can be discovered by using the **populate text with object types** button.

#### Apply action
If the item matches, the item's action is applied to the state:

1. Include: set state to true
2. Exclude: set state to false

#### Finalise decision
After all filter items have been processed, the final state determines whether the drawing aspect associated with the property is drawn.

### Testing and debugging view filters
OrcaFlex provides a tool to help develop and debug filters, available by clicking on the *test* button. This tool allows you to test pattern matching in isolation, and to audit the filtering algorithm step by step.

#### Pattern matching
The *pattern matching* page allows you to test regular expression patterns interactively. You need to populate the *test text* field with a range of values, typically these will be either object names, or object types. This text field can be populated automatically with the names of the objects from the current model, or the list of possible type names.

You can then enter a *pattern* to be tested. Each line in the test text field is tested against the pattern, one by one, and all matches are highlighted.

#### Filter audit
The *audit filter* page allows you to debug and inspect, step by step, how the filtering algorithm (as described above) is applied to a specific *property*, *object name* and *object type*.

You would typically use this to check that more complex filters are working as you expect. If you find that a specific drawing aspect is not showing when you expect it to show, or vice versa, then you can set the input fields on this form to specify that drawing aspect, the name of the object in question, and its type.

The *default value* is the initial value of the boolean state flag, as documented above. This allows you to experiment with different default values, and not rely on the current default, as determined by user data or view preferences.

The audit output reports the outcome of each of the steps of the filtering algorithm. The output does not record any filter items that don't have a property matching the property under test.

## Cross-References
- [[3Dviews.md|3D views]]
- [[Viewfilterexamples.md|View filter examples]]
- [[Howobjectsaredrawn.md|How objects are drawn]] -- hiding objects, connection drawing
- [[Modelbrowser.md|Model browser]] -- show/hide objects
- [Preferences](Preferences.htm) -- view preferences for 3D view axes
- [Data files](Datafiles.htm)
- [Workspaces](Workspaces.htm)
- [Coordinates systems](Coordinatesystems.htm) -- global axes
- [Vessels](Vessels.htm) -- vessel origins
- [6D buoys -- Origin drawing](6Dbuoys,Origindrawing.htm) -- 6D buoy origins
- [About window](Helpmenu.htm#MenuHelpAbout) -- PCRE version display
- [PCRE (Wikipedia)](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions)
- [Regular expressions (Wikipedia)](https://en.wikipedia.org/wiki/Regular_expression)
- [TViewParameters (OrcFxAPI)](https://www.orcina.com/webhelp/OrcFxAPI/Redirector.htm?TViewParameters.htm)
