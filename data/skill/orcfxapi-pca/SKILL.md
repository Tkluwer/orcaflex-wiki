---
name: orcfxapi-pca
description: OrcaFlex Post Calculation Action (PCA) embedded scripts — Execute(info) entry point for automated post-processing inside OrcaFlex's Python terminal after simulation. NOT for standalone Python scripts that import OrcFxAPI.
codebase_snapshot: 2026-04-10
---

# OrcaFlex Post Calculation Actions (PCA) Reference

Use this skill ONLY when the user writes scripts with `Execute(info)` that run inside OrcaFlex's embedded Python terminal as Post Calculation Actions. Triggers: PCA, post calculation action, `Execute(info)`, embedded postprocess script, "script that runs inside OrcaFlex after simulation". Do NOT use for standalone Python scripts that `import OrcFxAPI` and load `.sim` files.

## Which Skill to Use?

| If the user wants to... | Use skill |
|--------------------------|-----------|
| Write a standalone Python script that loads `.sim` files | `orcfxapi-reference` |
| Write a script that runs inside OrcaFlex after simulation (`Execute(info)`) | `orcfxapi-pca` |
| Write custom results for OrcaFlex's results browser (`UserDefinedResults(model)`) | `orcfxapi-udr` |

## Execution Environment

PCA scripts run inside OrcaFlex's **embedded Python terminal** AFTER analysis completes.

- **OrcFxAPI is globally available** — do **NOT** `import OrcFxAPI` (except inside `if __name__ == "__main__":` for standalone testing)
- Standard libs imported normally: `os`, `numpy`, `pandas`, `matplotlib`, `scipy`, `pathlib`
- **File I/O is allowed** — the primary purpose is generating output files (CSV, PNG, etc.)
- In-process Python actions execute **BEFORE** the simulation file is saved
- `print()` output goes to OrcaFlex's "external code output window"
- Progress reporting via `model.ReportActionProgress(text)` (visible in batch forms)
- Modules **cannot be re-imported** — restart OrcaFlex for structural changes
- Use `matplotlib.use('Agg')` before importing `pyplot` — no GUI backend in embedded terminal

### GUI Configuration

General data form → **Post calculation actions** page:
- **Run After**: after static analysis OR after dynamic analysis
- **Action Type**: "In-process Python" or "Command script"
- **Action Source**: "Embedded" or "External file"
- **Script file name** (external): full or relative path
- **Parameters**: text string → available as `info.params`
- **Skip Simulation File Save**: suppress `.sim` saving when all actions are Python-based (reduces storage/bandwidth)

### Execution Lifecycle

Analysis completes → embedded Python loaded → script imported → `Execute(info)` called → (.sim saved, unless "Skip Simulation File Save" is enabled)

For "Run After: statics" with a dynamic analysis: command script actions may not execute because the .sim file isn't saved until dynamics complete.

## Entry Point: `Execute(info)`

```python
def Execute(info):
    model = info.model
    # ... post-processing code ...
```

No return value required.

### `info` Object Attributes

| Attribute | Description |
|-----------|-------------|
| `info.model` | OrcaFlex `Model` instance with completed simulation results |
| `info.modelFileName` | Absolute path to simulation file (**NOT yet saved** at PCA runtime) |
| `info.modelDirectory` | Directory containing the model file |
| `info.params` | Parameters text from GUI configuration |

## Import Differences: PCA vs UDR vs Standalone

| Item | UDR Scripts | PCA Scripts | Standalone Scripts |
|------|------------|-------------|-------------------|
| `import OrcFxAPI` | YES (explicit) | **NO** (global) | YES |
| `import numpy` | YES | YES | YES |
| `import pandas` | Rarely | YES | YES |
| `import matplotlib` | No | YES (with `Agg`) | YES |
| Model access | `info.model` | `info.model` | `OrcFxAPI.Model(file)` |
| Entry point | `UserDefinedResults(model)` | `Execute(info)` | `__main__` block |
| Return value | numpy array | None | N/A |
| File I/O | No | Yes (primary purpose) | Yes |
| Runs when | On-demand (results request) | After analysis completes | Manual execution |

## Code Patterns

### Pattern 1: Basic Execute Boilerplate

```python
import os
from pathlib import Path

def Execute(info):
    model = info.model
    model_file = os.path.splitext(info.modelFileName)[0]
    outputFolder = Path(model_file)
    outputFolder.mkdir(parents=True, exist_ok=True)
    caseName = outputFolder.parts[-1]

    # ... analysis code here ...
```

### Pattern 2: Period Specification

```python
# Whole simulation (default)
period = OrcFxAPI.Period(OrcFxAPI.PeriodNum.WholeSimulation)

# Specified time range
period = OrcFxAPI.SpecifiedPeriod(0, 10800)

# Static state only (period=0 for static values)
static_values = OrcFxAPI.GetMultipleTimeHistories(specs, 0)  # returns shape (1, N_specs)

# Deprecated but still works
period = OrcFxAPI.pnWholeSimulation
```

### Pattern 3: Single-Object TimeHistory (multiple variables)

```python
period = OrcFxAPI.SpecifiedPeriod(0, 10800)
motions = model["VesselName"].TimeHistory(["Dynamic z", "Dynamic Ry", "Acceleration"], period)
# motions shape: (N_timesteps, 3)
dyn_z, dyn_ry, acc = motions[:, 0], motions[:, 1], motions[:, 2]
```

### Pattern 4: Bulk Extraction with GetMultipleTimeHistories

```python
period = OrcFxAPI.SpecifiedPeriod(0, 10800)
specs = [
    OrcFxAPI.TimeHistorySpecification(model[f"{body1}-{body2} Ax 1"], "Tension"),
    OrcFxAPI.TimeHistorySpecification(model[f"{body1}-{body2} Sheary 1"], "Length"),
    OrcFxAPI.TimeHistorySpecification(model[f"{body1}-{body2} Shearz 1"], "Length"),
]
values = OrcFxAPI.GetMultipleTimeHistories(specs, period)  # shape (N_timesteps, N_specs)
ax, sh, sz = values[:, 0], values[:, 1], values[:, 2]
```

### Pattern 5: Static Value Extraction (period=0)

```python
# Period=0 gives initial static values — returns shape (1, N_specs)
specs = [
    OrcFxAPI.TimeHistorySpecification(model["connector"], "Length"),
]
static = OrcFxAPI.GetMultipleTimeHistories(specs, 0)
initial_length = static[0, 0]  # Access with [0, col]

# Dynamic values are then deltas from static
dynamic_displacement = dynamic_length - initial_length
```

### Pattern 6: Farm Grid Iteration

```python
import numpy as np

n = 23   # subs in width direction
m = 8    # subs in length direction

M_heave = np.zeros((n, m))
M_pitch = np.zeros((n, m))

for j in range(m):
    for i in range(1, n + 1):
        body1 = f"{i + j * n}"

        period = OrcFxAPI.SpecifiedPeriod(0, 10800)
        motions = model[body1].TimeHistory(["Dynamic z", "Dynamic Ry"], period)
        dyn_z, dyn_ry = motions[:, 0], motions[:, 1]

        M_heave[i - 1, -j] = max(abs(dyn_z))
        M_pitch[i - 1, -j] = max(abs(dyn_ry))
```

### Pattern 7: RangeGraph Analysis

```python
def maxValue(line, var):
    return max(line.RangeGraph(var).Max)

line = model["Line1"]
maxTension = maxValue(line, "effective tension")
maxCurvature = maxValue(line, "curvature")
```

### Pattern 8: CSV Export with Pandas

```python
import pandas as pd

# Pre-allocate list instead of pd.concat in loop (much faster)
rows = []
for j in range(m):
    for i in range(1, n + 1):
        body = f"{i + j * n}"
        # ... compute results ...
        rows.append({"body": body, "max_heave": max_z, "max_pitch": max_ry})

results_df = pd.DataFrame(rows)
full_path = outputFolder / f"{caseName}_motions.csv"
results_df.to_csv(full_path, sep=';', index=False)
```

### Pattern 9: Matplotlib Contour/Heatmap Plots

```python
import matplotlib
matplotlib.use('Agg')  # MUST be before importing pyplot
import matplotlib.pyplot as plt

def save_plot(matrix, title, outputFolder, caseName, fileSuffix):
    fig, ax = plt.subplots()
    im = ax.contourf(matrix)
    ax.set_title(title)
    fig.colorbar(im)
    fig.savefig(outputFolder / f"{caseName}_{fileSuffix}.png", dpi=300, bbox_inches='tight')
    plt.close(fig)

save_plot(M_heave, 'Max abs Dynamic z', outputFolder, caseName, 'dyn_z')
```

### Pattern 10: Stress Interpolation from Lookup Tables

```python
import pandas as pd
from scipy.interpolate import interp1d

# Load external stress lookup CSV
axial_df = pd.read_csv(r'C:\path\to\Axial_stress.csv', delimiter=';')

def stress_interpolation(df, load_col, target_values):
    load_vals = df[load_col].values
    stress_vectors = df.iloc[:, 1:].values
    results = []
    for target in target_values:
        idx = np.searchsorted(load_vals, target) - 1
        idx = np.clip(idx, 0, len(load_vals) - 2)
        t = (target - load_vals[idx]) / (load_vals[idx + 1] - load_vals[idx])
        interp = stress_vectors[idx] + t * (stress_vectors[idx + 1] - stress_vectors[idx])
        results.append(interp)
    return np.array(results)
```

### Pattern 11: Von Mises Stress Calculation

```python
# Full 3D von Mises from 6-component stress vector [s11, s22, s33, s12, s23, s13]
stress = ax_stress + sh_stress + sz_stress + moment_stress  # shape (N, 6)
mises = np.sqrt(0.5 * ((stress[:, 0] - stress[:, 1])**2 +
                        (stress[:, 1] - stress[:, 2])**2 +
                        (stress[:, 2] - stress[:, 0])**2) +
                3 * (stress[:, 3]**2 + stress[:, 4]**2 + stress[:, 5]**2)) / 1e6
```

### Pattern 12: General Tags and Progress Reporting

```python
def Execute(info):
    model = info.model

    # Access general tags for metadata
    tags = model.general.tags
    for key in tags:
        print(f"{key}: {tags[key]}")

    # Report progress in batch forms
    model.ReportActionProgress("Extracting IC stresses...")
    # ... long computation ...
    model.ReportActionProgress("Generating plots...")
```

### Pattern 13: Standalone Testing with `__main__`

```python
def Execute(info):
    model = info.model
    # ... post-processing code ...

if __name__ == "__main__":
    import OrcFxAPI  # Only import when running standalone
    model = OrcFxAPI.Model("simulation.dat")
    model.RunSimulation()
    simName = "simulation.sim"
    model.ExecutePostCalculationActions(
        simName, OrcFxAPI.PostCalculationActionType.InProcPython
    )
```

### Pattern 14: Complete PCA Example (farm IC stress analysis)

```python
import os
import numpy as np
import pandas as pd
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Module-level configuration (set before Execute is called)
n = 23   # subs in width
m = 8    # subs in length

def save_plot(matrix, title, outputFolder, caseName, fileSuffix):
    fig, ax = plt.subplots()
    im = ax.contourf(matrix)
    ax.set_title(title)
    fig.colorbar(im)
    fig.savefig(outputFolder / f"{caseName}_{fileSuffix}.png", dpi=300, bbox_inches='tight')
    plt.close(fig)

def Execute(info):
    model = info.model
    model_file = os.path.splitext(info.modelFileName)[0]
    outputFolder = Path(model_file)
    outputFolder.mkdir(parents=True, exist_ok=True)
    caseName = outputFolder.parts[-1]

    model.ReportActionProgress("Processing vessel motions...")

    period = OrcFxAPI.SpecifiedPeriod(0, 10800)
    M_heave = np.zeros((n, m))
    rows = []

    for j in range(m):
        for i in range(1, n + 1):
            body = f"{i + j * n}"
            motions = model[body].TimeHistory(["Dynamic z", "Dynamic Ry"], period)
            max_z = max(abs(motions[:, 0]))
            max_ry = max(abs(motions[:, 1]))
            M_heave[i - 1, -j] = max_z
            rows.append({"body": body, "max_heave": max_z, "max_pitch": max_ry})

    save_plot(M_heave, 'Max abs Dynamic z', outputFolder, caseName, 'dyn_z')

    results_df = pd.DataFrame(rows)
    results_df.to_csv(outputFolder / f"{caseName}_motions.csv", sep=';', index=False)

    model.ReportActionProgress("Done.")
```

## PostCalculationActionType Enum (for standalone testing)

```python
OrcFxAPI.PostCalculationActionType.InProcPython   # In-process Python action
OrcFxAPI.PostCalculationActionType.CmdScript       # Command script action
```

## Production PCA Examples

Three production PCAs are embedded in every batch model at `C:\Coding\01_postprocessing_templates\`:

### contour_plot_postprocess.py (Stage 2)
- Extracts 5 variables (Von Mises Full, Bending stress With Roll, Hydro Lz Force, Torsion moment, Torsion Stress) via `GetMultipleTimeHistories()` for all 184 floaters
- Computes `np.abs(values).max()` and time-at-max per floater
- Assembles 8x23 matrices, saves CSV (`;` delimiter) + contour PNG (300 DPI, 4:1 aspect ratio)
- Uses Windows extended-length paths (`\\?\`) for paths > 260 chars

### IC_displacement_postprocess.py (Stage 3)
- Parses wave params from filename, reads Stage 2 CSVs to find critical floater + t_max
- Extracts IC displacements (24 cols), hydro/inertia loads (25 cols), IC constraint forces (24 cols) via `GetMultipleTimeHistories()`
- Assembles a fixed 111-column CSV row per variable
- Calls `ledger.mark_success()` or `ledger.mark_failed()` to update the simulation ledger

### post_statics_hook.py (Post-Statics Hook)
- Embedded with `RunAfterStatics=Yes` — runs after static equilibrium
- Handles both batch-registered cases (calls `mark_running()` then `mark_statics_done()`) and unregistered hand-copied cases (self-registers via `ensure_registered()`)
- Source: `C:\Coding\01_postprocessing_templates\post_statics_hook.py`

## Common Pitfalls

- **Do NOT `import OrcFxAPI`** in PCA scripts — it is globally available; importing may cause issues. Only import inside `if __name__ == "__main__":` for standalone testing.
- **`GetMultipleTimeHistories` with period=0** returns shape `(1, N_specs)` not `(N_specs,)` — access with `[0, col]`
- **`info.modelFileName`** refers to a file that has **NOT yet been saved** at PCA runtime
- **`matplotlib.use('Agg')`** must be called BEFORE `import matplotlib.pyplot` — no GUI backend in the embedded terminal
- **`pd.concat` in loops is slow** — pre-allocate a list of dicts, call `pd.DataFrame(rows)` once at the end
- **Module-level variables** (`n`, `m`, stiffness values) must be set before `Execute` is called — they act as configuration
- **Module reload**: modules can't be re-imported in the same OrcaFlex session — restart OrcaFlex for structural changes
- **Windows path length**: paths exceeding 260 characters may fail — consider shorter output folder names

## Cross-References

- `orcfxapi-reference` — standalone OrcFxAPI Python API for scripts that run outside OrcaFlex
- `orcfxapi-udr` — User Defined Results scripts (UserDefinedResults entry point, different from PCA)
- `organized-output-storage` — output folder organization patterns
- `simulation-naming` — parsing wave parameters from model filenames
- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — the 3-stage pipeline (Stages 2 & 3 are PCAs)
- [[synthesis/logging-architecture.md|Wiki: Logging Architecture]] — simulation ledger hooks invoked by PCAs
- [[synthesis/ooe-package.md|Wiki: ooe Package]] — `ooe.postprocess.embedded` PCA loader
