---
name: workflow-overview
description: Complete 3-stage offshore floating array simulation workflow — batch creation, contour postprocessing, IC displacement analysis. Use when asked about how simulations are set up, run, or post-processed.
triggers:
  - workflow
  - batch creation
  - postprocessing
  - simulation pipeline
  - IC analysis
  - contour plot
---

# Offshore Floating Array Simulation Workflow

This is a 3-stage pipeline for generating and post-processing OrcaFlex wave load simulations on a 23×8 floating array.

```
Stage 1: create_project_batch.py    (CLI script)
           ↓  generates .dat files
[OrcaFlex runs simulation on each file]
           ↓  triggers embedded PCAs
Stage 2: contour_plot_postprocess.py   (PCA — Execute(info))
           ↓  writes CSVs to csv_FLO/
Stage 3: IC_displacement_postprocess.py  (PCA — Execute(info))
           ↓  writes IC_Analysis CSVs + marks ledger SUCCESS
```

---

## Project Directory Structure

All project data lives under `C:\Hydro\{PROJECT}\` (e.g. `C:\Hydro\DUA\`).

```
C:\Hydro\{PROJECT}\
  inp\                        # Base input model files (.dat)
  sim\B{XX}\                  # Generated simulation files, one subfolder per batch
  log\
    batch_creation_log.txt    # Audit trail for batch runs
  csv_FLO\
    {Variable_Name}\          # Per-variable CSVs from Stage 2 (184 rows each)
    loadcases\                # IC_Analysis CSVs + .log files from Stage 3
  plt_FLO\
    {Variable_Name}\          # Contour PNGs from Stage 2
```

The 3-letter project code (e.g. `DUA`) is extracted from the folder name. Case IDs are `{PROJECT}{###}` (e.g. `DUA001`, `DUA002`).

---

## Stage 1 — Batch Creation

**Script**: `C:\Coding\scripts\create_project_batch.py`  
**Run**: standalone CLI script

### What it does
1. Validates project structure (`inp/`, `sim/`, `log/` folders present)
2. Finds first `.dat` file in `inp/` as the base model
3. Extracts water depth from filename via `WD{depth}` regex
4. Loads the model via `ooe.model.model_utilities.load_or_create_model()`
5. Cleans any existing springs/constraints
6. Applies **Mode 9b polynomial constraints** with velocity damping (cz=5 vertical shear [2,2], torsion=15.0)
7. Embeds all UDRs from `C:\Coding\00_User_Defined_Results\` via `implement_all_udrs_from_directory()`
8. Embeds all PCAs from `C:\Coding\01_postprocessing_templates\` via `implement_all_postprocessing_from_directory()`
9. Embeds `post_statics_hook.py` as a RunAfterStatics=Yes PCA
10. Generates all wave parameter combinations: `len(seastates) × len(directions)` cases
11. For each case: updates wave parameters only, saves to `sim/B{XX}/`, registers as PENDING in ledger
12. Writes batch audit log to `log/batch_creation_log.txt`

### Defaults
```python
DEFAULT_SEASTATE_DATA    = {1: {'tp': 4.25, 'hs': 1.67}}
DEFAULT_WAVE_DIRECTIONS  = [0, 30, 60, 90]
DEFAULT_WATER_DEPTH      = 23.8  # metres
DEFAULT_POLYNOMIAL_MODE  = "up_to_3rd_order"
```

### Output filename pattern
```
{CASE_ID}_WD{wd}_Hs{hs}_Tp{tp}_Wdir{wdir}_Cd000_Cs000_const_floflex_m9.dat
Example: DUA001_WD23.8_Hs1.67_Tp4.25_Wdir000_Cd000_Cs000_const_floflex_m9.dat
```

### Key ooe functions used
| Function | Module |
|---|---|
| `load_or_create_model()` | `ooe.model.model_utilities` |
| `clean_model_for_constraint_method()` | `ooe.model.model_utilities` |
| `set_wave_parameters()` | `ooe.model.farm_creator` |
| `set_wave_direction()` | `ooe.model.model_utilities` |
| `setup_mode9_constraint_farm()` | `ooe.model.mode9_constraints` |
| `get_mode9_constants()` | `ooe.model.mode9_constraints` |
| `get_default_floaterflex_stiffness_matrices()` | `ooe.model.constraint_systems` |
| `implement_all_udrs_from_directory()` | `ooe.model.embedded_udr` |
| `implement_all_postprocessing_from_directory()` | `ooe.postprocess.embedded` |
| `generate_case_filename()` | `ooe.config.case_naming` |
| `generate_custom_case_number()` | `ooe.config.case_naming` |
| `register_case()` | `shared.simulation_ledger` |

---

## Stage 2 — Contour Postprocessing

**Script**: `C:\Coding\01_postprocessing_templates\contour_plot_postprocess.py`  
**Entry point**: `Execute(info)` — OrcaFlex PCA, runs automatically after simulation completes

### What it does
1. Extracts project code from model file path
2. Creates output subfolders (`csv_FLO/{var}/`, `plt_FLO/{var}/`)
3. For each of 5 default variables:
   - Builds `TimeHistorySpecification` for all 184 floaters
   - Fetches all time histories in one batch call (`OrcFxAPI.GetMultipleTimeHistories()`)
   - Computes `np.abs(values).max()` and time-at-max per floater
   - Assembles 8×23 matrix of max values
   - Saves CSV (`;` delimiter) and contour PNG (300 DPI)

### Default variables
```python
DEFAULT_VARIABLE_SPECS = [
    ("Von Mises Full",          "MPa"),
    ("Bending stress With Roll","MPa"),
    ("Hydro Lz Force",          "kN"),
    ("Torsion moment",          "kNm"),
    ("Torsion Stress",          "MPa"),
]
```

### CSV output schema (184 rows, one per floater)
```
Floater | Row | Column | Max_{variable} | Max_{variable}_Time_s | t_start | t_end
```

### Key details
- Variable names are sanitized for filesystem use (spaces/brackets → underscores)
- Uses Windows extended-length paths (`\\?\`) for paths > 260 chars
- Aspect ratio per cell: 4:1 (width:height) for contour plots

---

## Stage 3 — IC Displacement Analysis

**Script**: `C:\Coding\01_postprocessing_templates\IC_displacement_postprocess.py`  
**Entry point**: `Execute(info)` — OrcaFlex PCA, runs after Stage 2

### What it does
1. Parses wave parameters (WD, Hs, Tp, Wdir) from model filename via regex
2. Reads Stage 2 CSVs from `csv_FLO/{variable}/` to find critical floater (max stress) and t_max per variable
3. For the critical floater at t_max, extracts via `GetMultipleTimeHistories()`:
   - **IC displacements**: Δposition from t=0 to t_max for 4 IC sides × 2 connections × 3 axes = 24 cols
   - **Hydro/inertia loads + rotations**: global & local forces/moments, vessel rotations = 25 cols
   - **IC constraint forces**: in-frame GX/GY/GZ for 4 sides × 2 connections = 24 cols
4. Assembles one row per variable into fixed 111-column CSV
5. Marks ledger SUCCESS (or FAILED with error message)

### Output column schema (111 columns total)
```
Meta (6):      UDR_Name, Floater_Number, Floater_Row, Floater_Col, Time_Instance, Max_UDR_Value
Wave (4):      WD, Hs, Tp, Wdir
IC disp (24):  SB_1/2_dX/Y/Z, AF_1/2_dX/Y/Z, PS_1/2_dX/Y/Z, FR_1/2_dX/Y/Z
Hydro (25):    Hydro/Total Gx/Gy/Gz Force+Moment, rotations 1/2/3,
               Hydro/Total Lx/Ly/Lz Force+Moment, Relative_Torsion_Rotation
IC forces(24): FR/AF/PS/SB _1/2 GX/GY/GZ
```

### IC geometry constants (from `ooe.config.farm_config`)
```python
IC_X_SHORT = 4.97   # FR/AF connection X offset (m)
IC_Y_SHORT = 0.93   # FR/AF connection Y offset (m)
IC_X_LONG  = 4.73   # PS/SB connection X offset (m)
IC_Y_LONG  = 1.17   # PS/SB connection Y offset (m)
GAP_SIZE   = 0.30   # Inter-floater gap (m)
```

### Output files
- `C:\Hydro\{PROJECT}\csv_FLO\loadcases\IC_Analysis_{case_name}.csv` — 1 row per variable (typically 5–6 rows)
- `C:\Hydro\{PROJECT}\csv_FLO\loadcases\IC_Analysis_{case_name}.log` — processing details

---

## Farm Configuration Constants

Defined in `ooe.config.farm_config`:

```python
N_FLOATERS_X  = 23        # columns
N_FLOATERS_Y  = 8         # rows
FLOATER_LENGTH = 9.94     # m
FLOATER_WIDTH  = 2.34     # m
```

---

## Simulation Lifecycle (ledger states)

```
PENDING → RUNNING → SUCCESS
                 ↘ FAILED
```

- `PENDING`: set by `create_project_batch.py` at case creation via `register_case()`
- `RUNNING`: set by `post_statics_hook.py` (calls `mark_running()` before statics) when OrcaFlex starts the simulation
- `statics_end_time` is a **timestamp column** set by `post_statics_hook.py` via `mark_statics_done()` after static equilibrium — NOT a status value
- `SUCCESS` / `FAILED`: set by `IC_displacement_postprocess.py` via `mark_success()` / `mark_failed()`

`post_statics_hook.py` handles both batch-registered and unregistered (hand-copied `.dat`/`.sim`) cases, self-registering unregistered cases via `ensure_registered()` with wave params extracted from the live model.

## Cross-References

- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — the 3-stage pipeline documented in the synthesis wiki
- [[synthesis/logging-architecture.md|Wiki: Logging Architecture]] — 3-tier logging system, ledger schema, health reports
- [[synthesis/constraint-systems.md|Wiki: Constraint Systems]] — the constraint models applied in Stage 1
- [[synthesis/ooe-package.md|Wiki: ooe Package]] — the Python package powering all 3 stages
- Skill: `logging-architecture` — simulation ledger API, hooks, health reports
- Skill: `constraint-systems` — constraint model taxonomy and physics
- Skill: `orcfxapi-pca` — PCA scripting patterns used in Stages 2 & 3
