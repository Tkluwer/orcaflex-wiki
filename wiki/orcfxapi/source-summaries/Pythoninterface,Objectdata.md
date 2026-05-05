---
title: "Python interface: Object data"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythoninterface,Objectdata.htm"
toc_path: "Python interface"
source_hash: "18a13b411109d0779540cff0af81a9792794bc76.html"
topics: ["python", "api", "object-data", "getdata", "setdata", "attributes"]
entities_referenced: ["OrcaFlexObject", "Model"]
concepts_referenced: ["python-interface", "indexed-data", "boolean-data", "wave-train-data", "vessel-type-data", "fatigue-analysis"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Introduction.md", "orcfxapi/source-summaries/Pythoninterface,Creatingobjects.md", "orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/Model.md"]
last_ingested: "2026-05-05"
---
# Python interface: Object data

## Summary
How to get and set OrcaFlex object data via the Python interface. Covers attribute-style access (the data name as a Python attribute), indexed data items with 0-based indexing, boolean data, wave train selection, vessel type data with draught/RAO/direction selection, multibody groups, P-y models, SHEAR7 data, code checks, variable data sources, wizards (line type, plasticity, line setup), polar coordinates, object tags, colour data, and fatigue analysis data.

## Key Content

### Basic Get/Set via Attribute Names
`OrcaFlexObject` has `GetData`/`SetData` functions, but the Python interface offers a more convenient approach — data names as object attributes:

```python
lineEndAX = line.EndAX
line.EndAX = lineEndAX + 5.2
line.NumberOfSections = 4
vessel.VesselType = "Vessel type2"
```

The data name is obtained from the object's data form in OrcaFlex by pressing F7 in the data field of interest.

### Boolean Data Items
Historically, boolean data was treated as string data with values `"Yes"` and `"No"`. To use native Python `bool`, activate the `EnableBooleanDataType` policy:

```python
OrcFxAPI.SetLibraryPolicy("EnableBooleanDataType")
if vessel.IncludeCurrentLoad:
    vessel.IncludeAppliedLoads = False
```

All examples assume this policy is enabled. Recommended for new code.

### Indexed Data Items
Indexed data uses 0-based indices (Python convention). The interface automatically converts to OrcaFlex's 1-based indices:

```python
line.NumberOfSections = 3
line.Length[0] = 12.5
line.Length[1] = 32.0
line.Length[2] = 257.0
```

An indexed data item can be assigned in one operation using an array (sets row count to array length):
```python
line.Length = [12.5, 32.0, 257.0]
```

`InsertRow` and `DeleteRow` functions manipulate indexed data tables. `rowCount` property gets/sets the number of rows:
```python
line.Length.rowCount = 5
line.LineType.InsertRow(3)  # Insert before section 4
line.Length.DeleteRow(0)    # Delete first section
```

**Note**: Python uses 0-based indices. OrcaFlex uses 1-based indices. The Python interface handles the conversion automatically.

### General and Environment Data
Data on general and environment forms can be accessed via convenience attributes:
```python
model.general.ImplicitConstantTimeStep = 0.1
model.environment.SeaBedStiffness = 3000
model.environment.WaterDepth = 80
```

### Show/Hide and Lock/Unlock
Objects can be shown/hidden via boolean `Hidden`:
```python
line1.Hidden = True
line2.Hidden = False
```

For the environment, use `SeaHidden`, `SeabedHidden`, `SkyHidden`, `WindHidden`.

Objects can be locked/unlocked via boolean `Locked`:
```python
line1.Locked = True
line2.Locked = False
```

Browser groups can be expanded/collapsed via boolean `Expanded`.

### Wave Train Data
Wave train data belongs to the environment object. For data specific to a particular wave train, select by name or index (both shown):
```python
environment.SelectedWave = "Swell from SW"
environment.WaveDirection = 135
environment.WaveType = "Dean stream"
environment.WaveHeight = 2.5

environment.SelectedWaveIndex = 1
environment.WaveDirection = 40
```

### Post Calculation Actions and User Defined Results
Owned by the general object. Select by name before modifying:
```python
general.SelectedPostCalculationAction = "Action3"
general.PostCalculationActionScriptFileName = "PostCalculationAction.py"
general.SelectedUserDefinedResult = "Result3"
general.UserDefinedResultScriptFileName = "UserDefinedResult.py"
```

### Current Data Sets
Select by name or index (0-based) before accessing:
```python
environment.MultipleCurrentDataCanBeDefined = True
environment.CurrentName = ["120deg", "150deg"]
environment.SelectedCurrent = "120deg"
environment.RefCurrentDirection = 120
environment.SelectedCurrentIndex = 1
environment.RefCurrentDirection = 150
environment.ActiveCurrent = "150deg"
```

### Vessel Type Data
Most vessel type data requires specifying the draught:
```python
vesselType.SelectedDraught = "Transit draught"
vesselType.CurrentCoeffSurgeArea = 1200
```

For displacement RAOs, wave load RAOs, wave drift QTFs, and sum frequency QTFs, you must also specify the RAO type:
```python
vesselType.SelectedDraught = "Survival draught"
vesselType.SelectedRAOs = "Displacement"
vesselType.RAOOriginX = 10
```

When setting RAO table data, you must also specify the direction (by index or value):
```python
vesselType.SelectedRAODirectionIndex = 2
vesselType.RAOYawAmplitude[2] = 0.13
vesselType.SelectedRAODirectionValue = 135
vesselType.RAOYawAmplitude[2] = 0.18
```

Note: situations where you'd set RAO table data in Python are rare — it's more likely you'd import these externally and save in the base case data file.

### Multibody Group Data
Requires selecting bodies and periods/frequencies:
```python
group.SelectedStiffnessBody = "Body2"
group.DisplacedVolume = 85e3
group.SelectedAMDPeriodOrFrequencyValue = 11.0
group.SelectedAMDRowBody = "Body1"
group.SelectedAMDColumnBody = "Body2"
group.AddedMassX[0] = 42.0
```

These data are exceedingly unwieldy to manipulate in Python code — consider finding a more elegant solution.

### P-y Model Data
Each depth must be selected before model data can be accessed (by value or index):
```python
pyModel.SelectedDepthBelowSeabedIndex = 0
pyModel.ModelType = "API RP 2A soft clay"
pyModel.UndrainedShearStrength = 6.0
```

### SHEAR7 Data
Ownership is divided between the SHEAR7 object (version, output options, S-N curves) and line objects (whole line data, stress concentration factors, hydrodynamic/structural section data). S-N curves require selection by name or index.

### Line Contact Data
Penetrator locations data set must be selected by name or index before editing.

### Code Checks Data
Ownership divided between the code checks object (model-wide data) and line type objects (per line type data).

### Variable Data Sources
`IndependentValue` and `DependentValue` are the data names for X and Y columns:
```python
dataSource.IndependentValue = [0.0, 0.2, 0.4]
dataSource.DependentValue = [0.0, 1000.0, 5000.0]
```

### Wizards
The **line type wizard**, **plasticity wizard**, and **line setup wizard** can all be used from Python. Set the input data first, then call `InvokeWizard()`:
```python
lineType.InvokeWizard()
stiffness.InvokeWizard()
model.InvokeLineSetupWizard()
```

### Polar Coordinates
Connection data specified as polar coordinates belongs to individual objects. Select the object first:
```python
obj = model["6D buoy1"]
obj.PolarR = 10.0
obj.PolarTheta = 30.0
```
For objects with multiple connections, an index must be specified: lines/links use 0 for end A, 1 for end B; winches identify connection points; turbines use 0=turbine, 1=tower end A, 2=tower end B.

### Object Tags
For any object supporting object tags, the `tags` attribute provides access.

### Colour Data
Drawing colour data items use RGB values. Specify colour using hexadecimal (convention is `0xBBGGRR` — blue-first, red-last):
```python
model["Line type1"].PenColour = 0x0000ff  # red
model["Line type2"].PenColour = 0x00ff00  # green
```

**Note**: This is opposite to the common `0xRRGGBB` convention. Your input may need reversal.

### Fatigue Analysis Data
Set similarly to OrcaFlex data. Complex data (S-N and T-N curves) must be selected by name or index before assigning:
```python
fatigue.SelectedSNcurve = "ProjectSteel"
fatigue.SNcurveEnduranceLimit = 0.0
```
