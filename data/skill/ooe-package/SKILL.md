---
name: ooe-package
description: Use the ooe pip-installable package (offshore operations engineering toolkit at E:/Coding/ooe) — install/import patterns, which subpackage to reach for a given task, and end-to-end recipes pulled from real entry-point scripts. Trigger when the user asks "import ooe", "where in ooe is X", builds a new entry-point script, or wires UDR/PCA loaders.
---

# ooe Package Skill

API + workflow guide for the `ooe` pip-installable package at `E:/Coding/ooe/`.
Distinct from the existing OrcFxAPI / domain skills:

- **Use this skill** for: importing `ooe.*`, deciding which subpackage owns a
  task, building or modifying an entry-point script, wiring the embedded UDR
  or PCA loaders, locating a function whose module you forgot.
- **Do not use** for: raw OrcFxAPI method signatures (→ `orcfxapi-reference`),
  constraint physics or stiffness matrices (→ `constraint-systems`),
  farm-creation API by model type (→ `floaterflex-farm-creator`), repo-level
  layout outside the package (→ `codebase-navigation`).

The single source of truth for "which module contains function X" is
`E:/Coding/ooe/README.md` — it has the full function index plus an
alphabetical lookup. Refer the user to it (or read it yourself) whenever the
question is "where does X live".

## Install & import

`pyproject.toml` lives in `E:/Coding/ooe/`. Standard editable install:

```
pip install -e E:/Coding/ooe
pip install -e E:/Coding/ooe[orcaflex]   # adds OrcFxAPI as an extra
pip install -e E:/Coding/ooe[dev]        # pytest, black, flake8, mypy
```

**Import pattern is deep-import by default.** `ooe/__init__.py` only
re-exports two embedded loaders:

```python
import ooe
ooe.implement_all_udrs_from_directory(...)
ooe.implement_all_postprocessing_from_directory(...)
```

Everything else needs an explicit `from ooe.<sub>.<module> import <name>`.
Three subpackages add a few re-exports at their `__init__.py`:

| Subpackage | Re-exports |
|---|---|
| `ooe.config` | `get_udr_directory`, `get_postprocess_directory`, `validate_directory`, plus 4 directory/pattern constants |
| `ooe.model` | `implement_all_udrs_from_directory`, `load_udr_definitions`, `configure_udr_selection` |
| `ooe.postprocess` | `implement_all_postprocessing_from_directory`, `load_postprocess_scripts`, `configure_postprocess_selection` |

`ooe.geometry`, `ooe.io`, `ooe.meshing`, `ooe.orcawave`, `ooe.viz` re-export
nothing.

## Subpackage cheat-sheet ("which module for which task")

| Task | Reach for |
|---|---|
| Set Hs / Tp / wave direction on a model | `ooe.model.farm_creator.set_wave_parameters`, `ooe.model.model_utilities.set_wave_direction` / `set_wave_conditions` |
| Build a floaterflex farm (basic) | `ooe.model.farm_creator.create_floaterflex_constraint_farm` |
| Build a floaterflex farm with Mode 9 polynomial constraints | `ooe.model.farm_creator.create_floaterflex_constraint_farm_mode9` |
| Sweep a Tp × Hs grid | `ooe.model.farm_creator.create_tp_hs_cases` |
| Apply / change constraint stiffness/damping | `ooe.model.constraint_systems.apply_stiffness_damping`, `change_constraint_stiffness_damping` |
| Default stiffness matrices | `ooe.model.constraint_systems.get_default_stiffness_matrices` (basic) / `get_default_floaterflex_stiffness_matrices` (floaterflex) |
| Mode 9 polynomial config | `ooe.config.mode9_config.*`, `ooe.model.mode9_constraints.*` |
| Vessel array creation | `ooe.model.vessel_creation.*` |
| Mooring lines / anchors / catenary | `ooe.model.mooring_systems.*` |
| Spring / bending / rotational connectors | `ooe.model.spring_connectors.*`, `ooe.model.connector_systems.*` |
| Pitch / roll damping | `ooe.model.pitch_damping.*`, `ooe.model.apply_roll_pitchdamping.*` |
| Load / save / clean a model | `ooe.model.model_utilities.load_or_create_model` / `save_model` / `clean_model_for_constraint_method`; `ooe.io.model_io.*` |
| Run statics / dynamics | `ooe.model.model_utilities.run_statics` / `run_dynamics` |
| Extend a `.sim` runtime | `ooe.model.simulation_extender.*` |
| Inject UDRs into a model | `ooe.implement_all_udrs_from_directory` (= `ooe.model.embedded_udr.implement_all_udrs_from_directory`) |
| Inject Post Calculation Action scripts | `ooe.implement_all_postprocessing_from_directory` (= `ooe.postprocess.embedded.implement_all_postprocessing_from_directory`) |
| Generate case names / preview output files | `ooe.config.case_naming.*` |
| Farm geometry constants (23×8, IC offsets, gap) | `ooe.config.farm_config.*` |
| Resolve UDR / PCA template directories | `ooe.config.defaults.*` |
| Output folder organisation (auto-detect project) | `ooe.io.output_folder.*` |
| Group simulations by Hs / Tp on disk | `ooe.io.simulation_organizer.*` |
| Bulk file iteration / timing decorator | `ooe.io.batch_processing.*` |
| GMSH meshing — floater / damping lid / boat landing | `ooe.meshing.floater_mesh.*`, `damping_lid.*`, `boat_landing.*` |
| OrcaWave model generation | `ooe.orcawave.generator.*` |
| External damping in OrcaWave | `ooe.orcawave.external_damping.add_damping_to_floaters` |
| Gap resonance frequencies | `ooe.orcawave.gap_resonance.gap_resonance_frequency` |
| Spatial contour / multi-variable contour batch | `ooe.postprocess.constraint_postprocess.process_multiple_simulation_lists`, `multi_variable_contourplot` |
| Polar max plots from models | `ooe.postprocess.constraint_postprocess.create_polar_max_plot_from_models` |
| Polar / RAO from models or sims | `ooe.postprocess.rao_analysis.create_polar_rao_from_models` / `create_polar_rao_from_single_sim` |
| RAO / response from time history | `ooe.postprocess.rao_analysis.create_rao` / `create_response` |
| JONSWAP spectrum | `ooe.postprocess.rao_analysis.jonswap_amplitude_spectrum` |
| Local IC forces / equilibrium check | `ooe.postprocess.local_ic_forces.*` |
| von Mises stress | `ooe.postprocess.von_mises.*` (`VonMisesStressCalculator`, `process_von_mises_stress`, `batch_process_von_mises_stress`) |
| Panel pressure (diffraction) | `ooe.postprocess.panel_pressure.*` |
| Line tensions | `ooe.postprocess.line_tension.*` |
| Equilibrium positions averaging | `ooe.postprocess.equilibrium.*` |
| Polar / spatial plots from CSV | `ooe.postprocess.polar_plots.*`, `ooe.postprocess.spatial_contour.*` |
| Plot styling (contour, polar, manager) | `ooe.viz.styling.*` |

## End-to-end recipes

The four recipes below are the patterns used by
`E:/Coding/scripts/create_project_batch.py` (the most-integrated entry-point
script — imports 6+ ooe modules). They are minimal but copy-pasteable.

### Recipe 1 — Create a Mode 9 floaterflex farm

```python
from ooe.model.farm_creator import (
    set_wave_parameters,
    create_floaterflex_constraint_farm_mode9,
)
from ooe.model.model_utilities import (
    load_or_create_model, set_wave_direction, clean_model_for_constraint_method,
)
from ooe.model.constraint_systems import get_default_floaterflex_stiffness_matrices
from ooe.config.farm_config import (
    N_FLOATERS_X, N_FLOATERS_Y,
    IC_X_SHORT, IC_Y_SHORT, IC_X_LONG, IC_Y_LONG, GAP_SIZE,
)

model = load_or_create_model(r"C:/01_Simulations/base.dat", verbose=False)
clean_model_for_constraint_method(model, verbose=False)
set_wave_parameters(model, hs=2.5, tp=3.75)
set_wave_direction(model, wave_direction_deg=30)
create_floaterflex_constraint_farm_mode9(
    model,
    polynomial_mode="up_to_3rd_order",
    n_floaters_x=N_FLOATERS_X, n_floaters_y=N_FLOATERS_Y,
    IC_x_short=IC_X_SHORT, IC_y_short=IC_Y_SHORT,
    IC_x_long=IC_X_LONG,   IC_y_long=IC_Y_LONG,
    gap_size=GAP_SIZE,
)
model.SaveData(r"C:/01_Simulations/case_with_mode9.dat")
```

### Recipe 2 — Generate a case filename for a Hs/Tp/Wdir combination

```python
from ooe.config.case_naming import (
    generate_custom_case_number, generate_case_filename,
)

case_no = generate_custom_case_number(wave_dir=30, seastate=1, prefix="3")
fname = generate_case_filename(
    case_number=case_no,
    wave_params={"hs": 2.5, "tp": 3.75, "water_depth": 23.8, "wdir": 30},
    extension="constraint_floaterflex_mode9",
)
```

### Recipe 3 — Inject UDRs into a saved model

```python
import ooe                                  # root-level re-export

ooe.implement_all_udrs_from_directory(
    input_model_path  = "model.dat",
    output_model_path = "model_with_udrs.dat",
    udr_directory     = r"E:/Coding/00_User_Defined_Results",
)
```

UDR scripts in that directory must end with `_udr.py`. The loader reads each
file, builds an embedded UDR definition, and writes a modified model to the
output path. See skill `orcfxapi-udr` for what a UDR script body should look
like.

### Recipe 4 — Inject Post Calculation Action (PCA) scripts

```python
import ooe

ooe.implement_all_postprocessing_from_directory(
    input_model_path      = "model_with_udrs.dat",
    output_model_path     = "model_final.dat",
    postprocess_directory = r"E:/Coding/01_postprocessing_templates",
)
```

PCA scripts in that directory must end with `_postprocess.py`. See skill
`orcfxapi-pca` for the script body conventions and `Execute(info)` entry
point.

### Recipe 5 — Pipeline: build → UDRs → PCAs → save

```python
import tempfile, shutil
from pathlib import Path
import ooe

UDR_DIR  = r"E:/Coding/00_User_Defined_Results"
PCA_DIR  = r"E:/Coding/01_postprocessing_templates"

def attach_udrs_and_pcas(model, final_path):
    """Save → inject UDRs → inject PCAs → land at final_path."""
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        a, b, c = td/"m.dat", td/"m_udrs.dat", td/"m_final.dat"
        model.SaveData(str(a))
        ooe.implement_all_udrs_from_directory(str(a), str(b), UDR_DIR)
        ooe.implement_all_postprocessing_from_directory(str(b), str(c), PCA_DIR)
        shutil.copy(str(c), final_path)
```

This mirrors the helper inside `scripts/create_project_batch.py`
(`apply_udrs_and_postprocessing_to_model`).

## Practical notes

- **Two `create_proxy_connector` definitions** in `ooe.model.constraint_systems`
  (lines 121 and 696). The second wins on import. Inspect both before depending
  on either.
- **Two `enviromental_conditions` definitions** (note misspelling) in
  `ooe.orcawave.generator` (lines 513 and 752). Same pattern.
- **`is_mode9_available`** exists in both `ooe.config.farm_config` and
  `ooe.model.constraint_systems`. They should agree; if not, prefer the
  `config` one as the gating check.
- **`get_case_number_from_wave_dir`** exists in both `ooe.config.case_naming`
  and `ooe.model.model_utilities`. Prefer `config.case_naming` for new code.
- **Stale egg-info** at `E:/Coding/ooe.egg-info/` was generated when
  `pyproject.toml` lived one directory up. If `import ooe` misbehaves,
  reinstall with `pip install -e E:/Coding/ooe` to refresh.
- The package depends on `numpy`, `pandas`, `matplotlib`. `OrcFxAPI` is
  optional but required for any `ooe.model.*`, most of `ooe.postprocess.*`, and
  `ooe.io.model_io`.

## Cross-reference

| Need | Skill / Wiki |
|---|---|
| OrcFxAPI method / enum / ObjectType signatures | `orcfxapi-reference` |
| Constraint physics / stiffness matrices | `constraint-systems` |
| Farm creation API by model type (basic/9/9B/E/10/11/12/13) | `floaterflex-farm-creator` |
| UDR script body conventions | `orcfxapi-udr` |
| PCA script body conventions | `orcfxapi-pca` |
| Plot styling, contour/polar presets | `orcaflex-visualization` |
| Output folder organisation | `organized-output-storage` |
| Case-name parsing | `simulation-naming` |
| Time history extraction | `timehistory-core` |
| Repo-level layout (folders outside the package) | `codebase-navigation` |
| Authoritative function-location lookup | `E:/Coding/ooe/README.md` (function index + alphabetical index) |
| [[synthesis/ooe-package.md|Wiki: ooe Package]] | Full subpackage cheat-sheet, 5 end-to-end recipes |
| [[synthesis/constraint-systems.md|Wiki: Constraint Systems]] | Model taxonomy, damping configs, FEM validation pipeline |
| [[synthesis/udr-system.md|Wiki: UDR System]] | 30-UDR catalog, embedding workflow, calculation patterns |
