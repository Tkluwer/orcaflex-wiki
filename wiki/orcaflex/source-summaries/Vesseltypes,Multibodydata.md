---
title: "Vessel types: Multibody data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,Multibodydata.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "4e7bcccd05e2391b33b7442d3c597c3a109f7619.html"
topics: [vessel types, multibody, hydrodynamic interaction, multibody groups, stiffness, added mass, damping, sea state disturbance, diffraction analysis]
entities_referenced: [Vessel, VesselType, Line, Link, Winch, 3DBuoy, 6DBuoy]
concepts_referenced: [multibody groups, hydrodynamic interaction, added mass and damping matrices, multibody stiffness, sea state disturbance, Froude scaling, frequency-dependent matrices, interacting bodies, block matrices]
related_pages: [Vesseltypes.md, Vesseltypes,RAOs.md, Vesseltypes,WavedriftandsumfrequencyQTFs.md, Vesseltypes,Stiffness,addedmassanddamping.md, Vesseltypes,SeastatedisturbanceRAOs.md, Vesseldata,Calculationdata.md, Vessels.md, Lines.md, Links.md, Winches.md, Vesseldata.md, Importinghydrodynamicdata.md, Importinghydrodynamicdata,OrcaWave.md, Importinghydrodynamicdata,WAMIT.md]
last_ingested: "2026-05-05"
---
# Vessel types: Multibody data

## Summary
This page describes how to model hydrodynamic interactions between vessels using multibody groups. It covers the concept of multibody groups, which vessel type data are affected (displacement RAOs, load RAOs, QTFs, stiffness, added mass and damping), and the setup procedure. The added mass and damping data for multibody groups are block matrices ($6N{\times}6N$) representing interactions between pairs of vessels. Separate sections cover multibody stiffness data, added mass and damping data with frequency-dependence, and sea state disturbance modelling for multibody groups.

## Key Content

### Introduction
The fluid loads on a vessel can be significantly affected by the presence of nearby vessels. For the hydrostatic and potential theory loads (1st and 2nd order wave loads, stiffness, added mass and damping) these vessel interaction effects can be calculated by diffraction/radiation programs. The resulting data can be imported into OrcaFlex.

A set of hydrodynamically interacting vessels is called a **multibody group**. Each multibody group is given a user-specified group name. You can define more than one multibody group if needed. You can have other vessels in the model that are not part of any group.

**Note:** A multibody group is only needed if you want to include the interaction effects on the **fluid** forces. Interaction forces due to lines, links or winches connected between two vessels are always included, whether the vessels are in a multibody group or not.

**Warning:** Although you can include manoeuvring load on vessels in a multibody group, the manoeuvring load will not take into account the motion of the other vessels in the group. The added mass matrix coefficients used will be those of that vessel's diagonal block in the multibody group's longest period added mass matrix. This could give quite poor modelling of the manoeuvring effects.

### Data for multibody groups
The data affected by being in a multibody group are the displacement RAOs, 1st order wave load RAOs, 2nd order QTFs, sea state disturbance RAOs and the stiffness, added mass and damping matrices. The group is defined by specifying that the vessel type/draughts of the vessels involved are in a multibody group.

For all except the added mass and damping effects, there are no extra vessel type data involved -- the interaction effects must be included by specifying the data that include the effects of the other vessel(s). Normally these data can be imported from the results of a multibody diffraction analysis.

**Warnings for QTF data in multibody groups:**

- OrcaFlex assumes that the QTFs in use by vessels in a multibody group include second order loads on each vessel due to the motion of the other vessels. To permit OrcaFlex to use the QTF data properly, the relative positions and headings in OrcaFlex of the vessels must match the relative positions and headings from the original diffraction analysis.
- The calculations that OrcaFlex makes to avoid double-counting of common second order loads also make this assumption, so the relative positions and headings after static analysis should match those from the original diffraction analysis.

For the stiffness, added mass and damping effects, the vessel interaction effects require new data because the added mass and damping matrices must be specified for all pairs of vessels in the group, not just matrices for each vessel.

#### Sea state disturbance data for multibody groups
The combined sea state disturbance of all vessels in a multibody group can be modelled by giving sea state disturbance RAO data for any of the vessel types in the group. This vessel can then be used as the disturbance vessel for any chosen disturbed objects, and those objects will experience the disturbance effects of the whole group.

**Note on position interpolation:** If you want to use interpolation on position, direction and period (5D), you need to arrange that the disturbance RAOs are specified at positions that form a complete grid with respect to the vessel axes of the vessel type.

If you import sea state RAO data (e.g. from OrcaWave or WAMIT multibody analysis), OrcaFlex will automatically set up sea state disturbance RAOs for each of the vessel types in the group.

#### Other constraints for multibody groups

1. Froude scaling cannot be used with a vessel in a multibody group. The vessel length must either be ~ or be equal to the vessel type length.
2. All vessels in a multibody group must use the same include setting for added mass and damping: they must either all *include* or all *exclude*.
3. All vessel type/draughts in a multibody group must use the same **waves are referred to** convention.

### Setting up a multibody group

1. On the vessel types data form, set up one vessel type/draught for each vessel in the group.
2. Click the **multibody data** button to open the multibody groups data form.
3. Specify the **number** of multibody groups and a suitable **name** for each group.
4. On the **interacting bodies** page, specify the **number** and **names** of the interacting bodies, which **vessel types**/**draughts** each body corresponds to, and the stiffness, added mass and damping reference origin for each one.
5. The **stiffness** page specifies the hydrostatic stiffness data for each body. The **added mass and damping** page specifies the added mass and damping matrices for the group. Normally almost all of these data can be imported. Exceptions are the reference origin datum positions (in some cases) and the added mass and damping cutoff time and cutoff tolerance.
6. You need one (and only one) vessel object in your model that uses each vessel type/draught included in the group.

**Note:** The vessel type and draught combinations specified as the interacting bodies must be distinct. To model interaction effects between two identical vessels with the same draught, create a copy of that draught.

### Multibody stiffness data
The buoyancy and hydrostatic stiffness data for each body in a multibody group are exactly the same as for a vessel type that is not in a multibody group: reference origin datum position and stiffness method (displacement or sectional).

**Note:** Vessel interaction effects can only influence the hydrostatic fluid loads on vessels if the multibody group is in an enclosed volume of water. Since OrcaFlex assumes that the vessels are in water whose surface area is far larger than the waterplane areas of the vessels, no such effects arise. Vessel interaction effects are not included in the stiffness data for a multibody group.

### Multibody added mass and damping data
The added mass and damping data for a multibody group differ from a single vessel in the following ways:

1. The data are frequency-dependent -- the constant added mass and damping method is not available for a multibody group.
2. The time step, cutoff time, cutoff tolerance and the periods or frequencies setting are shared by all the vessel type/draughts in the group.
3. The added mass and damping matrices are $6N{\times}6N$ matrices, where $N$ is the number of bodies in the group. Each matrix is an $N{\times} N$ block matrix, where the $r,c$ block $M_{rc}$ is a $6\times6$ matrix that specifies the effect of motion of the $c$<sup>th</sup> body on the fluid load on the $r$<sup>th</sup> body. You specify the data by first selecting the **row** and **column** vessel types, and then specifying the components of that block.

## Cross-References
- [[Vesseltypes.md]] -- vessel types data form
- [[Vesseltypes,RAOs.md]] -- displacement and load RAOs
- [[Vesseltypes,WavedriftandsumfrequencyQTFs.md]] -- QTF data
- [[Vesseltypes,Stiffness,addedmassanddamping.md]] -- single-vessel stiffness and added mass/damping
- [[Vesseltypes,SeastatedisturbanceRAOs.md]] -- sea state disturbance RAOs
- [[Vesseldata,Calculationdata.md]] -- included effects and primary motion
- [[Vessels.md]] -- vessel objects
- [[Lines.md]] -- line connections between vessels
- [[Links.md]] -- link connections
- [[Winches.md]] -- winch connections
- [[Vesseldata.md]] -- vessel length (Froude scaling)
- [[Importinghydrodynamicdata.md]] -- importing diffraction data
- [[Importinghydrodynamicdata,OrcaWave.md]] -- OrcaWave import
- [[Importinghydrodynamicdata,WAMIT.md]] -- WAMIT import
