---
title: "Vessel types: Sea state disturbance RAOs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,SeastatedisturbanceRAOs.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "d822677f293c67479466dbae7fb4d741fa5a89df.html"
topics: [vessel types, sea state disturbance, RAOs, wave shielding, velocity potential, disturbed sea, interpolation]
entities_referenced: [Vessel, VesselType, 3DBuoy, 6DBuoy, Line]
concepts_referenced: [sea state disturbance, velocity potential disturbance RAOs, disturbed sea state, wave shielding, interpolation on position/direction/period, 5D interpolation, 2D interpolation, complete grid, missing data placeholder, sea surface elevation]
related_pages: [Environment,Wavedata.md, 3Dbuoys.md, 6Dbuoys.md, Lines.md, Linedata,Fluidloads.md, Linedata,Attachments.md, Vesseltypes.md, Vesseltypes,Multibodydata.md, Vesseltypes,Conventions.md, Vesseldata,Calculationdata.md, Vesseltheory,Seastatedisturbance.md, Importinghydrodynamicdata,OrcaWave.md, Importinghydrodynamicdata,WAMIT.md, 3Dviews.md, Viewparameters.md, Environment,Results.md, Vesselmodellingoverview.md]
last_ingested: "2026-05-05"
---
# Vessel types: Sea state disturbance RAOs

## Summary
This page describes the sea state disturbance RAO facility, which models how a large vessel disturbs the surrounding wave field, affecting nearby objects. Disturbance effects are defined using velocity potential disturbance RAOs on the vessel type data form. The page covers the concept of disturbed sea state, which objects can be disturbed (3D buoys, 6D buoys, lines, line attachments), the data format (a table with direction, period/frequency, position, and RAO amplitude/phase with optional gradients), two interpolation methods (5D on position/direction/period, and 2D on direction/period only), treatment of values outside the specified range, handling missing data with the '?' placeholder, and examples of manual estimation and importing from external programs.

## Key Content

### Introduction
By default, objects in OrcaFlex experience the *undisturbed* sea. In reality, large objects such as vessels can significantly disturb the sea state experienced by other objects nearby due to wave radiation and diffraction.

You can model the disturbance effects of a vessel (or a multibody group) with sea state RAO data for the vessel's type. The **disturbance vessel**'s effects can be applied to nearby 3D buoys, 6D buoys and lines (including line attachments). This can model effects such as wave shielding.

#### Sea state RAOs
The sea state effects are specified on the sea state RAOs page of the vessel type data. Sea state RAO data are velocity potential disturbance RAOs, from which OrcaFlex can calculate the sea surface elevation, fluid velocity and acceleration in the disturbed sea state. Essentially they define the amplitude scaling and phase shift of the velocity potential of disturbed wave components relative to the incoming undisturbed wave components, as a function of position, wave direction, and wave period.

OrcaFlex requires velocity potential disturbance RAOs as input (rather than disturbed elevation/velocity directly) because (i) this is more convenient for manual entry, and (ii) interpolation on velocity potential is much better-behaved.

Some vessel motion diffraction analysis programs can calculate sea state results at a grid of points. OrcaFlex can import such data from OrcaWave and WAMIT output files.

**Warning:** OrcaFlex's sea state disturbance model is **not valid** for nonlinear wave theories; a warning will be issued if a nonlinear wave train has been included.

#### Disturbed objects
You select which objects are affected by a vessel's disturbance by setting the **disturbance vessel** on the object's data form. The following objects can experience disturbed sea state: 3D buoys, 6D buoys, line sections and line attachments (clumps, drag chains, 6D buoys, stiffeners). You cannot apply disturbance effects to other vessels using sea state RAOs (use a multibody group instead).

- **3D and 6D buoys:** disturbance vessel on the buoy data form.
- **Lines:** specified per line section, on the fluid loads page.
- **Line attachments:** use the disturbance vessel of the node to which the attachment is connected.

**Note on line section boundaries:** If a disturbance vessel for a line section is not **(none)**, all nodes in that section are subject to that vessel's disturbance. Two neighbouring sections may not specify different disturbance vessels (unless one is (none)). You can work around this by breaking one section into two with an intervening section of one segment set to (none).

#### Visualising
Sea state disturbance can be visualised in a 3D view by selecting a disturbance vessel for the 3D view. Sea state results associated with individual objects will include disturbance effects if the object has a disturbance vessel. You can also select a disturbance vessel when viewing environment results.

### Sea state disturbance RAO data

The disturbance effects are specified in a table of velocity potential disturbance RAOs. The table columns are:

- **Direction:** $\theta$, the heading of the wave component relative to the vessel.
- **Period or frequency:** the period $(T)$ or frequency of the wave component.
- **Position:** ($x,y$ relative to vessel origin, $Z$ relative to mean water level). The frame origin is at the mean sea surface, the $Z$-axis points vertically upwards, the $x$ & $y$ axes are horizontal ($x$ positive vessel forwards, $y$ positive to port), following low frequency yaw only.
- **Velocity potential disturbance RAO amplitude & phase:** dimensionless amplitude ratio and phase (leads or lags, degrees or radians).
- **Velocity potential disturbance RAO gradients:** optional spatial gradients for better accuracy.

The RAO data points can be visualised on a 3D view using the **view sea state RAO points** button.

**Note on conventions:** The conventions that apply to sea state disturbance RAOs are whether waves are referred to by period or frequency, and the phase conventions. Other vessel type conventions do NOT apply to sea state RAOs.

#### Calculation or specification of RAO gradients
The spatial gradients of the disturbance RAO are required for calculating wave component properties from the disturbed velocity potential. If gradient data is available, choosing **specified** will lead to better representation. If **calculated** is chosen, gradients are estimated using finite-difference differentiation of the RAO data.

### Interpolation of sea state disturbance RAOs

Two interpolation options are available:

#### Interpolation on position, direction and period (5D)
For each wave component at each disturbed object position at each time step, OrcaFlex calculates the disturbance RAO using full 5D interpolation. This requires a *complete grid*: the table must contain rows for every combination of the given direction, period, x, y, Z values ($n_\theta \cdot n_T \cdot n_x \cdot n_y \cdot n_Z$ rows). This option updates disturbance as the object moves relative to the vessel.

- Period, x, y, Z interpolation: linear Cartesian.
- Direction interpolation: linear circular (modulo 360 degrees).
- No extrapolation outside the grid -- edge values are used instead.

#### Interpolation on direction and period only (2D)
OrcaFlex finds the position in the table closest to the disturbed object's position at the start of the simulation, and forms a cut-down table without the position columns. This option does not account for change in disturbance due to object movement during simulation.

- The cut-down table must be complete in direction and period values.
- Faster than 5D but less accurate if disturbed objects move significantly.

#### Treatment of values outside range
If a wave component period is outside the range specified, OrcaFlex uses the data for the lowest or highest period in the table (no extrapolation). For 5D interpolation, x, y, Z values outside the grid are handled similarly. Direction uses circular interpolation.

#### Missing sea state RAO data ('?' placeholder)
When the disturbance vessel lies at the centre of the grid, some field points may lie within the vessel's hull. Diffraction packages may produce meaningless results at such points. You can set **all** dependent variables to **?** for rows within the hull. OrcaFlex will compute a representative value consistent with neighbouring points. If an object strays close enough that one of these undefined points is used, OrcaFlex reports a warning. The **?** placeholder is not permitted for 2D interpolation -- offending points should simply be removed.

### Sea state disturbance examples

#### Using sea state data from an external program
OrcaFlex can import sea state RAO data from OrcaWave and WAMIT output files. WAMIT outputs sea surface elevation/fluid pressure/velocity RAOs, which OrcaFlex automatically converts to velocity potential disturbance RAOs.

#### Using estimated sea state data
If externally-calculated results are not available:

1. **Simple scaling, independent of direction, period and position:** A single row with arbitrary direction, period and position values, the desired scaling factor as disturbance RAO amplitude (zero phase, calculated gradients). Amplitude of 1 = no disturbance.
2. **Simple scaling, differing for different disturbed objects:** One row per disturbed object with $(x,y,Z)$ matching their start-of-simulation positions, using 2D interpolation.

## Cross-References
- [[Environment,Wavedata.md]] -- undisturbed sea state definition
- [[3Dbuoys.md]] -- 3D buoy disturbed objects
- [[6Dbuoys.md]] -- 6D buoy disturbed objects
- [[Lines.md]] -- line disturbed objects
- [[Linedata,Fluidloads.md]] -- line section disturbance vessel
- [[Linedata,Attachments.md]] -- line attachment disturbance
- [[Vesseltypes.md]] -- vessel type data form
- [[Vesseltypes,Multibodydata.md]] -- sea state disturbance for multibody groups
- [[Vesseltypes,Conventions.md]] -- applicable conventions
- [[Vesseldata,Calculationdata.md]] -- primary motion and low frequency heading
- [[Vesseltheory,Seastatedisturbance.md]] -- sea state disturbance theory
- [[Importinghydrodynamicdata,OrcaWave.md]] -- OrcaWave import
- [[Importinghydrodynamicdata,WAMIT.md]] -- WAMIT import
- [[3Dviews.md]] -- visualising sea state on 3D views
- [[Viewparameters.md]] -- selecting disturbance vessel for 3D views
- [[Environment,Results.md]] -- viewing environment results with disturbance
- [[Vesselmodellingoverview.md]] -- modelling overview
