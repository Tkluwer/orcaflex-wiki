---
name: orcfxapi-reference
description: OrcFxAPI v11.6.1 Python API — class hierarchy, method signatures, enums, result extraction patterns, and common workflows for OrcaFlex offshore marine simulation
orcfxapi_version: 11.6.1
codebase_snapshot: 2026-04-07
---

# OrcFxAPI Python Reference (v11.6.1)

Use this skill whenever the user works with OrcaFlex or OrcFxAPI. Triggers: OrcaFlex, OrcFxAPI, `.dat`/`.sim` files, line/riser/mooring analysis, batch simulation scripting, result extraction, or Python automation of offshore marine simulations.

## Class Hierarchy

```
DataObject                      # Base: GetData/SetData, DataNameValid, dataChange
├── OrcaFlexObject              # + TimeHistory, StaticResult, LinkedStatistics, vars/varDetails
│   ├── OrcaFlexRangeGraphObject  # + RangeGraph, RangeGraphXaxis
│   │   ├── OrcaFlexLineObject    # + NodeArclengths, lineTypeAt, NearestNodeArclength
│   │   └── OrcaFlexTurbineObject # + BladeNodeArclengths
│   ├── OrcaFlexVesselObject      # + SaveDisplacementRAOsSpreadsheet, PanelPressureTimeHistory
│   ├── OrcaFlex6DBuoyObject      # + SaveSupportGeometryTable
│   └── OrcaFlexWizardObject      # + InvokeWizard (LineType, BendingStiffness)
├── FatigueAnalysis             # Standalone: Load, Save, Calculate, overallDamage
├── Diffraction                 # Standalone: LoadData, Calculate, RAOs, QTFs
Model (_modelBase)              # Top-level: file I/O, simulation, object management
```

## Model Class

```python
import OrcFxAPI

# Constructor — auto-detects .dat vs .sim
model = OrcFxAPI.Model()                            # Empty model
model = OrcFxAPI.Model(filename)                    # Load .dat or .sim
model = OrcFxAPI.Model(filename, threadCount=4)     # With thread control

# File I/O
model.LoadData(filename)                            # Load .dat file
model.SaveData(filename)                            # Save .dat file
model.LoadSimulation(filename)                      # Load .sim file (with results)
model.SaveSimulation(filename)                      # Save .sim file

# Simulation
model.CalculateStatics()                            # Run static analysis
model.RunSimulation()                               # Run dynamics (auto-runs statics if needed)
model.RunSimulation(enableAutoSave=True, autoSaveIntervalMinutes=10, autoSaveFileName="auto.sim")
model.ExtendSimulation(time)                        # Extend by time seconds
model.PauseSimulation()                             # Pause running simulation
model.ProcessBatchScript(filename)                  # Execute batch script

# Object management
obj = model.CreateObject(OrcFxAPI.ObjectType.Constraint, name="MyConstraint")
model.DestroyObject(obj)                            # or DestroyObject("MyConstraint")
model.CreateClones(objects, model=None)             # Clone objects, optionally to another model
model.DeleteUnusedTypes()
model.DeleteUnusedVariableDataSources()
model.Reset()                                       # Reset to pre-statics state
model.Clear()                                       # Clear entire model

# Object access
obj = model["ObjectName"]                           # Get object by name (KeyError if not found)
"ObjectName" in model                               # Check if object exists
for name in model:                                  # Iterate object names
    obj = model[name]
len(model)                                          # Number of objects
model.objects                                       # Tuple of all OrcaFlexObject instances

# Model state
model.state                                         # ModelState enum
model.simulationComplete                            # bool
model.canResumeSimulation                           # bool
model.isTimeDomainDynamics                          # bool
model.isFrequencyDomainDynamics                     # bool
model.simulationStartTime                           # float
model.simulationStopTime                            # float
model.simulationTimeToGo                            # float
model.warnings                                      # Tuple[str, ...]
model.threadCount                                   # get/set int

# Sample times
model.SampleTimes(period=None)                      # numpy array of sample times
model.SampleCount(period=None)                      # int

# Variation/restart models
model.NewVariationModel(parentFileName)
model.NewRestartAnalysis(parentFileName)

# Reports
model.SaveSummaryResults(filename, abbreviated=True)
model.SaveConnectionsReport(filename)

# Special attributes
model.general                                       # OrcaFlexObject for General data
model.environment                                   # OrcaFlexObject for Environment data
```

## DataObject (Base Class)

All OrcaFlex objects inherit from DataObject. Data access uses OrcaFlex data names (same as GUI).

```python
# Attribute-style access (most common)
value = obj.SomeDataName                            # Auto-detects type (float/int/str/bool)
obj.SomeDataName = new_value                        # Set value

# Indexed data (arrays/tables in OrcaFlex)
value = obj.SomeIndexedData[i]                      # 0-based indexing (auto-converts to 1-based)
obj.SomeIndexedData[i] = new_value

# Explicit get/set
value = obj.GetData("DataName", index)              # index=-1 for non-indexed data
obj.SetData("DataName", index, value)

# Bulk get/set
values = obj.GetData(["Name1", "Name2"], index)     # Returns list
obj.SetData(["Name1", "Name2"], index, [v1, v2])

# Row management (for tabular data)
count = obj.GetDataRowCount("DataName")
obj.SetDataRowCount("DataName", count)
obj.InsertDataRow("DataName", index)
obj.DeleteDataRow("DataName", index)

# Validation
obj.DataNameValid("DataName")                       # bool — check if data name exists
obj.DataType("DataName")                            # DataType enum

# Context manager for batch data changes (performance optimization)
with obj.dataChange():
    obj.SomeData1 = value1
    obj.SomeData2 = value2
```

## OrcaFlexObject (Result Extraction)

```python
# Time history — single variable
data = obj.TimeHistory("Effective tension", period)         # Returns numpy array
data = obj.TimeHistory("Effective tension", period, objectExtra)

# Time history — multiple variables (uses GetMultipleTimeHistories internally)
data = obj.TimeHistory(["X", "Y", "Z"], period)             # Returns (N, 3) numpy array

# Static result
value = obj.StaticResult("X")                               # Single float
values = obj.StaticResult(["X", "Y", "Z"])                  # numpy array

# Statistics
stats = obj.LinkedStatistics(["Var1", "Var2"], period)      # LinkedStatistics object
stats = obj.TimeSeriesStatistics("VarName", period)         # Dict: Mean, StdDev, Min, Max, etc.
extremes = obj.ExtremeStatistics("VarName", period)          # ExtremeStatistics object
analysis = obj.AnalyseExtrema("VarName", period)             # Dict: Min, Max, IndexOfMin, IndexOfMax

# Frequency domain
fdr = obj.FrequencyDomainResults("VarName", objectExtra)    # Dict: StdDev, Tz, etc.
mpm = obj.FrequencyDomainMPM("VarName", stormDurationHours) # float

# Spectral analysis
sd = obj.SpectralDensity("VarName", period)                 # GraphCurve(X, Y)
rao = obj.SpectralResponseRAO("VarName", objectExtra)       # GraphCurve(X, Y)

# Rainflow
hc = obj.RainflowHalfCycles("VarName", period)              # numpy array
ram = obj.RainflowAssociatedMean("VarName", period)         # Dict: HalfCycleRange, AssociatedMean

# Variable enumeration
var_names = obj.vars()                                       # Tuple of all TimeHistory var names
var_names = obj.vars(OrcFxAPI.ResultType.RangeGraph)         # RangeGraph var names
var_details = obj.varDetails()                               # Tuple of {VarName, VarUnits, FullName}

# Clone and identity
clone = obj.CreateClone(name="NewName")
clone = obj.CreateClone(name="NewName", model=other_model)
obj.name                                                     # str — object name
obj.type                                                     # ObjectType enum
obj.typeName                                                 # str — human-readable type

# Reports
obj.SaveSummaryResults(filename, abbreviated=True)
obj.SaveDetailedPropertiesReport(filename)
```

## Object-Specific Classes

### OrcaFlexLineObject (inherits OrcaFlexRangeGraphObject)
```python
arclengths = line.NodeArclengths               # numpy array of all node arclengths
nearest = line.NearestNodeArclength(target)    # Snap to nearest node
lt = line.lineTypeAt(arclength)                # OrcaFlexObject for line type at arclength
line.SaveLineClashingReport(filename, period)

# Range graph (inherited)
rg = line.RangeGraph("Effective tension", period)  # Dict: X, Min, Max, Mean, StdDev, Upper, Lower
x_axis = line.RangeGraphXaxis("Effective tension")  # numpy array of arclengths
```

### OrcaFlexVesselObject
```python
vessel.SaveDisplacementRAOsSpreadsheet(filename)
vessel.SaveSpectralResponseSpreadsheet(filename)
vessel.SaveAirGapReport(filename, period)
pressure = vessel.PanelPressureTimeHistory(diffraction, resultPanels, period, params)
specs = vessel.AirGapPointsSpecifications       # List of TimeHistorySpecification
```

## Period Specification

```python
# Period types
period = OrcFxAPI.SpecifiedPeriod(FromTime=100.0, ToTime=3600.0)
period = OrcFxAPI.Period(OrcFxAPI.PeriodNum.WholeSimulation)
period = OrcFxAPI.Period(OrcFxAPI.PeriodNum.StaticState)
period = OrcFxAPI.Period(OrcFxAPI.PeriodNum.LatestWave)
period = OrcFxAPI.Period(OrcFxAPI.PeriodNum.BuildUp)     # Stage 0
period = OrcFxAPI.Period(1)                               # Stage 1

# PeriodArg accepts: None (=WholeSimulation), Period, PeriodNum, int, Iterable[float]
# Passing None defaults to WholeSimulation for most methods

# Deprecated constants (still work)
OrcFxAPI.pnWholeSimulation  # = 32003
OrcFxAPI.pnStaticState      # = 32004
```

## ObjectExtra Constructors

```python
# For vessels, constraints, buoys (rigid body position)
oe = OrcFxAPI.oeVessel(x, y, z)             # = oeRigidBody(x, y, z)
oe = OrcFxAPI.oeConstraint(x, y, z)         # = oeRigidBody(x, y, z)
oe = OrcFxAPI.oeBuoy(x, y, z)              # = oeRigidBody(x, y, z)

# For lines
oe = OrcFxAPI.oeLine(LinePoint=LinePoint.ArcLength, ArcLength=50.0)
oe = OrcFxAPI.oeLine(LinePoint=LinePoint.NodeNum, NodeNum=5)
oe = OrcFxAPI.oeLine(LinePoint=LinePoint.EndA)
oe = OrcFxAPI.oeEndA                         # Pre-built constant
oe = OrcFxAPI.oeEndB                         # Pre-built constant
oe = OrcFxAPI.oeTouchdown                    # Pre-built constant
oe = OrcFxAPI.oeArcLength(50.0)             # Shortcut for ArcLength
oe = OrcFxAPI.oeNodeNum(5)                  # Shortcut for NodeNum

# For environment
oe = OrcFxAPI.oeEnvironment(x, y, z)

# RadialPos (for line cross-section results)
oe = OrcFxAPI.oeLine(ArcLength=50.0, RadialPos=OrcFxAPI.RadialPos.Inner)  # Inner, Outer, Mid
oe = OrcFxAPI.oeLine(ArcLength=50.0, RadialPos=0.5)  # float = Specified position

# For turbines
oe = OrcFxAPI.oeTurbine(BladeIndex=1, ArcLength=5.0)
```

## Bulk Result Extraction

```python
# TimeHistorySpecification — for GetMultipleTimeHistories
spec = OrcFxAPI.TimeHistorySpecification(modelObject, varName, objectExtra=None)

# GetMultipleTimeHistories — extract many variables in one call (much faster)
specs = [
    OrcFxAPI.TimeHistorySpecification(obj1, "X"),
    OrcFxAPI.TimeHistorySpecification(obj2, "Effective tension", OrcFxAPI.oeEndA),
    OrcFxAPI.TimeHistorySpecification(obj3, "Connection Lz"),
]
data = OrcFxAPI.GetMultipleTimeHistories(specs, period)  # Returns (N, len(specs)) numpy array

# CollatedResults — for restart/continuation simulations
with OrcFxAPI.CollatedResults(model, period, restartModels=[0, 1]) as cr:
    data = cr.TimeHistory(obj, "VarName")
    data = cr.GetMultipleTimeHistories(specs)
    rg = cr.RangeGraph(line_obj, "Effective tension")
    times = cr.SampleTimes()
```

## ObjectType Enum

```python
# Physical objects
ObjectType.General = 1          ObjectType.Environment = 3
ObjectType.Vessel = 5           ObjectType.Line = 6
ObjectType.Buoy6D = 7           ObjectType.Buoy3D = 8
ObjectType.Winch = 9            ObjectType.Link = 10
ObjectType.Shape = 11           ObjectType.Constraint = 12
ObjectType.Turbine = 13         ObjectType.DragChain = 14
ObjectType.FlexJoint = 41       ObjectType.AttachedBuoy = 43
ObjectType.MultibodyGroup = 62

# Type objects
ObjectType.LineType = 15        ObjectType.ClumpType = 16
ObjectType.WingType = 17        ObjectType.VesselType = 18
ObjectType.FlexJointType = 20   ObjectType.StiffenerType = 21
ObjectType.SupportType = 55

# Variable Data Sources (for constraint stiffness/damping)
ObjectType.ConstraintTranslationalStiffness = 1031
ObjectType.ConstraintRotationalStiffness = 1032
ObjectType.ConstraintTranslationalDamping = 1033
ObjectType.ConstraintRotationalDamping = 1034
ObjectType.ConstraintStiffnessAndDampingModel = 1047
ObjectType.ExternalFunction = 1009

# Deprecated constants: otVessel=5, otLine=6, ot6DBuoy=7, otConstraint=12, etc.
```

## Other Key Enums

```python
# ModelState
ModelState.Reset                    # No results
ModelState.InStaticAnalysis         # Statics running
ModelState.Staticized               # Statics complete
ModelState.RunningSimulation        # Dynamics running
ModelState.SimulationStopped        # Dynamics paused
ModelState.SimulationStoppedUnstable

# ResultType (for vars/varDetails)
ResultType.TimeHistory = 0
ResultType.RangeGraph = 1
ResultType.LinkedStatistics = 2
ResultType.FrequencyDomain = 3

# LinePoint (for ObjectExtra)
LinePoint.EndA = 0    LinePoint.EndB = 1    LinePoint.Touchdown = 2
LinePoint.NodeNum = 3  LinePoint.ArcLength = 4

# RadialPos (for line cross-section)
RadialPos.Inner = 0   RadialPos.Outer = 1   RadialPos.Mid = 2   RadialPos.Specified = 3

# DataType
DataType.Double = 0   DataType.Integer = 1   DataType.String = 2
DataType.Variable = 3  DataType.Boolean = 5
```

## FatigueAnalysis

```python
fa = OrcFxAPI.FatigueAnalysis()
fa = OrcFxAPI.FatigueAnalysis(filename)
fa.Load(filename)
fa.Save(filename)
fa.Calculate(resultsFileName="results.ftg")

# Results
fa.outputPointDetails       # numpy structured array
fa.overallDamage            # numpy array
fa.loadCaseDamage           # numpy array
fa.theta                    # numpy array of angles
fa.DamageCalculation        # str: "Homogeneous pipe stress", "Stress factors", etc.
fa.AnalysisType             # str: "Regular", "Rainflow", "Spectral (frequency domain)", etc.
```

## Diffraction (OrcaWave)

```python
diff = OrcFxAPI.Diffraction()
diff = OrcFxAPI.Diffraction(filename)              # Load data or results
diff.LoadData(filename)
diff.Calculate()
diff.SaveData(filename)

# Data access via DataObject attribute pattern
diff.NumberOfBodies                                 # int
diff.BodyName[i]                                    # str
diff.state                                          # DiffractionState enum

# Used with vessel panel pressure
params = OrcFxAPI.PanelPressureParameters()
pressure = vessel.PanelPressureTimeHistory(diff, resultPanels, period, params)
```

## Standalone Functions

```python
# Statistics from raw arrays
stats = OrcFxAPI.TimeSeriesStatistics(values, sampleInterval)  # Dict: Mean, StdDev, Min, Max, Tz, etc.
extrema = OrcFxAPI.AnalyseExtrema(values)                      # Dict: Min, Max, IndexOfMin, IndexOfMax

# Spectral analysis
sd = OrcFxAPI.SpectralDensity(times, values, fundamentalFrequency)  # GraphCurve(X, Y)
mpm = OrcFxAPI.FrequencyDomainMPM(stormDuration_s, StdDev, Tz)     # float

# Rainflow
hc = OrcFxAPI.RainflowHalfCycles(values)                       # numpy array
ram = OrcFxAPI.RainflowAssociatedMean(values)                   # Dict: HalfCycleRange, AssociatedMean
bins = OrcFxAPI.CycleHistogramBins(halfCycleRanges, binSize)   # Tuple of CycleBin

# Special values
OrcFxAPI.OrcinaDefaultReal()     # "~" equivalent in OrcaFlex UI
OrcFxAPI.OrcinaInfinity()
OrcinaDefaultWord = 65500        # Integer "~" equivalent
```

## Common Workflow Patterns

### Load → Modify → Run → Extract
```python
model = OrcFxAPI.Model("base.dat")
model.environment.WaveHs = 3.5
model.environment.WaveTp = 8.0
model.CalculateStatics()
model.RunSimulation()
model.SaveSimulation("output.sim")

vessel = model["Vessel1"]
tension = model["Line1"].TimeHistory("Effective tension", OrcFxAPI.oeEndA)
```

### Batch extraction from .sim files
```python
model = OrcFxAPI.Model("completed.sim")
period = OrcFxAPI.SpecifiedPeriod(100.0, 3600.0)

specs = []
for name in model:
    obj = model[name]
    if obj.type == OrcFxAPI.ObjectType.Constraint:
        for var in ["Connection Lx", "Connection Ly", "Connection Lz"]:
            specs.append(OrcFxAPI.TimeHistorySpecification(obj, var))

data = OrcFxAPI.GetMultipleTimeHistories(specs, period)  # (N, num_specs) array
```

### Variable Data Source creation (for constraint stiffness/damping)
```python
vds = model.CreateObject(OrcFxAPI.ObjectType.ConstraintTranslationalStiffness, "MyVDS")
# Configure via DataObject attribute access
vds.SomeParameter = value
```

### Filtering objects by type
```python
constraints = [obj for obj in model.objects if obj.type == OrcFxAPI.ObjectType.Constraint]
vessels = [obj for obj in model.objects if obj.type == OrcFxAPI.ObjectType.Vessel]
lines = [obj for obj in model.objects if obj.type == OrcFxAPI.ObjectType.Line]
```

## Post Calculation Actions

```python
model.ExecutePostCalculationActions()   # Execute all enabled PCAs
model.ReportActionProgress(text)        # Report progress to OrcaFlex batch forms
```

## DiffractionState Enum

```python
OrcFxAPI.DiffractionState.NoDiffraction       # No diffraction calculation
OrcFxAPI.DiffractionState.FullQTF             # Full QTF calculation
OrcFxAPI.DiffractionState.PartialQTF          # Partial QTF (Newman's approximation)
OrcFxAPI.DiffractionState.NoQTF               # First-order only, no drift
```

## Physical Context

For understanding the physical systems these API objects represent:

- [[orcaflex/entities/Constraint.md|Wiki: Constraint]] — constraint types, Direct vs Indirect solution methods, stiffness/damping specification via Coefficients/Matrices/Python
- [[orcaflex/entities/Vessel.md|Wiki: Vessel]] — vessel types, RAOs, drift/QTF, wave load calculation
- [[orcaflex/concepts/line-structural-model.md|Wiki: Line Structural Model]] — lumped-mass FE model, 5-stage force calculation, bending/torsion modeling

## Cross-References

- Skill: `orcfxapi-udr` — User Defined Results scripting (TimeDomainFunction patterns)
- Skill: `orcfxapi-pca` — Post Calculation Action scripting (Execute entry point)
- Skill: `constraint-systems` — constraint model taxonomy and stiffness matrices
- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — how the API is used in the 3-stage pipeline
- [[synthesis/ooe-package.md|Wiki: ooe Package]] — higher-level Python package built on OrcFxAPI
