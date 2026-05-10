# Workflow Overview — 3-Stage Simulation Pipeline

The complete pipeline for offshore floating array (23x8 = 184 floaters) wave load simulations: batch creation, contour postprocessing, and IC displacement analysis. Everything lives under `C:\Hydro\{PROJECT}\` (e.g. `C:\Hydro\DUA\`).

```
Stage 1: create_project_batch.py     (CLI script)
           ↓  generates .dat files
[OrcaFlex runs simulation on each .dat]
           ↓  triggers embedded PCAs
Stage 2: contour_plot_postprocess    (PCA — Execute(info))
           ↓  writes CSVs to csv_FLO/
Stage 3: IC_displacement_postprocess (PCA — Execute(info))
           ↓  writes IC_Analysis CSVs + marks ledger SUCCESS
```

## Project Directory Structure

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

## Stage 1 — Batch Creation

**Script**: `C:\Coding\scripts\create_project_batch.py` — standalone CLI script.

### What it does
1. Validates project structure (`inp/`, `sim/`, `log/` folders present)
2. Finds first `.dat` file in `inp/` as the base model
3. Extracts water depth from filename via `WD{depth}` regex
4. Loads model via `ooe.model.model_utilities.load_or_create_model()`
5. Cleans any existing springs/constraints
6. Applies **Mode 9b polynomial constraints** with velocity damping (cz=5 vertical shear, torsion=15.0)
7. Embeds all UDRs from `C:\Coding\00_User_Defined_Results\` via `implement_all_udrs_from_directory()`
8. Embeds all PCAs from `C:\Coding\01_postprocessing_templates\` via `implement_all_postprocessing_from_directory()`
9. Embeds `post_statics_hook.py` as a RunAfterStatics=Yes PCA
10. Generates all wave parameter combinations: `len(seastates) × len(directions)` cases
11. For each case: updates wave parameters only, saves to `sim/B{XX}/`, registers as PENDING in ledger
12. Writes batch audit log to `log/batch_creation_log.txt`

### Defaults
```python
DEFAULT_POLYNOMIAL_MODE  = "up_to_3rd_order"
```

### Output filename pattern
```
{CASE_ID}_WD{wd}_Hs{hs}_Tp{tp}_Wdir{wdir}_Cd000_Cs000_const_floflex_m9.dat
```

## Stage 2 — Contour Postprocessing

**Script**: `C:\Coding\01_postprocessing_templates\contour_plot_postprocess.py`
**Entry point**: `Execute(info)` — OrcaFlex PCA, runs automatically after simulation completes.

### What it does
1. Extracts project code from model file path
2. Creates output subfolders (`csv_FLO/{var}/`, `plt_FLO/{var}/`)
3. For each of N variables:
   - Builds `TimeHistorySpecification` for all 184 floaters
   - Fetches all time histories in one batch call (`OrcFxAPI.GetMultipleTimeHistories()`)
   - Computes `np.abs(values).max()` and time-at-max per floater
   - Assembles 8x23 matrix of max values
   - Saves CSV (`;` delimiter) and contour PNG (300 DPI)

### CSV output schema (184 rows, one per floater)
```
Floater | Row | Column | Max_{variable} | Max_{variable}_Time_s | t_start | t_end
```

Variables are sanitized for filesystem use: spaces/brackets become underscores.

## Stage 3 — IC Displacement Analysis

**Script**: `C:\Coding\01_postprocessing_templates\IC_displacement_postprocess.py`
**Entry point**: `Execute(info)` — OrcaFlex PCA, runs after Stage 2.

### What it does
1. Parses wave parameters (WD, Hs, Tp, Wdir) from model filename via regex
2. Reads Stage 2 CSVs from `csv_FLO/{variable}/` to find critical floater (max stress) and t_max per variable
3. For the critical floater at t_max, extracts via `GetMultipleTimeHistories()`:
   - **IC displacements**: change in position from t=0 to t_max for 4 IC sides x 2 connections x 3 axes = 24 cols
   - **Hydro/inertia loads + rotations**: global & local forces/moments, vessel rotations = 25 cols
   - **IC constraint forces**: in-frame GX/GY/GZ for 4 sides x 2 connections = 24 cols
4. Assembles one row per variable into fixed 111-column CSV
5. Marks ledger SUCCESS (or FAILED with error message)

### Output files
- `C:\Hydro\{PROJECT}\csv_FLO\loadcases\IC_Analysis_{case_name}.csv` — 1 row per variable
- `C:\Hydro\{PROJECT}\csv_FLO\loadcases\IC_Analysis_{case_name}.log` — processing details

## Farm Configuration

Defined in `ooe.config.farm_config`:
```python
N_FLOATERS_X  = 23        # columns
N_FLOATERS_Y  = 8         # rows
FLOATER_LENGTH = 9.94     # m
FLOATER_WIDTH  = 2.34     # m
IC_X_SHORT    = 4.97      # FR-AF connection X offset (m) = LENGTH/2
IC_Y_SHORT    = 0.93      # FR-AF connection Y offset (m) = WIDTH/2 - 0.24
IC_X_LONG     = 4.73      # PS-SB connection X offset (m) = LENGTH/2 - 0.24
IC_Y_LONG     = 1.17      # PS-SB connection Y offset (m) = WIDTH/2
GAP_SIZE      = 0.30      # Inter-floater gap (m)
```

## Simulation Lifecycle (Ledger States)

```
PENDING → RUNNING → SUCCESS
                 ↘ FAILED
```

- `PENDING`: set by `create_project_batch.py` at case creation
- `RUNNING`: set by `post_statics_hook.py` when OrcaFlex starts the simulation (absorbed from removed pre_run_hook)
- `SUCCESS` / `FAILED`: set by `IC_displacement_postprocess.py`

## Key ooe Functions Used

| Function | Module |
|---|---|
| `load_or_create_model()` | `ooe.model.model_utilities` |
| `clean_model_for_constraint_method()` | `ooe.model.model_utilities` |
| `set_wave_parameters()` | `ooe.model.farm_creator` |
| `set_wave_direction()` | `ooe.model.model_utilities` |
| `setup_mode9_constraint_farm()` | `ooe.model.mode9_constraints` |
| `get_default_floaterflex_stiffness_matrices()` | `ooe.model.constraint_systems` |
| `implement_all_udrs_from_directory()` | `ooe.model.embedded_udr` |
| `implement_all_postprocessing_from_directory()` | `ooe.postprocess.embedded` |
| `generate_case_filename()` | `ooe.config.case_naming` |
| `register_case()` | `shared.simulation_ledger` |

## Cross-References

- [[synthesis/constraint-systems.md|Constraint Systems]] — physics behind Mode 9 constraints used in Stage 1
- [[synthesis/udr-system.md|UDR System]] — the 30 UDRs embedded in Stage 1
- [[synthesis/logging-architecture.md|Logging Architecture]] — the ledger and batch audit log
- [[synthesis/ooe-package.md|ooe Package]] — detailed API for all ooe functions listed above
- Skill: `workflow-overview` at `E:\Coding\.claude\skills\workflow-overview\`
