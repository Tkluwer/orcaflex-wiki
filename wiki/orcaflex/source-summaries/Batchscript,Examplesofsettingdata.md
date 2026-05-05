---
title: "Batch script: Examples of setting data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Batchscript,Examplesofsettingdata.htm"
toc_path: "Automation|Batch script"
source_hash: "9cdaeb4d4a76deb5673faf9a5b0a752cff998684.html"
topics: [automation, batch-script, data-setting, script-commands, examples, legacy]
entities_referenced: [Batch script, Line, Line type, 3D buoy, Vessel type, Multibody group, P-y model, SHEAR7, Code checks, Winch, Link, Environment, Wave train, Current, Variable data, Fatigue analysis]
concepts_referenced: [batch-script, data-names, object-selection, table-indices, variable-data, line-type-wizard, plasticity-wizard, line-setup-wizard, polar-coordinates, object-tags, colour-data, SHEAR7, code-checks, fatigue-analysis, post-calculation-actions, user-defined-results]
related_pages: ["Batchscript,Introduction.md", "Batchscript,Scriptcommands.md", "Batchscript,Scriptsyntax.md", "Batchscript,Obtainingdatanames.md", "Modelbrowser.md", "Linetypewizard.md", "Linetypes,Plasticitywizard.md", "Linesetupwizard.md"]
last_ingested: "2026-05-05"
---
# Batch script: Examples of setting data

## Summary
This page provides comprehensive examples of using the Batch script Select and assignment commands for setting various types of OrcaFlex data. It covers simple object selection and data assignment, data in tables using indexed notation, special selection patterns for line types, vessel types, wave trains, current data sets, and many other specialized object types. The page is essential reference for anyone writing batch scripts, though batch scripts themselves are now a legacy feature (variation models are preferred).

## Key Content

**Warning:** Support for batch script is maintained solely for historical reasons. The preferred way to specify variations on a base data file is to use text data files, specifically variation models. The OrcaFlex spreadsheet offers a facility to generate these text data files.

### Simple Examples
For many objects the pattern is:
1. Select the object using `Select <ObjectName>`
2. Set data using `DataName = Value`

Object names are found in the model browser. Data names are found by opening the relevant data form, selecting the data item, and pressing F7.

Example:
```
Select Link1
  UnstretchedLength = 50

Select "3D buoy1"
  Mass = 4
  Volume = 8
  Height = 7.5

Select Line1
  IncludeTorsion = Yes
```

Note: Object names containing spaces must be enclosed in quotes (double quotes for spaces, single quotes if the name contains a double quote and spaces).

### Data in Tables and Indices
Data appearing in tables are set using indexed notation (1-based). Example setting two line sections:
```
Select Line1
  NumberOfSections = 2
  LineType[1] = Riser
  Length[1] = 75
  TargetSegmentLength[1] = 4
  LineType[2] = Rope
  Length[2] = 200
  TargetSegmentLength[2] = 20
```

### Line Type, Clump Type and Flex Joint Type Data
These data are set by first selecting the type by name, then assigning data. They CANNOT be set using index notation, even though they may appear as tables on the data form.

```
Select "Line type1"
  OuterDiameter = 0.28
  InnerDiameter = 0.21
```

### Drag Chain Type and Wing Type Data
Also set by selecting the type by name:
```
Select "Drag chain type1"
  Length = 12

Select "Wing type1"
  NumberOfAngles = 12
  Angle[2] = -80
  Lift[2] = 0.2
  Drag[2] = 0.15
  Moment[2] = 0.5
```

### General Data Form
```
Select General
  ImplicitConstantTimeStep = 0.1
```

### Environment Data Form
```
Select Environment
  SeaBedStiffness = 3000
  SeaBedDamping = 80
```

For wave train data, you must select the environment first, then the wave train using `Select Wave <WaveTrainName>` or `Select WaveIndex <Index>` (1-based):
```
Select Environment
  Select Wave "Swell from SW"
    WaveDirection = 135
    WaveType = "Dean stream"
    WaveHeight = 2.5
    WavePeriod = 18
  Select Wave "Local wind sea"
    WaveDirection = 40
    WaveType = JONSWAP
    WaveHs = 5.7
    WaveTz = 9
```

### Show/Hide and Lock/Unlock Objects
Objects can be shown/hidden using boolean data item `Hidden`:
```
Select Line1
  Hidden = Yes
Select Line2
  Hidden = No
```
For the environment: `SeaHidden`, `SeabedHidden`, `SkyHidden`, `WindHidden`.

Lock/unlock uses `Locked`:
```
Select Line1
  Locked = Yes
```

### Expand/Collapse Browser Groups
```
Select Group1
  Expanded = Yes
Select Group2
  Expanded = No
```

### Post Calculation Actions
```
Select General
  Select PostCalculationAction Action3
    PostCalculationActionScriptFileName = PostCalculationAction.py
```

### User Defined Results
```
Select General
  Select UserDefinedResult Result3
    UserDefinedResultScriptFileName = UserDefinedResult.py
```

### Current Data Sets
Multiple current data sets can be defined using either name or index:
```
Select Environment
  MultipleCurrentDataCanBeDefined = Yes
  NumberOfCurrentDataSets = 2
  CurrentName[1] = "120deg"
  CurrentName[2] = "150deg"
  Select Current "120deg"
    RefCurrentDirection = 120
  Select CurrentIndex 2
    RefCurrentDirection = 150
  ActiveCurrent = "150deg"
```

### Vessel Type Data
Simple vessel type data:
```
Select "Vessel type1"
  Length = 120
  PenWidth = 3
  Symmetry = "xz plane"
```

Draught-dependent data require selecting the draught first:
```
Select "Vessel type1"
  Select Draught "Transit draught"
    CurrentCoeffSurgeArea = 1200
    CurrentCoeffSwayArea = 1100
    CurrentCoeffYawAreaMoment = 120E3
```

For displacement RAOs, wave load RAOs, wave drift QTFs, and sum frequency QTFs, you must also select the RAO type:
```
Select "Vessel type1"
  Select Draught "Survival draught"
    Select RAOs Displacement
      RAOOriginX = 10
      RAOOriginY = 0
      RAOOriginZ = 2
    Select RAOs WaveLoad
      RAOOriginX = 0
      ...
    Select RAOs WaveDrift
      ... 
    Select RAOs SumFrequencyQTF
      ...
```

For RAO table data, you must also specify the direction by index or value:
```
Select RAODirectionIndex 2
  RAOYawAmplitude[2] = 0.13
Select RAODirectionValue 135
  RAOYawAmplitude[2] = 0.18
```

**Note:** Situations requiring RAO table data in batch scripts are rare -- these data would normally be imported from external sources and saved in the base case data file.

### Multibody Group Data
Simple data:
```
Select "Multibody group1"
  NumberOfBodies = 2
  BodyName[1] = Body1
  VesselType[1] = "Vessel type1"
  ...
```

Stiffness data requires selecting the body via `SelectedStiffnessBody`. Added mass and damping data require selecting the period/frequency (by index or value) and row/column body.

**Note:** These data are exceedingly unwieldy in batch script. If you find yourself manipulating them this way, look for a more elegant solution.

### P-y Model Data
Each depth must be selected before accessing model data. Selection may be by value (`SelectedDepthBelowSeabedFrom`) or index (`SelectedDepthBelowSeabedIndex`).

### SHEAR7 Data
SHEAR7 data ownership is divided between the SHEAR7 object (version, output options, S-N curves) and line objects (whole line data, stress concentration factors, hydrodynamic and structural section data). S-N curves are selected by name or index. Line section data use the section index.

### Line Contact Data
Penetrator locations data sets are selected by name or index.

### Code Checks Data
Divided between the code checks object (model-wide data) and line type objects (per line type data).

### Variable Data Sources
```
Select Stiffness1
  NumberOfRows = 3
  IndependentValue[1] = 0
  DependentValue[1] = 0
  ...
```
`IndependentValue` and `DependentValue` correspond to the X and Y columns of the variable data source.

### Line Type Wizard
```
Select "Line type1"
  WizardCalculation = "Homogeneous Pipe"
  PipeMaterial = Steel
  PipeOuterDiameter = 0.082
  PipeWallThickness = 0.005
InvokeWizard
```

### Plasticity Wizard
```
Select Stiffness1
  StressOD = 0.30
  StressID = 0.27
  Type = "Ramberg-Osgood curve"
  E = 230.0e6
  RefStress = 385.0e3
InvokeWizard
```

### Line Setup Wizard
Data is owned by different objects. Model-wide data (calculation mode, convergence) are on the general object. Line-specific data are on each line. Uses `InvokeLineSetupWizard` command.

### Polar Coordinates on the All Objects Form
Data must be set by selecting each individual object, not via the table appearing on the all objects form. For objects with multiple connections, an index identifies the connection: for lines and links, index 1 = end A, index 2 = end B; for winches, the index identifies the connection point; for turbines, index 1 = turbine connection, 2 = end A tower, 3 = end B tower.

### Object Tags
```
Select Line1
  Tags[name] = value
```
If a tag with that name exists, its value is modified; otherwise a new tag is added.

### Colour Data
Three methods:
- Pre-defined colours: `PenColour = Red`
- RGB as decimal integer: `PenColour = 255`
- RGB as hexadecimal with `$` prefix: `PenColour = $0000FF`

Pre-defined colours: Black, Maroon, Green, Olive, Navy, Purple, Teal, Gray, Silver, Red, Lime, Yellow, Blue, Fuchsia, Aqua, MoneyGreen, SkyBlue, Cream, MedGray, White.

Hex colours use `$BBGGRR` format: `$0000FF` = red, `$00FF00` = green, `$FF0000` = blue.

### Fatigue Analysis Data
```
NewFatigue
  DamageCalculation = "Homogeneous pipe stress"
  AnalysisType = Rainflow
  ...
  Select SNcurveIndex 1
    SNcurveEnduranceLimit = 15.0
  Select SNcurve ProjectSteel
    SNcurveEnduranceLimit = 0.0
```

## Cross-References
- [[Batchscript,Introduction.md|Batch script: Introduction]]
- [[Batchscript,Scriptcommands.md|Script commands]] -- Select, assignment, InvokeWizard commands
- [[Batchscript,Scriptsyntax.md|Script syntax]]
- [[Batchscript,Obtainingdatanames.md|Obtaining data names]] -- pressing F7
- [[Modelbrowser.md|Model browser]]
- [[Linetypewizard.md|Line type wizard]]
- [[Linetypes,Plasticitywizard.md|Plasticity wizard]]
- [[Linesetupwizard.md|Line setup wizard]]
- [[Generaldata,Postcalculationactions.md|Post calculation actions]]
- [[Objecttags.md|Object tags]]
- [[Externalfunctions.md|External functions]]
