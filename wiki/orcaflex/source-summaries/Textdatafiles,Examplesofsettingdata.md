---
title: "Text data files: Examples of setting data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Textdatafiles,Examplesofsettingdata.htm"
toc_path: "Automation|Text data files"
source_hash: "08f7714a4fefe880a7822d86be2285bf67946fc8.html"
topics: [automation, text data files, YAML, examples, data setting, variation models, object creation]
entities_referenced: [Line, Line Type, Link, Winch, Vessel, Vessel Type, 3D Buoy, 6D Buoy, Clump, Drag Chain, Wing, SHEAR7, P-y Model, Multibody Group]
concepts_referenced: [text data file examples, setting simple data, table indices, creating new objects, vessel type data, draught data, RAO data, added mass and damping data, multibody group data, P-y model data, SHEAR7 data, line contact data, code checks data, variable data sources, polar coordinates, object tags, colour data, IncludeFile, post calculation actions, user defined results, wave trains, current data sets]
related_pages: ["Textdatafiles.md", "Textdatafiles,Automatinggeneration.md"]
last_ingested: "2026-05-05"
---
# Text data files: Examples of setting data

## Summary
This is an extensive reference page providing practical YAML examples for setting every category of OrcaFlex model data through text data files. It covers simple object data, table/index access, creating new objects, type data (lines, clumps, flex joints, stiffeners, drag chains, wings), general and environment data (including wave trains and multi-current sets), vessel type data (including draughts, RAOs, wave drift, added mass/damping by frequency), multibody group data, P-y models, SHEAR7 data, line contact penetrators, code checks, variable data sources, polar coordinates, object tags, colour data, and the IncludeFile directive for importing YAML sections.

## Key Content

### Setting Simple Data
Objects existing in the base file must be selected by name before modifying:

```yaml
BaseFile: BaseCase.yml
Links:
  Link1:
    UnstretchedLength: 25

3DBuoys:
  3D buoy1:
    Mass: 4
    Volume: 8
    Height: 7.5

Lines:
  Line1:
    IncludeTorsion: Yes
```

**Note:** In subsequent examples the `BaseFile` directive is omitted for brevity.

### Data in Tables and Indices
Table data use index `[i]` starting at 1:

```yaml
Lines:
  Line1:
    NumberOfSections: 2
    LineType[1]: Riser
    Length[1]: 75
    TargetSegmentLength[1]: 4
    LineType[2]: Rope
    Length[2]: 200
    TargetSegmentLength[2]: 20
```

`NumberOfSections` specifies the number of rows; increasing adds rows with defaults, decreasing deletes from the end. Tables can also be replaced entirely using YAML lists:

```yaml
Environment:
  CurrentDepth, CurrentFactor, CurrentRotation:
    - [10, 1.0, 0]
    - [50, 0.8, 0]
    - [90, 0.5, 0]
```

### Type Data: Line, Clump, Flex Joint, Stiffener, Drag Chain, Wing
These objects also need to be referenced by name (not index):

```yaml
LineTypes:
  Line type1:
    OD: 0.28
    ID: 0.21

ClumpTypes:
  Clump type1:
    Mass: 0.1
    Volume: 0.2
    Height: 4
    DragAreaX: 0.7

DragChainTypes:
  Drag chain type1:
    Length: 12

WingTypes:
  Wing type1:
    Angle[2]: -80
    Lift[2]: 0.2
    Drag[2]: 0.15
    Moment[2]: 0.5
```

### Creating New Objects
New objects are added using the `New` keyword:

```yaml
LineTypes:
  New: Variant line type3
  Variant line type3:
    OD: 0.29
    ID: 0.20
```

Attachment types similarly:

```yaml
ClumpTypes:
  New: Clump 5
  Clump 5:
    DragArea: [0.7, 0.7, 0.1]
```

**Note:** Objects must be created before they are referred to later in the file.

A new list of objects can also be provided using YAML sequence syntax, replacing all existing objects. If any existing objects are referenced by other objects, an error will be raised.

### General and Environment Data
Simple general and environment data are set by referencing the General or Environment objects:

```yaml
General:
  ImplicitUseVariableTimeStep: No
  ImplicitConstantTimeStep: 0.1
  StageCount: 3
  StageDuration[3]: 12.0

Environment:
  SeabedNormalStiffness: 3000
  SeabedDamping: 80
  RefCurrentSpeed: 1.2
  RefCurrentDirection: 36.0
```

**Wave trains:** Select by name; `SelectedWave` changes the active wave train:

```yaml
Environment:
  NumberOfWaveTrains: 2
  WaveName[2]: AiryWave
  WaveType: Airy
  WaveDirection: 180
  WaveHeight: 3.2
  WavePeriod: 12.5
  SelectedWave: Wave1
  WaveDirection: 100
  WaveHeight: 4.3
  WavePeriod: 7.8
```

**Current data sets:** Use `MultipleCurrentDataCanBeDefined`, `SelectedCurrent`, and `ActiveCurrent`:

```yaml
Environment:
  MultipleCurrentDataCanBeDefined: Yes
  NumberOfCurrentDataSets: 2
  CurrentName[1]: Ebb
  CurrentName[2]: Flow
  SelectedCurrent: Ebb
  CurrentMethod: Power law
  CurrentSpeedAtSurface: 1.2
  CurrentSpeedAtSeabed: 0.8
  RefCurrentDirection: 180.0
  SelectedCurrent: Flow
  ...
  ActiveCurrent: Ebb
```

### Post Calculation Actions and User Defined Results
Select by name before modifying:

```yaml
General:
  SelectedPostCalculationAction: Action3
  PostCalculationActionScriptFileName: PostCalculationAction.py

General:
  SelectedUserDefinedResult: Result3
  UserDefinedResultScriptFileName: UserDefinedResult.py
```

### Vessel Type Data
Simple vessel type data via name:

```yaml
VesselTypes:
  Vessel type1:
    Length: 120
    PenWidth: 3
    Symmetry: xz plane
```

Draught-specific data by nested draught selection:

```yaml
VesselTypes:
  Vessel type1:
    Draughts:
      Draught1:
        Mass: 7600
        CentreOfMass: [2.53, 0, -1.97]
```

RAO data per type and direction:

```yaml
VesselTypes:
  Vessel type1:
    Draughts:
      Draught1:
        DisplacementRAOs:
          RAOOrigin: [2.53, 0, -1.97]
        LoadRAOs:
          RAOOriginY: -1.2
```

RAO data per direction using `SelectedRAODirectionValue`:

```yaml
        WaveDrift:
          SelectedRAODirectionValue: 22.5
          RAOYawAmp[2]: 0.13
          SelectedRAODirectionValue: 45
          RAOYawAmp[2]: 0.18
```

**Added mass and damping:** Select period/frequency by value, then use index notation:

```yaml
        SelectedAMDPeriodOrFrequencyValue: 5.5
        AddedMassMatrixX[1]: 255
        AddedMassMatrixY[2]: 249
        AddedMassMatrixZ[1]: 136
        DampingY[2]: 0.4
```

**IncludeFile for vessel data:**

```yaml
        DisplacementRAOs:
          IncludeFile: RAOs\UnladenRAOs.yml
```

### Multibody Group Data
Set up bodies and access stiffness/AMD data via selectors:

```yaml
MultibodyGroups:
  Multibody group1:
    NumberOfBodies: 2
    BodyName[1]: Body1
    VesselType[1]: Vessel type1
    BodyName[2]: Body2
    VesselType[2]: Vessel type2
    SelectedStiffnessBody: Body2
    DisplacedVolume: 85e3
    NumberOfAMDPeriodsOrFrequencies: 2
    AMDPeriodOrFrequency[1]: 11.0
    AMDPeriodOrFrequency[2]: 13.0
    SelectedAMDPeriodOrFrequencyValue: 11.0
    SelectedAMDRowBody: Body1
    SelectedAMDColumnBody: Body2
    AddedMassX[1]: 42.0
    DampingX[1]: 35.0
```

### P-y Model Data
Select by depth before accessing model data:

```yaml
P-yModels:
  New: P-y model1
  P-y model1:
    NumberOfDepths: 3
    DepthBelowSeabedFrom[1]: 0.0
    DepthBelowSeabedFrom[2]: 10.0
    DepthBelowSeabedFrom[3]: 20.0
    SelectedDepthBelowSeabedFrom: 0
    ModelType: API RP 2A soft clay
    EffectiveUnitSoilDensity: 1.6
    UndrainedShearStrength: 6
    J: 0.5
    Epsilonc: 4
    SelectedDepthBelowSeabedFrom: 10
    ModelType: API RP 2A sand
    ...
    SelectedDepthBelowSeabedFrom: 20
    ModelType: P-y table
    Deflection, Resistance:
      - [0, 0]
      - [0.2, 11]
```

### SHEAR7 Data
Ownership divided between SHEAR7 object and lines:

```yaml
SHEAR7Data:
  SHEAR7Version: 4.6
  SHEAR7OutputDmg: Yes
  SelectedSHEAR7SNCurve: Curve2
  SHEAR7SNCurveNumberOfPoints: 3
  SHEAR7SNCurveS[3]: 10E5
  SHEAR7SNCurveN[3]: 10E4
  SHEAR7SNCurveEnduranceLimit: 750.7

Lines:
  Line1:
    SHEAR7CurrentProfileDiscretisation: Regular spacing
    SHEAR7CurrentProfileTargetSpacing: 10
    SHEAR7LocalSCFArclength[1]: 32.0
    SHEAR7LocalSCF[1]: 1.15
    SHEAR7StrouhalType[1]: Rough cylinder
    SHEAR7LiftFactor[1]: 0.9
    SHEAR7SectionSNCurve[2]: Curve1
```

### Line Contact Data
Select penetrator locations data set:

```yaml
LineContactData:
  PenetratorData:
    SelectedPenetratorLocationsDataSet: Locations1
    Penetratorx[2]: 13.6
    Penetratory[2]: -2.5
    PenetratorContactArea[2]: 0.85
```

### Code Checks Data
Model-wide via code checks object, per-line type via line types:

```yaml
CodeChecks:
  APIRP2RDDesignCaseFactor: 1

LineTypes:
  Line type1:
    APIRP2RDTcorr: 0.001
    APIRP2RDSMYS: 380e3
```

### Variable Data Sources
Two creation methods -- YAML sequence (replaces all) or `New` keyword (adds):

```yaml
VariableData:
  FluidTemperature:
    New: fluidTempB
    fluidTempB:
      IndependentValue, DependentValue:
        - [10, 15]
        - [100, 9.5]
```

### Polar Coordinates
Connection data in polar form on the all objects form:

```yaml
Buoys:
  Buoy1:
    PolarR: 10.0
    PolarTheta: 30.0

Lines:
  Line1:
    PolarR[1]: 20.0
    PolarTheta[1]: 45.0
    PolarR[2]: 20.0
    PolarTheta[2]: 345.0

Winches:
  Winch1:
    PolarR[3]: 0.0
    PolarTheta[3]: 90.0
    PolarR[4]: 10.0
    PolarTheta[4]: 90.0
```

For lines and links: index 1 = end A, index 2 = end B. For winches: index identifies the connection point. For turbines: index 1 = turbine connection, 2 = end A tower connection, 3 = end B tower connection.

### Object Tags

```yaml
Lines:
  Line1:
    Tags[name]: value
```

If a tag with that name already exists, its value is modified; otherwise, a new tag is added.

### Colour Data
Can use pre-defined colours, RGB values, or hex:

```yaml
LineTypes:
  Line type1:
    PenColour: Red
    # or:
    PenColour: 255
    # or:
    PenColour: $00FF00
```

### IncludeFile for Importing Sections
Sections can be imported from external YAML files:

```yaml
VesselTypes:
  Vessel type1:
    Draughts:
      Draught1:
        DisplacementRAOs:
          IncludeFile: MyVesselRAOs.yml
```

The included file continues from where the main file left off. No need to repeat the YAML header. `IncludeFile` can be used multiple times and nested. A minimal top-level file:

```yaml
%YAML 1.1
---
BaseFile: BaseCase y.yml
IncludeFile: Variation set z.yml
...
```

## Cross-References
- [[Textdatafiles.md|Text data files]] -- full YAML format reference
- [[Textdatafiles,Automatinggeneration.md|Automating generation]] -- spreadsheet-based automation
- Modelmenu.htm -- edit data as text
- Variationmodels.htm -- variation models
- Generaldata,Postcalculationactions.htm -- post calculation actions
- Generaldata,Userdefinedresults.htm -- user defined results
- SHEAR7.htm -- SHEAR7 VIV analysis
- Batchscript,Examplesofsettingdata.htm -- colour data in batch scripts
- Allobjectsdataform.htm -- all objects data form (polar coordinates)
