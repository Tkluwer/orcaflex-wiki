---
title: "Restart analyses"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Restartanalyses.htm"
toc_path: "Modelling, data and results"
source_hash: "1a2b2e04ca6676c543a5ef2f99aebf731de78063.html"
topics: [restart-analysis, change-tracking, parent-model, child-model, state-transfer, static-restart, dynamic-restart, batch-processing, replays]
entities_referenced: ["Vessel", "3D Buoy", "6D Buoy", "Line", "Constraint", "Turbine"]
concepts_referenced: ["restart-analysis", "variation-model", "change-tracking", "parent-model", "state-transfer", "friction-history", "hysteresis", "simulation-file"]
related_pages: ["Variationmodels.md", "Transferringparentmodelstateforrestartanalyses.md", "Generaldata,Analysis.md", "Dynamicanalysis,Frequencydomainsolution.md"]
last_ingested: "2026-05-05"
---
# Restart analyses

## Summary
This page comprehensively documents OrcaFlex restart analyses -- a model type that loads the state from a parent simulation file, applies data changes, and continues the analysis. It explains the distinction from standard and variation models, covers creating restart chains, provides detailed walkthrough examples with YAML data, documents use cases (batch processing, difficult statics convergence, friction history buildup), covers object connection changes during restarts, results/replay collation across restart chains, and lists all blocked features and data changes.

## Key Content

### Overview
Restart analyses, along with standard and variation models, are one of three types of OrcaFlex model. A restart analysis:
- Tracks changes against a specified parent model (like variation models).
- Loads the parent simulation file and inherits as much state as possible (positions, velocities, etc.).
- Attempts to pick up where the parent analysis left off.
- Allows changes to model data before restarting (unlike simply extending an existing simulation).

This capability makes restart analyses powerful: in principle, every property of the model could be changed, including friction coefficients, object positions, and masses. Objects can even be created and deleted.

A restart analysis can comprise static analysis, dynamic analysis, or both, and can inherit state from either static state analyses or time domain dynamic analyses. Chains of restarts can be constructed, with each link inheriting from its predecessor, using the parent/child model terminology.

**Note:** Frequency domain restarts are fully supported provided they occur immediately following a valid static analysis. This static analysis can either take place in the restart itself or be loaded from a parent static state .sim file. However, parent models can never themselves be frequency domain analyses, and no further restarts can take place further down the chain once a frequency domain analysis has been performed.

### Creating Restart Analyses
Restart analyses are created by selecting **new restart analysis** on the file menu and choosing the parent model. Whilst the restart inherits from the parent .sim file, the parent model shown at the top of the general data form is always an OrcaFlex data file (.dat or .yml). The reason is twofold: (1) the parent .sim file may not exist when building the restart model; (2) specifying a .sim file causes ambiguity because both .dat and .yml files with the same name could coexist.

**Warning:** We generally advise that child and parent models of a restart analysis should be run in the **same version** of OrcaFlex. Newer versions may behave differently due to bug fixes or code changes. The best practice is to run both parent and child models in the latest available version.

### Uses of Restart Analysis
1. **Batch processing with common statics**: If a suite of models shares the same static configuration and statics is slow, run statics once in a parent model, then multiple dynamic-only children restart from that (no data changes needed).
2. **Difficult statics convergence**: A series of static restart analyses can resolve convergence problems. E.g., apply vessel offset in a series of static restarts, then introduce current in the final static restart.
3. **Friction history buildup**: A series of successive static analyses, each perturbing the previous one slightly (slowly changing current, or dragging a line end), gradually building to the final static equilibrium with accurate frictional forces.
4. **Other history-dependent load models**: Hysteretic line stiffness (axial, bending, torsional), hysteretic constraint stiffness, nonlinear soil model, etc.

### Simple Example
Two data files illustrate the restart mechanism:

`parent.yml`: Creates a standard model with a 3D buoy named "Blob" at (0,0,100) m above the global origin, statics disabled, 2s simulation.

`restart.yml`: Contains `RestartingFrom: parent.yml`, then changes `InitialX` to 50.

Effect: When the restart runs, "Blob" inherits its position and velocity from the end of parent.sim, is then translated by 50 m along the global X-axis, and continues falling. Its Z coordinate and vertical velocity remain as inherited from the parent.

If `InitialZ` were set instead, the new Z coordinate would be applied at restart start (but vertical velocity unchanged).

**Manually marking data as changed:** To restore "Blob" to Z=100 (same value as parent), setting `InitialZ: 100` would not mark it as changed (since it matches the parent). To force it to be respected, manually mark it as changed using the popup menu. The YAML then shows `InitialZ*: 100` where `*` indicates manually marked as changed.

### Analysis Data
Several analysis page data items have special meaning in restart analyses: **start time**, **first stage**, **ramp start time**, and **ramp finish time**. Setting each to ~ has special meaning for restarts, establishing continuity between child and parent. Bespoke values can override this behaviour.

The **restart from time** defaults to '~', meaning restart from the end of the parent analysis. Other values can be specified to perform mid-simulation restarts, provided the parent model records restart state at the specified time.

### Validity of Restart Analyses
While almost all changes can be tracked, not all are permitted for actually performing a restart calculation.

#### Blocked Features
1. Restarting from a frequency domain parent analysis.
2. Frequency domain restarts from a parent dynamic analysis without an intervening statics analysis.

#### Blocked Data Changes
1. Units
2. Nonlinear soil model data
3. Line length, sections, and segmentation
4. Line initial end arc lengths
5. Line inclusion of torsion
6. Line attachment data
7. Changing line representation from analytic catenary to finite element
8. Line time domain VIV model data
9. Vessel primary motion is treated as and dividing period
10. Turbine blade count
11. Turbine blade length and segmentation
12. Changing turbine UA model between Gonzalez and Minnema Pierce
13. Turbine rotation sense
14. Turbine blade DOFs solved in

**Important:** The parent simulation file (.sim) must be commensurate with the parent data file and must contain recorded restart state before the child restart analysis occurs. OrcaFlex performs some checks, but ultimate responsibility lies with the user. In batch processing, OrcaFlex automatically detects dependency order and ensures parents are analysed before children.

### Object Connections
During a restart, an object's connection can be changed -- e.g., from **free** to **fixed**, or connected to another object. Object position/orientation change tracking uses a **bespoke policy** when the connection changes: differences are tracked by comparing current coordinates to the original position relative to the global origin, but expressed with respect to the axes of the current parent object. This is necessary because the meaning of position/orientation data changes when the connection changes.

#### Restart Procedure for Each Object
1. Check if object was in the parent model. If so, recover as much simulation state as possible (position, orientation, velocity, acceleration).
2. If connection has changed, connect to the new parent at the position/orientation loaded from the parent simulation file. If now **free**, velocity/acceleration remain inherited; otherwise, they change to be consistent with the new parent's motion.
3. Re-apply any coordinate data items marked as changed, overriding inherited values. Velocities and accelerations are not changed from their earlier values.

**Warning:** Step 2 may result in an instantaneous velocity change if the connection changes to anything other than **free**. This change is unphysical because it violates conservation of energy and momentum.

**Terminology note:** The words *parent* and *child* are used in two separate contexts: (a) restart analysis vs. parent model from which it restarts, and (b) object connections within a single model (child connected to parent). The connection terminology applies to objects within a single model.

#### Connection Change Example
In `parent.yml`, a 6D buoy is connected 30 m above a prescribed-motion vessel that translates along X to (100,0,0). In `restart.yml`, the buoy's connection is changed to **fixed** and its InitialZ is set to -30 (marked as changed).

The restart: (step 1) buoy placed at parent end position (100,0,30) with velocity (5,0,0); (step 2) **fixed** connection reasserted -- position unchanged at (100,0,30), but velocity zeroised; (step 3) InitialZ changed to -30, giving final position (100,0,-30), velocity (0,0,0). The vessel continues its prescribed motion, having effectively jettisoned the buoy. The momentum accumulated by the buoy in the parent simulation is completely lost.

### Transferring Parent Model State
If no data changes have been made, all parent state is transferred and the restart picks up exactly where the parent left off (like extending). If data changes have been made, OrcaFlex still attempts to transfer relevant state. The policy (import as much as possible, neglect and restart from scratch, or block) depends on the particular aspect and the nature of the data change.

### Results for Restart Chains
Results for the chain of restart analyses can be collated and presented in a single graph or table. When selecting results, check the **include restart parent models** option and select which parent models to include. Only models further up the chain can be selected; typically you load the simulation file of the final child restart model.

When collating results, OrcaFlex uses whatever simulation time values are defined. If times are disjoint or overlapping, results may look garbled. Arrange times to be at least monotone increasing, preferably contiguous.

For static restarts, simulation times can serve as labels (e.g., 0s, 1s, 2s) to view progression of results through the chain.

### Replays for Restart Chains
Replays for restart chains can be shown by selecting the restarts replay type and specifying which parent models to include and the simulation time period. As with results, choosing simulation times carefully is important. Replays of static restarts are supported.

## Cross-References
- [[Transferringparentmodelstateforrestartanalyses.md]] -- Detailed state transfer policies
- [[Variationmodels.md]] -- Variation models (not yet ingested)
- [[Generaldata,Analysis.md]] -- Analysis data and options (not yet ingested)
- [[Dynamicanalysis,Frequencydomainsolution.md]] -- Frequency domain solution details (not yet ingested)
- Links to pages not yet ingested: Generaldata,Restartstate.htm; Generaldata.htm; Calculationmenu.htm; Filemenu.htm; Frictiontheory.htm; Linetypes,Structuredata.htm; Automation,Batchprocessing.htm; Results,Producingresults.htm; Replays.htm; Modelstates.htm; Linedata,Structure.htm; Linedata,Feeding.htm; Linedata,Attachments.htm; Vesseldata,Calculationdata.htm; Turbinedata,Blades.htm; Turbinedata,BEMandUA.htm; Preferences.htm; Environment,Seabeddata.htm
