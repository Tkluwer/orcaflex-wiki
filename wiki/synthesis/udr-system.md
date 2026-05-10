# User Defined Results (UDR) System

The UDR system provides 30 embedded Python scripts that compute custom time-domain results inside OrcaFlex. These power all stress, force, and hydrodynamic calculations across the 184-floater array.

## Architecture

UDR scripts live in `C:\Coding\00_User_Defined_Results\` (each ending in `_udr.py`). They are embedded into every model during batch creation via:

```python
import ooe
ooe.implement_all_udrs_from_directory(
    input_model_path, output_model_path,
    udr_directory=r"C:\Coding\00_User_Defined_Results",
)
```

This reads each `_udr.py` file, builds an embedded UDR definition (script source stored in the model data), and sets `NumberOfUserDefinedResults` accordingly. **Source type is always `Embedded`** (not external file).

## UDR Categories

The 30 UDRs cover these calculation domains:

### Vessel Results (floaters)
- **Hydro loads**: Total Hydro Load Lz/Lx/Ly, wave (1st order), hydrostatic stiffness, added mass & damping components
- **Forces**: Connector forces (GX/GY/GZ, Lx/Ly/Lz) for FR/AF/PS/SB connections
- **Moments**: Connector moments, torsion moment
- **Stress**: Bending stress, bending stress with roll, torsion stress, von Mises combined stress, von Mises bending+torsion, von Mises full
- **Axial**: Axial compression stress, axial tension stress, axial compression force, axial tension force
- **Motion**: Rotation 1/2/3, relative pitch, relative torsion rotation
- **Position**: X/Y/Z coordinates, dynamic displacement

### Line Results (mooring lines)
- **Tension**: Effective tension at end A/B, total tension, wall tension
- **Geometry**: Curvature, bend radius, azimuth, declination
- **Stress**: Bending stress, torsion stress, von Mises stress at line ends

### General
- Simulation time, period tracking

## Entry Point Pattern

Every UDR script must define `UserDefinedResults(model)` returning a **tuple of dicts**:

```python
import numpy as np
import OrcFxAPI

def my_calculation(info):
    vessel = info.modelObject
    force = vessel.TimeHistory("Wave (1st order) Lz force", info.period, info.objectExtra)
    return force  # must be numpy array of length model.SampleCount(info.period)

def UserDefinedResults(model):
    return (
        {"ObjectType": OrcFxAPI.ObjectType.Vessel,
         "Name": "My Result Name",
         "Units": "FF",
         "TimeDomainFunction": my_calculation},
    )
```

### Required Dict Keys
| Key | Type | Description |
|-----|------|-------------|
| `ObjectType` | `OrcFxAPI.ObjectType` | Which object type this result applies to |
| `Name` | `str` | Display name in OrcaFlex results browser |
| `Units` | `str` | Unit specification string |
| `TimeDomainFunction` | callable | Function taking `info`, returning numpy array |

### Optional Dict Keys
| Key | Description |
|-----|-------------|
| `ObjectExtraFields` | Extra fields needed (`OrcFxAPI.ObjectExtraField`) |
| `LineResultPoints` | For Line objects: which arc length positions |
| `FrequencyDomainFunction` | For frequency domain calculations |
| `SuppressRangeJumps` | Suppress angle discontinuities in range graphs |

## The `info` Object

Passed to every `TimeDomainFunction`. Key attributes:

| Attribute | Description |
|-----------|-------------|
| `info.model` | The OrcaFlex `Model` object |
| `info.modelObject` | The specific object being calculated for |
| `info.period` | Period being evaluated — always pass through to `TimeHistory` |
| `info.objectExtra` | ObjectExtra context — always pass through for same-object calls |
| `info.params` | Free-text parameters string from GUI config |
| `info.modelFileName` | Path to model file |

## Key Calculation Patterns

### Pattern 1 — Bulk Extraction with GetMultipleTimeHistories

```python
specs = [OrcFxAPI.TimeHistorySpecification(vessel, var) for var in var_names]
values = OrcFxAPI.GetMultipleTimeHistories(specs, info.period)  # (N_timesteps, N_specs)
```

This is the preferred pattern — one call fetches all variables for all objects. Used by the contour postprocess PCA.

### Pattern 2 — Object Name Parsing (floater number extraction)

```python
name = str(info.modelObject.name)
digits = "".join(ch for ch in name if ch.isdigit())
floaternr = int(digits) if digits else int(name)
```

### Pattern 3 — Connector Collection by Name

```python
constraint_names = [
    f"{floaternr}_FR_1", f"{floaternr}_FR_2",
    f"{floaternr}_AF_1", f"{floaternr}_AF_2",
    f"{floaternr}_PS_1", f"{floaternr}_PS_2",
    f"{floaternr}_SB_1", f"{floaternr}_SB_2",
]
constraints = {}
for obj in model.objects:
    if obj.type == OrcFxAPI.ObjectType.Constraint and obj.name in constraint_names:
        # extract side and index from name
        ...
```

### Pattern 4 — Composing UDR Functions

```python
def von_mises_stress(info):
    bending = Bending_stress(info)
    torsion = Torsion_stress(info)
    return np.sqrt(bending**2 + 3 * torsion**2)
```

## Unit Code Reference

| Placeholder | Quantity |
|-------------|----------|
| `LL` | Length |
| `MM` | Mass |
| `TT` | Time |
| `FF` | Force |
| `$S` | Stress or pressure |
| `$E` | Energy |
| `$P` | Power |
| `deg` | Degrees (literal) |
| `""` | Dimensionless |
| `FF.LL` | Moment |
| `FF.LL^-2` | Stress/pressure (equiv. `$S`) |
| `MM.LL^-3` | Density |

## Common Pitfalls

- **Array length**: Return value MUST be `model.SampleCount(info.period)` — wrong length crashes OrcaFlex
- **ObjectExtra passthrough**: Always pass `info.objectExtra` when calling `TimeHistory` on `info.modelObject`
- **Period passthrough**: Always use `info.period` as-is
- **NaN propagation**: Root-finding/division can produce NaNs — always finalize with `np.nan_to_num(result, nan=0.0)`
- **Module reload**: Modules can't be re-imported in the same OrcaFlex session — restart for structural changes
- **Reset state**: UDR results unavailable when model is in reset state (script loads at statics start)

## Embedding Workflow

The embedding function `implement_all_udrs_from_directory`:
1. Reads each `*_udr.py` file from the UDR directory
2. Parses out the `UserDefinedResults(model)` function body
3. Opens the target `.dat` model
4. Sets `NumberOfUserDefinedResults` to the count of result dicts
5. Assigns names via `UserDefinedResultName[i]`
6. Sets `UserDefinedResultScript = combined_script`
7. Sets `UserDefinedResultScriptFileSource = "Embedded"`
8. Saves the modified model

## Cross-References

- [[synthesis/workflow-overview.md|Workflow Overview]] — where UDRs fit in Stage 1 batch creation
- [[synthesis/ooe-package.md|ooe Package]] — `ooe.model.embedded_udr`
- [[synthesis/constraint-systems.md|Constraint Systems]] — the constraint forces measured by UDRs
- Skills: `orcfxapi-udr` at `E:\Coding\.claude\skills\orcfxapi-udr\`
- Code: `C:\Coding\00_User_Defined_Results\` (30 `*_udr.py` files)
- OrcaFlex entities: UDR config lives on [[orcaflex/source-summaries/Generaldata.md|General data]]
