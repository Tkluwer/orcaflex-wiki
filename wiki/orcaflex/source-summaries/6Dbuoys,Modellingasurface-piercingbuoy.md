---
title: "6D buoys: Modelling a surface-piercing buoy"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Modellingasurface-piercingbuoy.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "61f61020a277c9ca954d0b577a4c3fac5864547c.html"
topics: [6d-buoys, spar-buoys, surface-piercing, modelling, workflow, calm-buoys, discus-buoys, drag, added-mass, damping, calibration]
entities_referenced: [Spar Buoy, 6D Buoy, CALM Buoy]
concepts_referenced: [surface-piercing buoy modelling, geometry setup, mass and inertia, stability check, added mass, drag, damping, calibration, radiation damping, heave, pitch]
related_pages: ["6Dbuoys.md", "6Dbuoys,Sparbuoyandtowedfishproperties.md", "6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md", "6Dbuoys,Sparbuoyandtowedfishdragslam.md", "6Dbuoys,Wingdata.md", "6Dbuoys,Commondata.md", "6Dbuoytheory,Overview.md", "6Dbuoytheory,Sparbuoyandtowedfishdrag.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Modelling a surface-piercing buoy

## Summary
This page provides a detailed step-by-step workflow for setting up an OrcaFlex model of a surface-piercing buoy (such as CALM, SPAR, or discus buoys) using the spar buoy type. Despite its name, the OrcaFlex spar buoy can model any axisymmetric body. The process covers seven major steps: creating a simple model, setting up geometry, defining mass/inertia, checking floatation and stability, and setting added mass and drag/damping data. Special guidance is given for SPAR buoys versus discus/CALM buoys, with emphasis on calibration against real test data for the latter.

## Key Content

Surface-piercing buoys, such as CALM buoys, SPAR buoys, and meteorological discus buoys, can be modelled in OrcaFlex by the spar buoy type of 6D buoy. Despite its name, the OrcaFlex spar buoy can be used to model any axisymmetric body. Spar buoys have a large amount of data, enabling a wide range of effects to be modelled, but this can also make it complicated to set up.

### 1. Create a simple model containing just a spar buoy

Start by modelling the free-floating behaviour of the buoy, without connecting any lines. This allows basic buoy behaviour to be established before complications such as moorings are introduced. Set up an OrcaFlex model containing only a spar buoy with no waves or current.

- Set the buoy's applied load to zero. This may be used later to account for wind force on the upper part of the buoy (needing the projected area exposed to wind).
- Set the buoy's Munk moment coefficient to zero: a non-zero value is only appropriate for a slender body in near-axial, fully-submerged flow.
- Set the number of wings to zero. Wings are normally only relevant to towed fish.
- Set all the buoy's drag and added mass data to zero for now. Correct values will be assigned later.

### 2. Set up the geometry data

Spar buoys have their own local buoy axes. The buoy $z$-axis direction must be parallel to the axis of the buoy and the buoy $x$ and $y$-axes parallel to the other two principal directions of structural inertia. Define the position of the centre of mass relative to this local coordinate system (supplied by manufacturer).

Set the stack base position -- the position of the centre of the bottom of the buoy relative to the buoy axes (with $z$-coordinate $-h$, where $h$ is the axial distance from the bottom to the buoy origin).

Set up a number of cylinders with their lengths and diameters to represent the buoy shape. Set lengths and diameters corresponding to the length and volume for each section. Tapered sections may be represented by a series of short cylinders with progressively increasing or decreasing diameters.

**Recommendation**: Use a number of short cylinders even where the buoy diameter is constant over a long length. More cylinders will, in general, give more accurate results, though at the cost of reduced computation speed.

Check geometry by zooming in on the buoy in a wire frame 3D view. Turn on local axes drawing to confirm buoy origin placement.

The bulk modulus value is not relevant to a surface-piercing buoy (leave at default).

### 3. Set up the mass and inertia data

Define the mass and moments of inertia of the buoy (should be supplied by manufacturer).

- Mass is the weight of the buoy in air.
- $I\urm{z} =$ moment of inertia about the buoy axis
- $I\urm{x}, I\urm{y} =$ moments of inertia about axes perpendicular to the buoy axis, through the centre of mass. Usually reasonable to assume $I\urm{x} = I\urm{y}$.

If manufacturer data for moments of inertia is unavailable, they can be calculated approximately from the masses of the various parts of the buoy and their general distribution.

### 4. Check that the buoy floats at the correct draught

Set the initial position and attitude of the buoy to its expected equilibrium position. The initial position is that of the buoy local origin, calculable from the buoy draught (supplied by manufacturer). Set the initial attitude to $(0,0,0)$.

Set degrees of freedom included in statics to **none** and run the simulation, looking at the time history result for buoy $Z$. If data is correct the buoy should remain in its initial position and attitude, with perhaps just small oscillations. If buoy $Z$ shows significant oscillations, something is wrong that needs tracing and correcting before proceeding.

### 5. Check that the buoy is stable

Check stability by setting the rotation 2 value of the initial attitude to, say, 10 degrees and running the simulation. If the buoy falls over then there is something wrong with the centre of mass or the volume distribution -- this must be corrected.

Note: It is possible that the buoy is not intended to be stable on its own (e.g. stability may only be achieved when moorings are connected). In this case, include the moorings in the model to check stability.

### 6. Set the added mass data

The $x$ and $y$ added mass coefficients can be simply assigned the value 1.0 -- the standard value for a cylinder in flow normal to its axis.

Added mass in the $z$ direction should be estimated from published literature (DNV rules, Barltrop & Adams, 1991) and distributed between the immersed cylinders. Hydrodynamic loads are only applied to the immersed parts of the model.

Ideally, these data should then be checked by comparing the heave and pitch natural periods of the model against values from model tests or full scale measurements, with adjustments made as necessary.

### 7. Set the drag and damping data

The best approach depends on whether the buoy is a SPAR (length great compared to diameter) or a surface-following discus shape such as an oceanographic buoy. CALM buoys are usually closer to the discus configuration, often with a damping skirt submerged at normal draft.

#### Spar buoys

Set the drag areas for each cylinder to the areas of the buoy part which that cylinder represents, exposed to fluid drag in the corresponding direction. Specify areas that are exposed when **fully submerged**: OrcaFlex automatically calculates the proportion of each cylinder that is submerged and scales all fluid loads by that proportion wet.

For a cylinder of diameter $d$ and length $l$:
- Normal drag area: $dl$ (area when viewed normal to axis)
- Axial drag area: $\pi d^2/4$ (area when viewed end-on)

Where cylinders represent non-cylindrical parts (e.g. pipework and turntable on deck) or are shielded from drag by adjacent structure, drag areas should be set accordingly.

Set drag force coefficients based on literature values (Barltrop & Adams 1991, Hoerner 1965, DNV-RP-C205). Standard book values do not include energy absorption by wave-making at the free surface -- this is a linear term that must be implemented by adjusting drag coefficients of one or more cylinders.

Unit damping force data can be set to zero initially. If persistent small amplitude oscillations appear, a non-zero value may be set to damp this out.

For drag area moments, drag moment coefficients, and unit damping moment: for the normal direction these can usually all be left as zero provided the buoy is subdivided into sufficiently short cylinders. In the axial direction, these values represent drag and damping effects in yaw; if important, use values corresponding to skin friction on the cylinder surface and form drag on protuberances.

Run simulations of heave and pitch oscillations and check that their rate of decay is reasonable and consistent with real data.

#### Discus and CALM buoys

These require different treatment since they have little axial extension; radial extension most affects pitch properties, and axial discretisation into cylinders does not capture important effects. Pitch damping is often mostly due to radiation damping (surface wave generation), especially important for a CALM buoy with a skirt.

OrcaFlex has rotational drag and damping data for this, but there is little literature guidance. **Strong recommendation**: calibrate against real test results from model or full scale tests, using time history graphs of buoy heave and pitch in still water from a displaced position.

Detailed calibration procedure:

1. For the normal direction, define the drag area, drag force coefficient, and unit damping force as described for spar buoys.
2. Set the axial unit damping force to zero and run a simulation matching real heave time history conditions (same initial $Z$ displacement).
3. Adjust the axial drag area and drag force coefficients until the OrcaFlex buoy's $Z$ time history matches the real one. Since drag area and drag coefficient are multiplied together in the drag force calculation, fix one and adjust the other.
4. For the axial direction, set the drag area moment, drag moment coefficient and unit damping moment as described for spar buoys.
5. Then set the normal drag area moment, drag moment coefficient and unit damping moment to best match the real pitch time history.
6. Setting damping data may disturb the match previously obtained in the large amplitude phase, in which case the drag data may need readjustment.

## Cross-References

- [[6Dbuoys.md|6D buoys]] -- parent entity page
- [[6Dbuoys,Sparbuoyandtowedfishproperties.md|Spar buoy properties]] -- geometry and cylinder data
- [[6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md|Spar buoy added mass and damping]] -- added mass coefficients and damping data
- [[6Dbuoys,Sparbuoyandtowedfishdragslam.md|Spar buoy drag & slam]] -- drag forces, moments, slam data
- [[6Dbuoys,Wingdata.md|Wing data]] -- wing data (for towed fish)
- [[6Dbuoys,Commondata.md|6D buoy common data]] -- mass, inertia, initial position
- [[6Dbuoytheory,Overview.md|6D buoy theory overview]] -- proportion wet calculation
- [[6Dbuoytheory,Sparbuoyandtowedfishdrag.md|Spar buoy drag theory]] -- drag force formulae
