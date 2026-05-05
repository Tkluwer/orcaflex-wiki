---
title: "Vessel types: Stiffness, added mass and damping"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,Stiffness,addedmassanddamping.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "a61713e9150eb94b5fc008ce0b3935655b3565da.html"
topics: [vessel types, hydrostatic stiffness, added mass, damping, wave radiation, displacement method, sectional method, frequency-dependent, convolution integral, impulse response function]
entities_referenced: [Vessel, VesselType]
concepts_referenced: [hydrostatic stiffness, added mass, wave radiation damping, displacement stiffness method, sectional stiffness method, centre of buoyancy, displaced volume, frequency-dependent added mass, convolution integral, impulse response function, cutoff time, cutoff tolerance, symmetric matrices, Kramers-Kronig relations, manoeuvring load]
related_pages: [Vesseltypes.md, Vesseltheory,Framesofreference.md, Environment,Seadata.md, Vesseltypes,Structure.md, Vesseltypes,Conventions.md, Vesseldata,Calculationdata.md, Vesseldata.md, Vesseltypes,Multibodydata.md, Vesseltheory,Stiffness,addedmassanddamping.md, Vesseltheory,Impulseresponseandconvolution.md, Modellingvesselslowdrift.md, Vesseltheory,Manoeuvringload.md, Importinghydrodynamicdata.md, Importinghydrodynamicdata,OrcaWave.md, Importinghydrodynamicdata,AQWA.md, Importinghydrodynamicdata,WAMIT.md, Importinghydrodynamicdata,Generictextfiles.md, Spreadsheets.md, Generaldata,Implicitintegration.md, Generaldata,Explicitintegration.md, Dynamicanalysis,Timedomainsolution.md, Generaldata,Dynamics.md]
last_ingested: "2026-05-05"
---
# Vessel types: Stiffness, added mass and damping

## Summary
This page describes the stiffness, added mass and damping data on the vessel type data form. It covers the reference origin, datum position, stiffness methods (displacement and sectional), displaced volume, centre of buoyancy, hydrostatic stiffness matrices, and the added mass and damping data including frequency-dependent and constant methods. The page also describes the impulse response function (IRF) parameters (time step, cutoff time, cutoff tolerance), the impulse response/added mass/damping graphs for verifying data consistency and cutoff effects, and data import options. Matrices must be symmetric; for multibody groups the matrices are $6N{\times}6N$ block matrices.

## Key Content

### Reference origin
The origin to which the stiffness, added mass and damping matrices all refer, with respect to the vessel axes.

### Reference origin datum position
The **Z** height of the reference origin above the mean water level and the **heel** and **trim** (relative to horizontal) when the vessel is in the datum position that was used to calculate its displaced volume, centre of buoyancy and hydrostatic stiffness matrix.

We use Z above mean water level, rather than Z relative to global axes, so that the vessel type data are independent of mean water level and of the choice of position of global origin.

### Stiffness method
- **Displacement** method: appropriate for most vessels. Uses Archimedes' principle, requires closed wet hull surface.
- **Sectional** method: more general, no requirement for closed hull. A single hull can be divided into multiple sectional vessels with open-ended wet hull surfaces.

### Displacement stiffness method
**Displaced volume**: the volume of water displaced by the vessel. **Centre of buoyancy** is specified relative to vessel axes, when the vessel is in the datum position.

#### Free-Floating equilibrium datum position
If the datum position is a free-floating equilibrium position:
- Displaced volume can be set to '~' (taken to equal the volume of water whose mass equals the structural mass of the vessel type).
- Centre of buoyancy coordinates can be all '~' (taken to be on the same vertical line as the vessel type centre of mass when in its datum position). Cannot be partially explicit.

#### Non-free-floating equilibrium datum position
Defined by setting displaced volume and/or centre of buoyancy explicitly (not '~'). Necessary when the datum position is a disturbed position where weight and buoyancy do not balance (e.g. TLP pulled-down position).

**Note:** The form of the buoyancy calculation depends upon whether the centre of buoyancy is given explicitly or as (~,~,~). The stiffness matrix linearises the shift in moment arm between centre of mass and centre of buoyancy; this approximation can be eliminated if the explicit position of centre of buoyancy is known.

#### Hydrostatic stiffness
Only the heave, roll and pitch rows of the matrix are specified; surge, sway and yaw rows are all zero. The matrix must be given with respect to axes through the reference origin in the conventions directions.

The hydrostatic stiffness only affects the vessel position in static analysis if the **include in static analysis** option is set to **6 DOF**. It only affects vessel motion in dynamics if primary motion is set to one of the **calculated** options.

### Sectional stiffness method
**Datum buoyancy load**: the load (force and moment) due to water pressure evaluated at the reference origin, when the vessel is in the datum position.

**Hydrostatic stiffness**: all six rows of the matrix are specified (unlike displacement method where only heave, roll, pitch rows are specified).

### Added mass and damping
The added mass and damping data represent the fluid loads on the vessel due to wave radiation effects. These loads only influence motion if primary motion is set to a calculated mode and added mass and damping is an included effect.

The matrices are given in all 6 degrees of freedom (or 6N for a multibody group). They must be given with respect to axes through the reference origin in the conventions directions.

OrcaFlex will only accept symmetric added mass and damping matrices. For vessels or multibody groups with zero forward speed, the matrices must be symmetric on theoretical grounds.

If manoeuvring load is included, the constant added mass matrix or (if frequency-dependent) the longest-period added mass matrix will be used to calculate the manoeuvring load.

#### Added mass and damping method
- **Constant**: single-valued added mass and damping matrices are used. Choose values appropriate to the expected frequency of vessel motion.
- **Frequency dependent**: multiple matrix pairs, each for a particular frequency or period. The data should obey the Kramers-Kronig relations for consistency.

#### Time step, cutoff time, cutoff tolerance
Frequency-dependent added mass and damping involves a convolution integral. Two mechanisms speed up computation:

1. **Integration time step**: can be set explicitly (default '~' = simulation time step). Internally rounded up to the next whole multiple of the simulation time step.
2. **Cutoff time**: truncates the convolution integral where the impulse response function has decayed sufficiently. Balancing accuracy vs speed.

You may set cutoff time to ~ and give a **cutoff tolerance** (percentage error relative to largest damping level). OrcaFlex will automatically calculate the cutoff time for that approximation level.

#### Cutoff graphs
Available on the impulse response, added mass and damping graphs form. The damping graphs show idealised vs realised (truncated) curves, helping you judge the cutoff effect. It is normally sufficient to look at diagonal components for relevant excited degrees of freedom.

#### View data
Presents the entire set of frequency-dependent data in a single spreadsheet window.

### Obtaining the data
All data can generally be obtained from diffraction program results. OrcaFlex can import directly from OrcaWave, AQWA, WAMIT, and generic text files with OrcaFlex-specific markers.

### Impulse response, added mass and damping graphs
Opened via the **show graphs** button. Shows the impulse response function (IRF), frequency-dependent added mass, and frequency-dependent damping data.

- For a solitary vessel: $6{\times}6$ matrices, 36 sets of graphs for each row DOF/column DOF pair.
- For multibody groups: $6N{\times}6N$ matrices, 36N<sup>2</sup> sets, with additional **row vessel** and **column vessel** drop-downs.

The IRF graph shows two curves: *idealised* (fine time step) and *model time step* or *specified time step* (actual realised IRF). For long time steps, the realised curve may depart significantly, indicating a need for shorter time steps.

The added mass graph shows a horizontal intercept for the infinite frequency added mass. The damping graph shows idealised and realised-at-cutoff curves to help select cutoff time/tolerance.

#### Frequency domain
If frequency domain solution method is selected, the IRF graph is not available (IRF is a time domain concept), cutoff controls are not shown, and the damping graph shows only a single idealised curve.

## Cross-References
- [[Vesseltypes.md]] -- vessel type data form
- [[Vesseltheory,Framesofreference.md]] -- vessel axes
- [[Environment,Seadata.md]] -- mean water level
- [[Vesseltypes,Structure.md]] -- structural mass and centre of mass
- [[Vesseltypes,Conventions.md]] -- direction conventions for matrix axes
- [[Vesseldata,Calculationdata.md]] -- included effects and primary motion
- [[Vesseldata.md]] -- vessel length
- [[Vesseltypes,Multibodydata.md]] -- multibody group added mass and damping
- [[Vesseltheory,Stiffness,addedmassanddamping.md]] -- detailed theory
- [[Vesseltheory,Impulseresponseandconvolution.md]] -- IRF theory and consistent data
- [[Modellingvesselslowdrift.md]] -- damping effects on slow drift
- [[Vesseltheory,Manoeuvringload.md]] -- manoeuvring load
- [[Importinghydrodynamicdata.md]] -- data import overview
- [[Importinghydrodynamicdata,OrcaWave.md]] -- OrcaWave import
- [[Importinghydrodynamicdata,AQWA.md]] -- AQWA import
- [[Importinghydrodynamicdata,WAMIT.md]] -- WAMIT import
- [[Importinghydrodynamicdata,Generictextfiles.md]] -- generic text file import
- [[Spreadsheets.md]] -- spreadsheet output for view data
- [[Generaldata,Implicitintegration.md]] -- implicit integration time step
- [[Generaldata,Explicitintegration.md]] -- explicit integration time step
- [[Dynamicanalysis,Timedomainsolution.md]] -- time domain solution
- [[Generaldata,Dynamics.md]] -- frequency domain solution method
