---
name: orcfxapi-udr
description: OrcaFlex User Defined Results (UDR) scripting reference — UserDefinedResults(model) entry point, info object, unit codes, and calculation patterns for embedded Python time-domain and frequency-domain custom results inside OrcaFlex
codebase_snapshot: 2026-04-10
---

# OrcaFlex User Defined Results (UDR) Reference

Use this skill ONLY when the user writes User Defined Results scripts with `UserDefinedResults(model)` that define custom results inside OrcaFlex. Triggers: UDR, user-defined results, `UserDefinedResults(model)`, custom time-domain results, frequency domain results, UDR configuration, UserDefinedResultScriptFileName, NumberOfUserDefinedResults, SelectedUserDefinedResult. Do NOT use for standalone Python scripts (use `orcfxapi-reference`) or Post Calculation Actions (use `orcfxapi-pca`).

## Execution Environment

UDR scripts run inside OrcaFlex's **embedded Python terminal**, not as standalone scripts.

- `import OrcFxAPI` — explicit import works and is conventional (needed for enum access)
- `import numpy` — imported explicitly
- Script is loaded at the **beginning of the statics calculation**; UDR results are not available in reset state
- Source: **Embedded** (code stored in model data) or **External file** (.py file)
- `print()` output goes to OrcaFlex's "external code output window" (useful for debugging)
- Python modules **cannot be re-imported** — restart OrcaFlex for structural script changes

### GUI Configuration

General data form → **User defined results** page:
- **Source type**: `Embedded` or `External file`
- **Script file name** (external): full or relative path (relative to model file directory)
- **Parameters**: free-form text string → available as `info.params`

## UDR Configuration Data Names

Access and configure UDRs programmatically using these general object properties:

### Configuration Properties
| Property | Type | Description |
|----------|------|-------------|
| `general.UserDefinedResultScriptFileSource` | int/enum | Source type: 0=Embedded, 1=External file |
| `general.UserDefinedResultScriptFileName` | str | Path to external script file (when source=1) |
| `general.UserDefinedResultScript` | str | Embedded script text (when source=0) |
| `general.UserDefinedResultParams` | str | Parameters passed to UDR script as `info.params` |

### Runtime Properties
| Property | Type | Description |
|----------|------|-------------|
| `general.NumberOfUserDefinedResults` | int | Count of UDRs declared by script |
| `general.UserDefinedResultName[]` | str array | Names of declared UDRs (indexed access) |
| `general.SelectedUserDefinedResult` | str | Currently selected UDR in GUI results browser |

### Usage Examples
```python
# Configure UDR from external file
model.general.UserDefinedResultScriptFileSource = 1
model.general.UserDefinedResultScriptFileName = "my_udr.py"
model.general.UserDefinedResultParams = "floater_id=104"

# Access runtime information
num_results = model.general.NumberOfUserDefinedResults
result_names = [model.general.UserDefinedResultName[i] for i in range(num_results)]

# Modify existing embedded UDRs programmatically
current_count = model.general.NumberOfUserDefinedResults
model.general.NumberOfUserDefinedResults = current_count + 1  # Add new UDR
model.general.UserDefinedResultName[current_count] = "New UDR Name"  # Name the new UDR
model.general.UserDefinedResultScript = updated_script_text  # Update embedded script
```

## Entry Point: `UserDefinedResults(model)`

Must return a **tuple** of dictionaries. Each dict declares one custom result.

### Required Keys

| Key | Type | Description |
|-----|------|-------------|
| `"ObjectType"` | `OrcFxAPI.ObjectType` | Object type this result applies to |
| `"Name"` | `str` | Result name shown in OrcaFlex GUI results browser |
| `"Units"` | `str` | Unit specification string (see Unit Codes below) |
| `"TimeDomainFunction"` | callable | Reference to the calculation function |

### Optional Keys

| Key | Type | Description |
|-----|------|-------------|
| `"ObjectExtraFields"` | `list[OrcFxAPI.ObjectExtraField]` | Which ObjectExtra fields are needed |
| `"LineResultPoints"` | `OrcFxAPI.LineResultPoints` | For Line objects: which arc length positions to report at |
| `"FrequencyDomainFunction"` | callable | For frequency domain calculations (returns complex array) |
| `"SuppressRangeJumps"` | `bool` | Suppress angle discontinuities in range graphs |

### Multiple Results

Return multiple dicts in the tuple to declare several results from one script:

```python
def UserDefinedResults(model):
    return (
        {"ObjectType": OrcFxAPI.ObjectType.Vessel, "Name": "Result A", "Units": "FF",
         "TimeDomainFunction": fn_a},
        {"ObjectType": OrcFxAPI.ObjectType.Vessel, "Name": "Result B", "Units": "$S",
         "TimeDomainFunction": fn_b},
    )
```

## TimeDomainFunction: The `info` Object

The calculation function receives a single `info` parameter and must return a **numpy array** of length `model.SampleCount(info.period)`.

### Core Attributes (all object types)

| Attribute | Description |
|-----------|-------------|
| `info.model` | The OrcaFlex `Model` object |
| `info.modelObject` | The specific object this result is being calculated for |
| `info.period` | Period being evaluated — pass through to `TimeHistory` calls |
| `info.objectExtra` | ObjectExtra context — pass through for same-object results |
| `info.params` | Parameters text from GUI configuration |
| `info.modelFileName` | Path to model file (empty string if unsaved) |
| `info.modelDirectory` | Directory of model file (empty string if unsaved) |

### Line-Specific Attributes

Available when `ObjectType` is `Line`:

| Attribute | When Available | Description |
|-----------|---------------|-------------|
| `info.arclength` | Always | Position relative to End A |
| `info.sectionArclength` | Always | Position within current section |
| `info.lineType` | At segments | Line type object at this position |
| `info.segLength` | At segments | Segment length |
| `info.lineTypeIn` / `info.lineTypeOut` | At nodes | Line types on each side of node |
| `info.segLengthIn` / `info.segLengthOut` | At nodes | Segment lengths on each side |
| `info.stressID` / `info.stressOD` | At segments | Inner/outer stress diameters |
| `info.EA` | At segments | Axial stiffness |
| `info.EIx` / `info.EIy` | At segments | Bending stiffness x/y |
| `info.GJ` | At segments | Torsional stiffness |
| `info.E` | Homogeneous pipe | Young's modulus |

## ObjectExtraField Enum

Used with the `"ObjectExtraFields"` optional key to declare what extra fields the result needs:

`EnvironmentPos`, `LinePoint`, `RadialPos`, `Theta`, `WingName`, `ClearanceLineName`, `WinchConnectionPoint`, `RigidBodyPos`, `ExternalResultText`, `DisturbanceVesselName`, `SupportIndex`, `SupportedLineName`, `BladeIndex`, `ElementIndex`, `SeaSurfaceScalingFactor`, `FrequencyDomainSolveType`

## LineResultPoints Enum

For Line/Blade UDRs — controls which arc length positions results are reported at:

| Value | Description |
|-------|-------------|
| `none` | No line result points (default) |
| `WholeLine` | All positions along the line |
| `Nodes` | Node positions only |
| `MidSegments` | Mid-segment positions only |
| `MidSegmentsAndEnds` | Mid-segments plus both ends |
| `Ends` | End A and End B only |

## Frequency Domain Support

Use `"FrequencyDomainFunction"` key instead of `"TimeDomainFunction"`:
- Returns an array of **complex-valued** results process components (not a time history)
- `info.period` is **NOT provided** for frequency domain results
- Both keys can coexist in the same dict to support both analysis types

## Unit Code Reference

Unit strings use placeholders that OrcaFlex resolves based on model unit settings.

### Base units

| Placeholder | Quantity |
|-------------|----------|
| `"LL"` | Length |
| `"MM"` | Mass |
| `"TT"` | Time |
| `"FF"` | Force |
| `"$S"` | Stress or pressure |
| `"$E"` | Energy |
| `"$P"` | Power |
| `"deg"` | Degrees (literal) |
| `""` | Dimensionless |

### Compound units

Combine base units with `.` (multiply) and `^N` (integer exponent, may be negative):

| Expression | Quantity | Notes |
|------------|----------|-------|
| `"LL^2"` | Area | |
| `"FF.LL"` | Moment | |
| `"MM.LL^-3"` | Density | |
| `"FF.LL^-2"` | Stress or pressure | equivalent to `"$S"` |

## UDR Modification Patterns

### Pattern: Adding UDRs to Existing Embedded Script

```python
def add_udr_to_existing_model(model_path, output_path, new_udr_name):
    """Add a new UDR to an existing model with embedded script."""
    model = OrcFxAPI.Model(model_path)
    
    # Get current configuration
    current_count = model.general.NumberOfUserDefinedResults
    print(f"Current UDRs: {current_count}")
    
    # Increment count and set name for new UDR
    model.general.NumberOfUserDefinedResults = current_count + 1
    model.general.UserDefinedResultName[current_count] = new_udr_name
    
    # Update the embedded script with new UDR functions
    updated_script = """
import numpy as np
import OrcFxAPI

# ... existing UDR functions ...

def new_udr_function(info):
    # New UDR calculation logic
    return np.zeros(info.model.SampleCount(info.period))

def UserDefinedResults(model):
    return (
        # ... existing UDR dictionaries ...
        {
            "ObjectType": OrcFxAPI.ObjectType.Vessel,
            "Name": "New UDR Name",
            "Units": "FF",
            "TimeDomainFunction": new_udr_function,
        },
    )
"""
    
    model.general.UserDefinedResultScript = updated_script
    model.SaveData(output_path)
```

### Pattern: Converting External to Embedded UDRs

```python
def convert_external_to_embedded(model_path, output_path):
    """Convert external UDR file to embedded script."""
    model = OrcFxAPI.Model(model_path)
    
    # Read external file before switching modes
    external_file = model.general.UserDefinedResultScriptFileName
    with open(external_file, 'r') as f:
        script_content = f.read()
    
    # Switch to embedded mode and set script
    model.general.UserDefinedResultScriptFileSource = "Embedded"
    model.general.UserDefinedResultScript = script_content
    
    model.SaveData(output_path)
```

## Code Patterns

### Pattern 1: Minimal Template

```python
import numpy

def dummyFn(info):
    return numpy.zeros(info.model.SampleCount(info.period))

def UserDefinedResults(model):
    return ({"ObjectType": OrcFxAPI.ObjectType.General, "Name": "Dummy", "Units": "",
             "TimeDomainFunction": dummyFn},)
```

### Pattern 2: Simple Summation (hydro force components)

```python
import numpy
import OrcFxAPI

def Hydro_Lz_total(info):
    wave = info.modelObject.TimeHistory("Wave (1st order) Lz force", info.period, info.objectExtra)
    hydrostatic = info.modelObject.TimeHistory("hydrostatic stiffness Lz force", info.period, info.objectExtra)
    added_mass = info.modelObject.TimeHistory("added mass & damping Lz force", info.period, info.objectExtra)
    return wave + hydrostatic + added_mass

def UserDefinedResults(model):
    return ({"ObjectType": OrcFxAPI.ObjectType.Vessel, "Name": "Total Hydro Load Lz",
             "Units": "FF", "TimeDomainFunction": Hydro_Lz_total},)
```

### Pattern 3: Bulk Extraction with GetMultipleTimeHistories

```python
import numpy as np
import OrcFxAPI

def _hydro_loads(info):
    vessel = info.modelObject
    var_names = [
        "Wave (1st order) Lz force", "hydrostatic stiffness Lz force",
        "added mass & damping Lz force",
        "Wave (1st order) Ly moment", "hydrostatic stiffness Ly moment",
        "added mass & damping Ly moment",
    ]
    specs = [OrcFxAPI.TimeHistorySpecification(vessel, var) for var in var_names]
    values = OrcFxAPI.GetMultipleTimeHistories(specs, info.period)  # shape (N_timesteps, N_specs)

    total_Lz = values[:, 0] + values[:, 1] + values[:, 2]
    total_My = values[:, 3] + values[:, 4] + values[:, 5]
    return total_Lz, total_My
```

### Pattern 4: Cross-Object Comparison (relative pitch)

```python
import numpy as np
import OrcFxAPI

def Relative_pitch(info):
    model = info.model
    vessel = info.modelObject
    primary_pitch = vessel.TimeHistory("Rotation 2", info.period, info.objectExtra)

    # Look up reference vessel by computed name
    ref_vessel = model["reference_vessel_name"]
    ref_pitch = ref_vessel.TimeHistory("Rotation 2", info.period, info.objectExtra)

    return primary_pitch - ref_pitch

def UserDefinedResults(model):
    return ({"ObjectType": OrcFxAPI.ObjectType.Vessel, "Name": "Relative pitch",
             "Units": "deg", "TimeDomainFunction": Relative_pitch},)
```

### Pattern 5: Object Name Parsing (extract floater number)

```python
name = str(info.modelObject.name)
digits = "".join(ch for ch in name if ch.isdigit())
floaternr = int(digits) if digits else int(name)
```

### Pattern 6: Connector/Link Collection by Type and Name

```python
def _collect_side_links(model, floaternr, side_order, side_offsets):
    all_links = [
        obj for obj in model.objects
        if obj.type == OrcFxAPI.ObjectType.Link and f"{floaternr}" in obj.name
    ]
    side_links = {}
    for side in side_order:
        neighbor = floaternr + side_offsets[side]
        side_links[side] = [link for link in all_links if f"{neighbor}" in link.name]
    return side_links
```

Constraint collection by exact name matching:

```python
def _collect_constraints(model, floaternr):
    constraint_names = [
        f"{floaternr}_FR_1", f"{floaternr}_FR_2",
        f"{floaternr}_AF_1", f"{floaternr}_AF_2",
        f"{floaternr}_PS_1", f"{floaternr}_PS_2",
        f"{floaternr}_SB_1", f"{floaternr}_SB_2"
    ]
    constraints = {}
    for obj in model.objects:
        if obj.type == OrcFxAPI.ObjectType.Constraint and obj.name in constraint_names:
            parts = obj.name.split('_')
            side, index = parts[1], int(parts[2]) - 1
            if side not in constraints:
                constraints[side] = [None, None]
            constraints[side][index] = obj
    return constraints
```

### Pattern 7: Complex Engineering Calculation (bending stress with root-finding)

```python
import numpy as np

def Bending_stress(info):
    total_Lz, total_My = _hydro_loads(info)  # from Pattern 3

    I_beam = 2.772e7   # mm^4
    y = 110             # mm (distance to neutral axis)
    L_float = 9.94      # m

    a = total_Lz / L_float + 6.0 * total_My / (L_float ** 2)
    b = -12.0 * total_My / (L_float ** 3)
    Ra = -(a * L_float / 2.0 + b * (L_float ** 2) / 6.0)
    c = Ra

    disc = a ** 2 - 2.0 * b * c
    sqrt_disc = np.zeros_like(disc)
    mask = disc >= 0.0
    sqrt_disc[mask] = np.sqrt(disc[mask])

    eps = 1e-12
    mask_b = np.abs(b) > eps
    mask_roots = mask & mask_b

    xmax1 = np.full_like(a, np.nan)
    xmax2 = np.full_like(a, np.nan)
    xmax1[mask_roots] = (-a[mask_roots] + sqrt_disc[mask_roots]) / b[mask_roots]
    xmax2[mask_roots] = (-a[mask_roots] - sqrt_disc[mask_roots]) / b[mask_roots]

    # Only consider roots in valid range [0, L_float]
    xmax1[~((xmax1 >= 0) & (xmax1 <= L_float))] = np.nan
    xmax2[~((xmax2 >= 0) & (xmax2 <= L_float))] = np.nan

    Mmax_1 = c * xmax1 + 0.5 * a * xmax1**2 + (b / 6.0) * xmax1**3
    Mmax_2 = c * xmax2 + 0.5 * a * xmax2**2 + (b / 6.0) * xmax2**3

    governing_moment = np.where(np.abs(Mmax_1) >= np.abs(Mmax_2), Mmax_1, Mmax_2)
    stress = governing_moment * 1e6 * y / I_beam
    return np.nan_to_num(stress, nan=0.0)
```

### Pattern 8: Composing UDR Functions (von Mises from bending + torsion)

```python
def von_mises_stress(info):
    bending = Bending_stress(info)       # Call another UDR function directly
    torsion = Torsion_stress(info)       # Same info object passed through

    result = np.sqrt(bending**2 + 3 * torsion**2)
    return np.nan_to_num(result, nan=0.0)

def UserDefinedResults(model):
    return ({"ObjectType": OrcFxAPI.ObjectType.Vessel, "Name": "Von Mises Combined Stress",
             "Units": "$S", "TimeDomainFunction": von_mises_stress},)
```

## Debugging

1. **`print()` statements** — output appears in OrcaFlex's external code output window
2. **Intermediate UDR results** — declare extra results that return intermediate values to inspect in the GUI:
   ```python
   # Declare a helper result to see intermediate values
   {"ObjectType": OrcFxAPI.ObjectType.Vessel, "Name": "Debug: Total Lz",
    "Units": "FF", "TimeDomainFunction": debug_total_lz}
   ```
3. **IDE debugging** — write a host script that loads the model and calls UDR functions externally with breakpoints

## Common Pitfalls

- **Array length**: return value MUST be a numpy array of length `model.SampleCount(info.period)` — scalars or wrong-length arrays crash OrcaFlex
- **ObjectExtra passthrough**: always pass `info.objectExtra` when calling `TimeHistory` on `info.modelObject`
- **Period passthrough**: always use `info.period` as-is — OrcaFlex controls which period is evaluated
- **NaN propagation**: root-finding and division can produce NaNs — always finalize with `np.nan_to_num(result, nan=0.0)`
- **Module reload**: modules can't be re-imported in the same OrcaFlex session — restart OrcaFlex for structural changes
- **Reset state**: UDR results are not available when the model is in reset state (script loads at statics start)
- **Name matching**: string matching like `f"{floaternr}" in obj.name` can match unintended objects — prefer exact name lists when possible

### UDR Modification Pitfalls

- **Source mode sequence**: Set `UserDefinedResultScriptFileSource = "Embedded"` BEFORE accessing embedded properties like `UserDefinedResultScript`
- **Property availability**: `UserDefinedResultScriptFileName` not available when source is embedded; `UserDefinedResultScript` not available when source is external file
- **Count synchronization**: `NumberOfUserDefinedResults` must match the actual number of UDR dictionaries returned by `UserDefinedResults(model)`
- **Array indexing**: Use `model.general.UserDefinedResultName[count]` or `[-1]` to access the last/new UDR name
- **Script replacement**: Setting `UserDefinedResultScript` completely replaces the embedded script — must include all existing and new UDR functions

## The 30-UDR System

All production models embed 30 UDR scripts from `C:\Coding\00_User_Defined_Results\` via `ooe.implement_all_udrs_from_directory()`. Every UDR uses **Embedded** source type (not external file).

### UDR Categories by Calculation Domain

| Domain | UDRs | Examples |
|--------|------|----------|
| **Hydro loads** | 6 | Total Hydro Load Lz/Lx/Ly, Wave (1st order), hydrostatic stiffness, added mass & damping |
| **Forces** | 12 | Connector forces GX/GY/GZ + Lx/Ly/Lz for FR/AF/PS/SB connections |
| **Stress** | 8 | Bending stress, bending stress with roll, torsion stress, von Mises (3 variants), axial compression/tension |
| **Motion** | 4 | Rotation 1/2/3, relative pitch, relative torsion rotation |
| **Position** | 3 | X/Y/Z coordinates, dynamic displacement |
| **Line results** | 9 | Effective tension at ends, total/wall tension, curvature, bend radius, azimuth, declination, bending/torsion/von Mises stress |
| **General** | 2 | Simulation time, period tracking |

### Embedding Workflow
```python
import ooe
ooe.implement_all_udrs_from_directory(
    input_model_path, output_model_path,
    udr_directory=r"C:\Coding\00_User_Defined_Results",
)
# 1. Reads each *_udr.py file
# 2. Parses UserDefinedResults(model) function body
# 3. Sets NumberOfUserDefinedResults to total count
# 4. Assigns names via UserDefinedResultName[i]
# 5. Sets UserDefinedResultScript = combined_script
# 6. Sets UserDefinedResultScriptFileSource = "Embedded"
# 7. Saves modified model
```

## Cross-References

- `orcfxapi-reference` — standalone OrcFxAPI Python API (TimeHistorySpecification, GetMultipleTimeHistories, ObjectType enum, ObjectExtra constructors)
- `orcfxapi-pca` — Post Calculation Action scripts (Execute entry point, output file management)
- [[synthesis/udr-system.md|Wiki: UDR System]] — full 30-UDR catalog, calculation patterns, unit codes, embedding workflow
- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — how UDRs fit in Stage 1 batch creation
- UDR configuration via general object properties (UserDefinedResultScriptFileName, UserDefinedResultParams, UserDefinedResultScriptFileSource, NumberOfUserDefinedResults, SelectedUserDefinedResult)
