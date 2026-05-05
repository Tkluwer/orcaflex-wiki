---
title: "Transferring parent model state for restart analyses"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Transferringparentmodelstateforrestartanalyses.htm"
toc_path: "Modelling, data and results"
source_hash: "971c1dfddf6022b9b4da43f5b9e40a55ff5f4d1f.html"
topics: [restart-analysis, state-transfer, friction, hysteresis, convolution-integral, external-functions, VIV, winches]
entities_referenced: ["Line", "Vessel", "6D Buoy", "Winch", "Constraint", "Shape"]
concepts_referenced: ["restart-analysis", "state-transfer", "friction-target-positions", "hysteresis", "convolution-integral", "added-mass", "damping", "external-functions", "VIV", "static-position"]
related_pages: ["Restartanalyses.md", "Frictiontheory.htm", "Linetheory,Seabedtangentialresistance.htm", "Linetheory,Buriedlines.htm"]
last_ingested: "2026-05-05"
---
# Transferring parent model state for restart analyses

## Summary
This page details the policies OrcaFlex uses when transferring state from a parent model to a restart (child) analysis, covering cases where data has been changed between parent and child. It specifies how each aspect of model state is handled -- friction, line seabed sections, covered sections, winches, hysteresis for stiffnesses, frequency-dependent added mass/damping convolution integrals, static position wave calculation, VIV drag coefficients, and external function state.

## Key Content

### Overview
If no data changes have been made between a restart analysis and its parent model, all the state from the parent model is transferred, and the restart picks up exactly where the parent left off (like extending). Examples of transferred state include: friction target positions, hysteretic bending history, vessel added mass and damping convolution integrals, etc.

If data changes have been made, OrcaFlex will still attempt to transfer relevant state. Depending on the nature of the change, it will:
1. Import as much state as possible and continue.
2. Neglect the relevant history and restart that particular aspect from scratch.
3. Block the analysis from proceeding further.

**Note:** "Data changes" includes data whose values have been modified AND data whose values have not been modified but have been marked as changed using the popup menu.

### Friction
**Line seabed friction in static restart:** Treatment depends on the line statics seabed friction policy.

**Line seabed friction in dynamic restart:** Friction target positions are loaded from the parent simulation.

**Other friction models (shape friction, line contact friction, supports friction):** If the appropriate friction coefficient is non-zero, OrcaFlex attempts to load friction target positions from the parent simulation. Failing this, it initialises target positions equal to contact positions at the start of the restart.

So long as key data are not changed, friction target positions can be loaded from the parent simulation. Circumstances preventing transfer include:
1. One or both contacting objects were not present in the parent simulation.
2. The number of 6D buoy penetrators has changed (defined by wire frame vertices).
3. For line contact relationships: at each penetrating node, friction target positions transfer only if the number of penetrators in the restart matches the parent.
4. For line support friction: target positions transfer only if the number of supports and cylinders on each support matches the parent.

### Line Seabed Sections
The only seabed section data with inheritable restart state are the lateral and axial tangential resistance profiles.

### Line Covered Sections
The restart policy for line covered sections is explained in the associated buried lines theory topic.

### Winches
Winches operate in length-controlled or tension-controlled modes. In a restart, state transferred depends on the mode specified in the restart:
1. If **length-controlled** in the restart: winch length is transferred from parent.
2. If **tension-controlled** in the restart: winch tension is transferred from parent.

In a static restart, if the winch control value data is modified, state is not transferred and the specified value is used instead.

### Hysteresis for Line and Constraint Stiffnesses
Hysteresis model state is transferred from parent to restart whenever the stiffness data is unchanged. If stiffness data is changed, state is not transferred and the hysteresis model is restarted as in an initial analysis.

For the depressurised static model for line bending: this model is always applied during static analysis (both initial and restarted). If you do not want this over a restart (e.g., only want it in the initial static analysis), change to the pressurised static model in the restart and hysteresis model state will be transferred.

### Frequency Dependent Added Mass and Damping
The convolution integral used for frequency dependent added mass and damping loads uses the history of vessel velocity. This velocity history is transferred to the restart provided that:
- Statics is disabled for the restart.
- No data that impacts the convolution integral evaluation has been changed.

Data whose change invalidates the velocity history:
1. Simulation time step.
2. The vessel type or draught specified in the vessel data.
3. The vessel type and draught specified when defining interacting bodies for a multibody group.
4. The added mass and damping data time step, cutoff time, or cutoff tolerance.

If any of this data is changed in the restart, the convolution integral is re-initialised with an empty velocity history.

### Static Position Wave Calculation Method and Sea State RAOs
For objects using the **static position (interpolated) wave calculation method**, the object's static position determines wave kinematics. In a dynamic restart (statics disabled), the static position is transferred from the parent simulation and used in the restart.

Similarly, for sea state RAOs interpolated on direction and period only (2D interpolation), the static position is transferred if no invalidating data changes have been made.

**Data changes that invalidate transferring static position include changes to:**
1. Object position or orientation
2. Disturbance vessel
3. Lumped buoy centroid position
4. Stack buoy cylinder geometry
5. Wing position

### Frequency Domain VIV
When the line statics VIV method is set to SHEAR7 or VIVA, drag coefficients are calculated by the VIV program during the static analysis and used during subsequent dynamics. Drag coefficients will be re-calculated in a restart analysis if and only if statics is enabled in the restart analysis.

### External Functions
Many external functions are defined from the instantaneous simulation state, so there is no state to transfer. However, some external functions depend on historical state -- those that respond to the `eaStoreStateCreate` action (native external functions) or implement the `StoreState` method (Python external functions).

For a dynamic restart (statics disabled), the external function state will usually be transferred from the parent simulation and passed to the external function in the restart. The state will **not** be transferred if any of the external function data (source, script, file name, function name, or initial value) has changed.

## Cross-References
- [[Restartanalyses.md]] -- Main restart analyses documentation
- Links to pages not yet ingested: Frictiontheory.htm; Linetheory,Seabedtangentialresistance.htm; Linetheory,Buriedlines.htm; Linedata,Statics.htm; Shapetheory.htm; Linecontact,Modelling.htm; Supports,Modelling.htm; Frictioncoefficientsdata.htm; Linedata,Seabed.htm; Winches,Control.htm; Linetypes,Structuredata.htm; Vesseltheory,Impulseresponseandconvolution.htm; Generaldata,Analysis.htm; Environment,Wavecalculation.htm; Vesseltypes,SeastatedisturbanceRAOs.htm; Externalfunctions.htm; Variationmodels.htm; Vesseldata.htm; Vesseltypes,Multibodydata.htm; Vesseltypes,Stiffness,addedmassanddamping.htm
