---
title: "Modal analysis: Data and results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modalanalysis,Dataandresults.htm"
toc_path: "Modal analysis"
source_hash: "fa80c4ee4e99ba43bcfc3bc678b98d32d059e620.html"
topics: [modal analysis, natural modes, mode shapes, VIV, results, line dynamics, SHEAR7]
entities_referenced: [Line, Vessel]
concepts_referenced: [modal analysis, whole system analysis, single line analysis, coupled objects, degrees of freedom, mode shape, mode type, offset distribution, normalisation, modes view, modes table, modes graph, mode loads, loads graph, VIV, SHEAR7 modes file, VIVA, eigensolvers]
related_pages: ["Modalanalysis,Theory.md"]
last_ingested: "2026-05-05"
---
# Modal analysis: Data and results

## Summary
This page covers the user interface and operational aspects of OrcaFlex's modal analysis feature, accessed from the results menu after a static calculation. It describes how to configure the analysis (whole system or single line, mode range, mode shape calculation), how degrees of freedom are determined, how mode types are classified, and the four output views: modes view (3D wire frame), modes table (periods, frequencies, mode shapes), modes graph (range graphs), and loads table/graph. The VIV page for single line analyses provides export to SHEAR7 and VIVA modes files.

## Key Content

### Overview
The modal analysis form, opened via the results menu, allows calculation and viewing of undamped natural modes of the whole system or of a single line. Modal analysis is only available when the static position of the model has been calculated, since it reports modes of oscillation about that static mean position.

### Performing Modal Analysis
You need to define:
1. **What to analyse**: **whole system** or a selected **single line**, and for single line, whether to **include coupled objects**.
2. **Which modes to calculate**: **All** modes or a **specified** range (for large systems it is much quicker to calculate only a small number of modes).
3. Whether to **calculate mode shapes**. If not, calculation is quicker but only natural periods are calculated, not mode shapes or mode loads.

### Degrees of Freedom
The degrees of freedom analysed depend on the analysis choice:

- **Whole system**: all free degrees of freedom in the model whose values are calculated by static analysis.
- **Single line** (not including coupled objects): the free degrees of freedom of that line.
- **Single line including coupled objects**: free degrees of freedom of that line, together with all other free degrees of freedom coupled to that line's degrees of freedom (determined by examining mass and stiffness matrices).
- For either type of single line analysis, degrees of freedom are augmented by any free degrees of freedom of child objects of the originally identified degrees of freedom.

**Note:** The ability to include coupled objects in a single line analysis is especially useful when creating mode shapes files for external VIV programs. For some systems the mode shapes are unrealistic if the analysed line is considered in isolation.

### Mode Shape and Mode Type
The **mode shape** consists of the collective offsets about the mean position (the normalised mode offset vector) of the free degrees of freedom, when that mode is excited.

For a single-line modal analysis, if the line is subject to non-zero current (relative to any starting velocity), the offset distribution and **mode type** classification are reported:

- **Offset distribution**: measures how inline, transverse, axial, and (if torsion included) rotational the mode is.
- **Mode type**: **Transverse** (>90% transverse component), **mostly transverse** (50-90%), **inline**, **mostly inline**, **axial**, **mostly axial**, **rotational**, **mostly rotational**, or **Mixed** (no component >50%).

**Note:** The offset distribution and mode type are only available for single line analyses where there is relative flow normal to the line. If there is no current, or the line is entirely above water, this information is not available.

### Modes View
If mode shapes have been calculated, the **modes view** page displays a wire frame 3D view of the system showing one selected mode shape superimposed on the static position. The current direction is also shown.

- **Mode** drop-down: choose which mode to display. When focused, use up/down arrow keys to quickly change modes.
- **Drawing exaggeration**: varies the amplitude of the drawn mode shape.
- **Draw node axes** and **animate mode shape**: further control over display.
- **Animation period**: **Mode period** (cycle period equals the selected mode period) or **fixed** (5s cycle period regardless of natural period).
- For single line analyses with relative flow, the mode type and offset distribution for the selected mode are also reported.

### Modes Table
Displays a spreadsheet with numerical details of calculated modes in order of increasing frequency. Without mode shapes: only periods and frequencies. With mode shapes: mode shapes reported with respect to global or local axes. For single line analyses with flow: mode type and offset distribution included.

If reported with respect to global axes, the associated modal mass and stiffness are also reported.

**Note:** The dimensions used to report modal mass and stiffness might seem counterintuitive because translational modal offsets are reported as lengths. Any linear scaling of the mode shape is still valid, which determines the dimensions of modal mass and stiffness.

### Modes Graph
Displays mode shapes as range graphs of normalised mode offset against arc length. Separate curves for $X$, $Y$, $Z$ with respect to global or local axes. Arc length axis can be horizontal or vertical and can be reversed.

For a whole system analysis with multiple lines, the curves for each line follow one another across the graph, with each line's arc length range added to the cumulative total of previous lines (in model browser types view order).

### Loads Table
**Mode loads** are the amplitudes of dynamic variations in shear force, tension, bend moment and torque, per unit mode amplitude, which would arise if the objects oscillated in a given single mode. Only available if mode shapes are calculated.

Mode loads correspond to the mode shape and their magnitudes are affected by normalisation. They represent the changes in line loads if the normalised mode shape was applied as an offset about the mean position, ignoring all nonlinear effects and fluid damping effects.

Mode loads are reported at line ends (in end node axes components) and at each mid-segment point (in line axes components). For whole system analysis, loads for each line are presented sequentially in types view order.

A single mode can be selected from the drop-down, or **all calculated modes** to produce a single combined table.

**Note:** The modal analysis assumes the system is linear. Most systems are not, and the OrcaFlex simulation includes (usually significant) nonlinear effects. Load variations from a simulation in which line positions are constrained to follow the mode shape will not, in general, match mode loads exactly.

### Loads Graph
Displays mode loads as range graphs against arc length. Separate graphs for shear force, tension, bend moment and torque. Shear force and bend moment include separate curves for $x$- and $y$-direction components; tension and torque present a single curve. For whole system analysis, lines follow one another across the graph as in the modes graph.

### VIV Page
Available only for single line analyses with mode shapes and the line at least partially underwater with non-zero relative current. Table reports modes in order of mode number with:

1. Mode number
2. Mode period and frequency
3. Mode type and offset distribution
4. **Export to modes file**: whether the mode will be included in the exported SHEAR7/VIVA modes file. Default selection: transverse and mostly transverse modes.

**Filter modes** boxes let you choose which mode types are shown in the table.

## Cross-References
- [[Modalanalysis,Theory.md|Modal analysis theory]] -- full theory, including eigensolvers, normalisation, and offset distribution formulas
- Resultsmenu.htm -- results menu
- 3Dviews.htm -- 3D views
- Viewcontrol.htm -- view control
- Navigatingin3Dviews.htm -- navigating 3D views
- SHEAR7.htm -- SHEAR7 VIV analysis
- VIVAdata.htm -- VIVA VIV analysis
- Linedata.htm -- line data including torsion
- Objectconnections.htm -- child objects
- Generaldata,Statics.htm -- statics data including starting velocity
- Modelbrowserviews.htm -- model browser views
- Frictiontheory.htm -- friction theory
