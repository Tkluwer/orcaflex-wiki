---
title: "Vessel types: Conventions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,Conventions.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "350f4929eb31d7101797fd72700aea46676475c1.html"
topics: [vessel types, conventions, RAO conventions, QTF conventions, phase conventions, symmetry, coordinate systems, diffraction analysis]
entities_referenced: [VesselType]
concepts_referenced: [RAO conventions, translational RAOs, rotational RAOs, wave amplitude, wave steepness, maximum wave slope, phase leads/lags, symmetry planes, circular symmetry, QTF data source conventions, vessel rotations, frames of reference]
related_pages: [Vesseltypes.md, Vesseltypes,RAOs.md, Vesseltypes,WavedriftandsumfrequencyQTFs.md, Vesseltypes,Stiffness,addedmassanddamping.md, Vesseltypes,Otherdamping.md, Vesseltypes,SeastatedisturbanceRAOs.md, Vesseltypes,RAOdatachecklist.md, Vesseltypes,CheckingRAOs.md, Vesseltheory,RAOsandphases.md, Vesseltheory,Vesselrotations.md, Importinghydrodynamicdata.md, Importinghydrodynamicdata,WAMIT.md]
last_ingested: "2026-05-05"
---
# Vessel types: Conventions

## Summary
This page describes the conventions page on the vessel types data form, which defines the meaning of RAO, QTF, and stiffness/added mass/damping data. It covers translational RAO conventions (always non-dimensional for displacement, force/amplitude for loads), rotational RAO conventions (three options: per unit wave amplitude, per unit maximum wave slope, per unit wave steepness), phase conventions (leads/lags, degrees/radians, reference point on wave), direction conventions, symmetry options, and QTF data source conventions for frames of reference and rotation order.

## Key Content

The conventions page contains settings that define the meaning of the RAO, QTF, and (in the case of the direction conventions) stiffness, added mass and damping data. This enables you to enter these data directly from many other programs without having to convert the values between different sets of conventions.

**Warnings:**

- In general, the conventions apply to **all** displacement RAO, load RAO and QTF data. You cannot mix data with differing conventions in the same model (but see rotational RAOs below).
- The QTF data source conventions are only used to describe the diffraction analysis QTF calculations to OrcaFlex -- they are **not** used in application of any other vessel data.

### Main issues with RAO conventions
Although RAOs are simple enough in principle, a number of complications make them notoriously error-prone and difficult to check in practice. The main issues are:

1. Different coordinate systems.
2. Different definitions of phase angle and rotational RAOs.
3. Use of vessel symmetry, e.g. to obtain motions in seas from the port side given data for seas from the starboard side.

### Translational RAO conventions
Translational displacement RAOs are always non-dimensional (e.g. metres/metre or feet/foot). Translational load RAOs are always given as force per unit wave amplitude (e.g. kN/m).

### Rotational RAO conventions
Roll, pitch and yaw displacement RAOs may use one of the following three conventions:

1. As rotation angles per unit **wave amplitude**. The values are dimensional, e.g. in degrees/metre, radians/foot etc.
2. As rotation angles per unit **maximum wave slope**. Maximum wave slope is the true maximum slope of the wave surface, which is $\pi h/l$ radians ($=180\,h/l$ degrees) for wave height $h$ and wave length $l$. The values are non-dimensional.
3. As rotation angles per unit **wave steepness**. Wave steepness is defined by steepness $=h/l$ radians ($= \frac{180}{\pi}\,h/l$ degrees). The values are non-dimensional, but numerically larger (by a factor of $\pi$) than those using the maximum wave slope convention.

In each case, the angles of rotation may be given in either **degrees** or **radians**. For the two non-dimensional cases, the units (degrees or radians) of the max wave slope or wave steepness must be the same as those for the angles of rotation. The actual numerical values for these non-dimensional RAOs are the same regardless of whether the unit selected is degrees or radians.

Rotational load RAOs must be given as moment per unit length (e.g. kN.m/m), and rotational QTFs as moment per unit length squared (e.g. kN.m/m<sup>2</sup>). Therefore, the degrees/radians switch and the unit amplitude / steepness / maximum slope switch do **not** apply to load RAOs.

**Warning:** If rotational displacement RAOs are given relative to wave slope or steepness, then OrcaFlex (internally) converts them to be relative to wave amplitude using the **deep water** wavelength, **not** the wavelength for the water depth specified in the model.

### Waves are referred to by
The RAO and QTF data can be specified by period in seconds, by angular frequency in radians/second or by frequency in hertz.

### RAO & QTF phases
The RAO & QTF phase convention is specified by three data items:

1. Phases are either **leads** or **lags**.
2. Phases are in either **degrees** or **radians**.
3. The phase defines the time at which the maximum positive value of the motion occurs. This is relative to the time at which the wave **crest**, **trough**, **zero up-crossing** or **zero down-crossing** passes the phase origin.

**Note:** These phase conventions do not apply to Newman approximation wave drift QTFs, since they are entered without any phase information. But the phase conventions do apply to full difference frequency and sum frequency QTFs.

### Directions
You must specify the directions that correspond to positive motion or load in the RAO and QTF data, and in the stiffness, damping and added mass matrices. The most common convention is a right-handed system with Z upwards and clockwise rotations being positive.

### Symmetry
You can specify symmetry of the vessel type. OrcaFlex will then use the RAO and QTF tables for wave directions on one side of the symmetry plane to derive tables for the reflected directions. Other damping is also treated differently depending on whether circular or non-circular symmetry is selected.

The symmetry can be set to:

1. **None:** The vessel type has no symmetry. Directions must cover all wave directions.
2. **xz plane** (or **yz plane**): the specified plane through the RAO origin is a plane of symmetry. OrcaFlex derives tables for the reflected direction.
3. **xz and yz planes:** Both planes through the RAO origin are planes of symmetry. OrcaFlex derives tables for the reflected directions in the other 3 quadrants.
4. **Circular:** The vessel has circular symmetry about the RAO origin. RAO/QTF tables can only be given for one wave direction.

**Warning:** If you specify some planes of symmetry then all the RAO origins, QTF origins and phase origins **must** be on all the planes of symmetry. Or if you specify circular symmetry then all origins **must** be on the vertical axis of symmetry.

**Note:** These symmetry conventions do not apply to sea state RAOs. Sea state RAOs are defined at points located outside the vessel hull, in open water. The vessel hull symmetry properties are therefore not relevant to these data.

### QTF data source conventions
The precise calculation of a common second order load may be affected by the QTF data source conventions, so these conventions must be set to match those of the diffraction program that was used to calculate the QTFs.

**Rotation conventions:** Given that displacement RAO data are available, correctly applying rotational motion from these data requires OrcaFlex to know the order of successive rotations and the axes about which they should be applied. OrcaFlex will set the rotation conventions automatically upon import of displacement RAO data from a WAMIT input file.

**Reference frame:** The QTF data might refer to any of the frames of reference available to the diffraction analysis. Typically, these are:

1. A fixed global reference frame
2. An instantaneous frame that follows the assumed translation of the vessel, but does *not* rotate.
3. An instantaneous frame that follows both the assumed translation *and* rotation of the vessel.

OrcaFlex caters only for the first two cases (the usual ones), in which the QTF data are output using a non-rotating frame. You must specify either the **earth** (fixed global) or the **body** (instantaneous translation) frame of reference.

## Cross-References
- [[Vesseltypes.md]] -- vessel types data form
- [[Vesseltypes,RAOs.md]] -- RAO data and phase origin
- [[Vesseltypes,WavedriftandsumfrequencyQTFs.md]] -- QTF data
- [[Vesseltypes,Stiffness,addedmassanddamping.md]] -- stiffness, added mass and damping data
- [[Vesseltypes,Otherdamping.md]] -- other damping affected by symmetry
- [[Vesseltypes,SeastatedisturbanceRAOs.md]] -- sea state RAOs excluded from symmetry
- [[Vesseltypes,RAOdatachecklist.md]] -- finding out conventions
- [[Vesseltypes,CheckingRAOs.md]] -- checking conventions are set correctly
- [[Vesseltheory,RAOsandphases.md]] -- displacement and wave load RAO forms
- [[Vesseltheory,Vesselrotations.md]] -- order and axes of successive rotations
- [[Importinghydrodynamicdata.md]] -- importing data from diffraction programs
- [[Importinghydrodynamicdata,WAMIT.md]] -- WAMIT import and rotation conventions
