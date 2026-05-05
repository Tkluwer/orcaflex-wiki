---
title: "Vessel data: Time history"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseldata,Timehistory.htm"
toc_path: "Modelling, data and results|Vessels|Vessel data"
source_hash: "pages/956853c2643634003527b7fe7e74558678679512.html"
topics: [vessel, time history, primary motion, superimposed motion, degrees of freedom, ramping]
entities_referenced: ["Vessel"]
concepts_referenced: ["time history motion", "primary motion", "superimposed motion", "degrees of freedom", "datum point", "ramping", "Froude scaling"]
related_pages: ["Vesseldata,Calculationdata.md", "Timehistorydata.md", "Coordinatesystems.md", "Vesseltheory,Framesofreference.md", "Vesseltheory,Vesselrotations.md", "Dynamicanalysis.md", "Environment,Wavedata.md", "Environment,Datafortimehistorywaves.md", "Vesseltypes,Conventions.md"]
last_ingested: "2026-05-05"
---
# Vessel data: Time history

## Summary
This page describes how to define vessel motion as a series of time-dependent positions using time history data. Time history can be used for either primary motion or superimposed motion (or both). Primary motion time history specifies six degrees of freedom (X, Y, Z, rotation 1/2/3) measured relative to global axes. Superimposed motion time history specifies surge, sway, heave, roll, pitch, and yaw measured relative to the primary position in primary frame axes. Important notes cover time spacing flexibility, wave data matching requirements, ramping during build-up, and the irrelevance of vessel type conventions.

## Key Content

Time history data allow you to define the vessel motion as a series of time-dependent positions. To do so, you set the primary motion or superimposed motion calculation data (or, exceptionally, both) to **time history**, and then define the time history data on the primary motion or superimposed motion page (or both). These data define the vessel motion by specifying the six degrees of freedom of the vessel as a function of time.

### Primary motion degrees of freedom
For primary motion, the degrees of freedom are **X**, **Y**, **Z**, **rotation 1**, **rotation 2** and **rotation 3**. These are the positions of the datum point measured relative to the global axes.

### Superimposed motion degrees of freedom
For superimposed motion, the degrees of freedom are **surge**, **sway**, **heave**, **roll**, **pitch** and **yaw**. These are the positions of the datum point measured relative to the primary position of the vessel, in the primary frame axes directions.

For details of how rotations are applied, see order of application of rotations.

### Datum point offset consideration
Because the superimposed time history motion defines the position of the datum point, measured in the primary motion frame, your time history data for the surge, sway, and heave motion must be inclusive of the offset of the datum point from the vessel's local origin. That is, if your time history data are defined as the *displacement* of the datum point away from its initial position you need to add in the offset, of the datum point from the vessel's local origin, into your time history data.

### Notes

1. The time values in a vessel time history need not be equally spaced.

2. If there is any wave-generated motion present in a vessel's time history motion then the OrcaFlex wave data must match the wave that generated that motion. If you have suitable data for the wave elevation then you can use that to specify the wave by time history.

3. The position and velocity specified by a time history for the start of the simulation will not, in general, match the static state from which OrcaFlex starts the simulation. To handle this OrcaFlex uses ramping during the build-up period to smooth the transition from the static state to the position and motion given in the time history.

4. Primary time history is always measured relative to global axes, and superimposed time history relative to primary axes. The vessel type conventions do not have any effect on time history data.

## Cross-References
- [[Vesseldata,Calculationdata.md|Vessel data: Calculation data]] — primary motion and superimposed motion calculation settings (anchors `#VesselDataPrimaryMotion`, `#VesselDataSuperimposedMotion`)
- [[Timehistorydata.md|Time history data]] — detailed specification of time history data; datum point definition (anchor `#VesselTimeHistoryDatumPoint`)
- [[Coordinatesystems.md|Coordinate systems]] — global axes definition
- [[Vesseltheory,Framesofreference.md|Vessel theory: Frames of reference]] — primary frame axes (anchor `#P`)
- [[Vesseltheory,Vesselrotations.md|Vessel theory: Vessel rotations]] — order of application of rotations (anchor `#ApplicationofVesselRotations`)
- [[Dynamicanalysis.md|Dynamic analysis]] — simulation, build-up period, ramping (anchor `#SimulationStages`)
- [[Environment,Wavedata.md|Environment: Wave data]] — wave data specification
- [[Environment,Datafortimehistorywaves.md|Environment: Data for time history waves]] — specifying waves by time history
- [[Vesseltypes,Conventions.md|Vessel types: Conventions]] — vessel type conventions (no effect on time history)
