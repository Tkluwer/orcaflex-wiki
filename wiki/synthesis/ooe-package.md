# ooe Package

The `ooe` (offshore operations engineering) pip-installable package at `E:\Coding\ooe\` — the core Python library for building, configuring, and post-processing OrcaFlex simulations.

## Install & Import

```bash
pip install -e E:/Coding/ooe
pip install -e E:/Coding/ooe[orcaflex]   # adds OrcFxAPI as an extra
pip install -e E:/Coding/ooe[dev]        # pytest, black, flake8, mypy
```

**Deep import by default.** `ooe/__init__.py` only re-exports two embedded loaders:

```python
import ooe
ooe.implement_all_udrs_from_directory(...)
ooe.implement_all_postprocessing_from_directory(...)
```

Everything else uses `from ooe.<sub>.<module> import <name>`.

Three subpackages add re-exports at their `__init__.py`:

| Subpackage | Re-exports |
|---|---|
| `ooe.config` | `get_udr_directory`, `get_postprocess_directory`, `validate_directory`, 4 directory/pattern constants |
| `ooe.model` | `implement_all_udrs_from_directory`, `load_udr_definitions`, `configure_udr_selection` |
| `ooe.postprocess` | `implement_all_postprocessing_from_directory`, `load_postprocess_scripts`, `configure_postprocess_selection` |

## Subpackage Cheat-Sheet

### ooe.model — Simulation construction
| Task | Module |
|---|---|
| Set wave parameters | `ooe.model.farm_creator.set_wave_parameters` |
| Set wave direction | `ooe.model.model_utilities.set_wave_direction` |
| Build basic FloaterFlex farm | `ooe.model.farm_creator.create_floaterflex_constraint_farm` |
| Build Mode 9 constraint farm | `ooe.model.farm_creator.create_floaterflex_constraint_farm_mode9` |
| Sweep Tp x Hs grid | `ooe.model.farm_creator.create_tp_hs_cases` |
| Apply constraint stiffness/damping | `ooe.model.constraint_systems.apply_stiffness_damping` |
| Default stiffness matrices | `ooe.model.constraint_systems.get_default_floaterflex_stiffness_matrices` |
| Mode 9 polynomial config | `ooe.config.mode9_config`, `ooe.model.mode9_constraints` |
| VDS creation | `ooe.model.variable_data_source.create_python_variable_data_source` |
| Vessel array creation | `ooe.model.vessel_creation` |
| Mooring lines / anchors | `ooe.model.mooring_systems` |
| Spring / connector systems | `ooe.model.spring_connectors`, `ooe.model.connector_systems` |
| Pitch/roll damping | `ooe.model.pitch_damping`, `ooe.model.apply_roll_pitchdamping` |
| Model I/O | `ooe.model.model_utilities.load_or_create_model` / `save_model` / `clean_model_for_constraint_method` |
| Run statics/dynamics | `ooe.model.model_utilities.run_statics` / `run_dynamics` |
| Extend simulation runtime | `ooe.model.simulation_extender` |
| Inject UDRs | `ooe.model.embedded_udr.implement_all_udrs_from_directory` |

### ooe.postprocess — Result extraction & plotting
| Task | Module |
|---|---|
| Inject PCA scripts | `ooe.postprocess.embedded.implement_all_postprocessing_from_directory` |
| Spatial contour batch | `ooe.postprocess.constraint_postprocess.process_multiple_simulation_lists` |
| Multi-variable contour | `ooe.postprocess.constraint_postprocess.multi_variable_contourplot` |
| Polar max from models | `ooe.postprocess.constraint_postprocess.create_polar_max_plot_from_models` |
| Polar/RAO from sims | `ooe.postprocess.rao_analysis.create_polar_rao_from_models` |
| JONSWAP spectrum | `ooe.postprocess.rao_analysis.jonswap_amplitude_spectrum` |
| Local IC forces | `ooe.postprocess.local_ic_forces` |
| Von Mises stress | `ooe.postprocess.von_mises.VonMisesStressCalculator` |
| Panel pressure | `ooe.postprocess.panel_pressure` |
| Line tensions | `ooe.postprocess.line_tension` |
| Equilibrium positions | `ooe.postprocess.equilibrium` |
| Polar/spatial from CSV | `ooe.postprocess.polar_plots`, `ooe.postprocess.spatial_contour` |

### ooe.config — Configuration & naming
| Task | Module |
|---|---|
| Case name generation | `ooe.config.case_naming.generate_case_filename` / `generate_custom_case_number` |
| Farm geometry constants | `ooe.config.farm_config` (N_FLOATERS_X, IC offsets, gap size) |
| UDR/PCA directory resolution | `ooe.config.defaults` |
| Mode 9 polynomial coefficients | `ooe.config.mode9_config` |

### ooe.meshing — GMSH mesh generation
| Task | Module |
|---|---|
| Floater interior panels | `ooe.meshing.floater_mesh.generate_interior_surface_panels` |
| Damping lid mesh | `ooe.meshing.damping_lid.generate_array_damping_lid` |
| Boat landing mesh | `ooe.meshing.boat_landing` |

### ooe.orcawave — Diffraction model generation
| Task | Module |
|---|---|
| Create floater array | `ooe.orcawave.generator.create_floater_array` |
| Add connectors | `ooe.orcawave.generator.add_diffraction_connectors` |
| Set wave conditions | `ooe.orcawave.generator.enviromental_conditions` |
| Add damping to floaters | `ooe.orcawave.external_damping.add_damping_to_floaters` |
| Gap resonance frequency | `ooe.orcawave.gap_resonance.gap_resonance_frequency` |

### ooe.io — File I/O & organization
| Task | Module |
|---|---|
| Output folder organization | `ooe.io.output_folder` |
| Simulation grouping | `ooe.io.simulation_organizer` |
| Bulk file iteration | `ooe.io.batch_processing` |
| Model file I/O | `ooe.io.model_io` |

### ooe.viz — Visualization styling
| Task | Module |
|---|---|
| Plot presets | `ooe.viz.styling` (contour, polar, manager) |

## End-to-End Recipes

### Recipe 1 — Create a Mode 9 FloaterFlex Farm

```python
from ooe.model.farm_creator import set_wave_parameters, create_floaterflex_constraint_farm_mode9
from ooe.model.model_utilities import load_or_create_model, set_wave_direction, clean_model_for_constraint_method
from ooe.model.constraint_systems import get_default_floaterflex_stiffness_matrices
from ooe.config.farm_config import N_FLOATERS_X, N_FLOATERS_Y, IC_X_SHORT, IC_Y_SHORT, IC_X_LONG, IC_Y_LONG, GAP_SIZE

model = load_or_create_model(r"C:/01_Simulations/base.dat", verbose=False)
clean_model_for_constraint_method(model, verbose=False)
set_wave_parameters(model, hs=2.5, tp=3.75)
set_wave_direction(model, wave_direction_deg=30)
create_floaterflex_constraint_farm_mode9(
    model, polynomial_mode="up_to_3rd_order",
    n_floaters_x=N_FLOATERS_X, n_floaters_y=N_FLOATERS_Y,
    IC_x_short=IC_X_SHORT, IC_y_short=IC_Y_SHORT,
    IC_x_long=IC_X_LONG, IC_y_long=IC_Y_LONG, gap_size=GAP_SIZE,
)
model.SaveData(r"C:/01_Simulations/case_with_mode9.dat")
```

### Recipe 2 — Generate a Case Filename

```python
from ooe.config.case_naming import generate_custom_case_number, generate_case_filename

case_no = generate_custom_case_number(wave_dir=30, seastate=1, prefix="3")
fname = generate_case_filename(
    case_number=case_no,
    wave_params={"hs": 2.5, "tp": 3.75, "water_depth": 23.8, "wdir": 30},
    extension="constraint_floaterflex_mode9",
)
```

### Recipe 3 — Inject UDRs into a Model

```python
import ooe

ooe.implement_all_udrs_from_directory(
    input_model_path  = "model.dat",
    output_model_path = "model_with_udrs.dat",
    udr_directory     = r"E:/Coding/00_User_Defined_Results",
)
```

### Recipe 4 — Inject PCA Scripts

```python
import ooe

ooe.implement_all_postprocessing_from_directory(
    input_model_path      = "model_with_udrs.dat",
    output_model_path     = "model_final.dat",
    postprocess_directory = r"E:/Coding/01_postprocessing_templates",
)
```

### Recipe 5 — Full Pipeline: Build -> UDRs -> PCAs -> Save

```python
import tempfile, shutil
from pathlib import Path
import ooe

UDR_DIR = r"E:/Coding/00_User_Defined_Results"
PCA_DIR = r"E:/Coding/01_postprocessing_templates"

def attach_udrs_and_pcas(model, final_path):
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        a, b, c = td/"m.dat", td/"m_udrs.dat", td/"m_final.dat"
        model.SaveData(str(a))
        ooe.implement_all_udrs_from_directory(str(a), str(b), UDR_DIR)
        ooe.implement_all_postprocessing_from_directory(str(b), str(c), PCA_DIR)
        shutil.copy(str(c), final_path)
```

## Practical Notes

- **Duplicate function definitions** exist in `ooe.model.constraint_systems` (`create_proxy_connector` at lines 121 and 696) and `ooe.orcawave.generator` (`enviromental_conditions` at lines 513 and 752). The second definition wins on import.
- **`is_mode9_available`** exists in both `ooe.config.farm_config` and `ooe.model.constraint_systems`. Prefer `config.farm_config` as the gating check.
- **Stale egg-info** at `E:/Coding/ooe.egg-info/` may cause import issues. Reinstall with `pip install -e E:/Coding/ooe` to refresh.
- Dependencies: `numpy`, `pandas`, `matplotlib`. `OrcFxAPI` is optional but required for `ooe.model.*`, most of `ooe.postprocess.*`, and `ooe.io.model_io`.

## Cross-References

- [[synthesis/workflow-overview.md|Workflow Overview]] — how ooe functions are used in the pipeline
- [[synthesis/constraint-systems.md|Constraint Systems]] — physics behind the constraint functions
- [[synthesis/udr-system.md|UDR System]] — the UDRs injected via `implement_all_udrs_from_directory`
- Skill: `ooe-package` at `E:\Coding\.claude\skills\ooe-package\`
- Authoritative function index: `E:/Coding/ooe/README.md`
