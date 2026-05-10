---
name: logging-architecture
description: Three-tier logging architecture for the offshore simulation workflow — batch audit log, SQLite state machine, and runtime Python logging. Use when asked about logs, ledger, health reports, or how simulation status is tracked.
triggers:
  - logging
  - ledger
  - health report
  - simulation status
  - batch log
  - log file
---

# Logging Architecture

The workflow uses three distinct, non-overlapping logging tiers. There is **no centralized logging config file** (no `logging.ini` / `.yaml`).

```
Tier 1: Batch audit log         C:\Hydro\{PROJECT}\log\batch_creation_log.txt
Tier 2: Simulation state machine  C:\Hydro\simulation_ledger.db  (SQLite)
Tier 3: Runtime Python logging    stderr/console only (no log files)
```

Additionally, OrcaFlex itself generates `.log` files alongside IC analysis CSVs.

---

## Tier 1 — Batch Audit Log

**File**: `C:\Hydro\{PROJECT}\log\batch_creation_log.txt`  
**Written by**: `C:\Coding\scripts\create_project_batch.py`  
**Functions**: `write_batch_log()`, `get_next_batch_number()`

### Format
Append-only. One structured text block per batch run, separated by `===` lines:

```
================================================================================
BATCH #[N] CREATION LOG - [YYYY-MM-DD HH:MM:SS]
================================================================================
Project: DUA
Batch Number: 8
Base Model: base_WD23.8.dat
Extension: constraint_floaterflex_mode9
Polynomial Mode: up_to_3rd_order
Cases Created: DUA029 - DUA032
Total Cases: 4

Farm Configuration:
  - Floaters N-direction: 23
  - Floaters M-direction: 8
  - Total Floaters: 184

Seastates: 1 states
Wave Directions: [0, 30, 60, 90]

UDRs Applied (N total):
  - axial_compression_force_udr.py
  - bending_stress_udr.py
  ...

Postprocessing Applied (N total):
  - contour_plot_postprocess.py: [details]
  - IC_displacement_postprocess.py: [details]

Case Details:
DUA029: Hs=1.67m, Tp=4.25s, Wdir=0°
DUA030: Hs=1.67m, Tp=4.25s, Wdir=30°
...
```

`get_next_batch_number()` parses the file to find the highest batch # and increments it. This is how consecutive batch numbers are maintained.

---

## Tier 2 — Simulation State Machine

**Database**: `C:\Hydro\simulation_ledger.db` (SQLite, WAL mode)  
**Implementation**: `C:\Coding\shared\simulation_ledger.py`

### Status lifecycle
```
PENDING → RUNNING → SUCCESS
                 ↘ FAILED
```
`statics_end_time` is a timestamp column (set by `mark_statics_done()`), not a status value.

### Schema (key fields)
| Field | Set by |
|---|---|
| `case_id` | `register_case()` at batch creation |
| `project_code` | `register_case()` |
| `batch_id` | `register_case()` |
| `hs`, `tp`, `wdir`, `wd` | `register_case()` |
| `start_time` | `mark_running()` |
| `statics_end_time` | `mark_statics_done()` |
| `end_time`, `duration_sec` | `mark_success()` / `mark_failed()` |
| `max_result` | `mark_success(case_id, max_result)` |
| `error_message` | `mark_failed(case_id, error_message)` |

### Hooks that write to the ledger
| Hook script | Function called | Trigger |
|---|---|---|
| `sim\B{XX}\post_statics_hook.py` | `mark_running()` + `mark_statics_done()` | Static equilibrium complete |
| `IC_displacement_postprocess.py` (PCA) | `mark_success()` or `mark_failed()` | PCA completes or errors |

`post_statics_hook.py` is embedded in each model as a PCA with `RunAfterStatics=Yes` and is also copied into each batch folder by `create_project_batch.py`. There is no separate pre_run_hook.

For **unregistered cases** (hand-copied `.dat` or `.sim`): the hook self-registers the case using wave params from the live model and project code from the file path, then calls `mark_statics_done`.  
For **batch-registered cases**: the hook calls `mark_running` (sets `start_time`) then `mark_statics_done`.

### Concurrency safety
- WAL journaling enabled — multiple OrcaFlex processes can write simultaneously
- Retry logic: 5 attempts with 1-second delays on `OperationalError`
- Isolation level: `IMMEDIATE` to prevent deadlocks

### Health reports (auto-generated)
Generated automatically whenever `mark_success()` or `mark_failed()` is called:
- `C:\Hydro\{PROJECT}\PROJECT_HEALTH_REPORT.md` — per-project stats
- `C:\Hydro\GLOBAL_HEALTH_REPORT.md` — fleet-wide summary

Report contents (Markdown tables):
- Progress bar (SUCCESS / total)
- Count breakdown by status
- Top 5 highest `max_result` cases
- Top 5 slowest (longest `duration_sec`) cases
- List of PENDING and FAILED cases

### Key API functions
```python
import sys
sys.path.insert(0, r"C:\Coding\shared")
import simulation_ledger as ledger

ledger.register_case(case_id, project_code, batch_id, hs, tp, wdir, wd)  # add PENDING case
ledger.case_exists(case_id)                                # True/False existence check
ledger.ensure_registered(case_id, project_code, batch_id, hs, tp, wdir, wd)  # INSERT OR IGNORE as RUNNING
ledger.mark_running(case_id)                               # PENDING → RUNNING, sets start_time
ledger.mark_statics_done(case_id)                          # sets statics_end_time timestamp
ledger.mark_success(case_id, max_result)                   # RUNNING → SUCCESS + generate reports
ledger.mark_failed(case_id, error_message)                 # RUNNING → FAILED + generate reports
ledger.generate_reports(project_code)                      # regenerate project + global reports
```

---

## Tier 3 — Runtime Python Logging (console only)

No log files — all output goes to `stderr` / console. Used for developer feedback during script execution.

### Three patterns in use

**Pattern 1** — standalone scripts and visualization:
```python
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
```
Used in: `ooe/postprocess/von_mises.py`, archive scripts

**Pattern 2** — ooe package modules (inherits root logger):
```python
logger = logging.getLogger(__name__)
# No handler configured — relies on caller to configure root logger
```
Used in: `ooe/postprocess/embedded.py`, `ooe/model/embedded_udr.py`, `ooe/postprocess/polar_plots.py`

**Pattern 3** — skill helpers (explicit StreamHandler):
```python
logger = logging.getLogger('ModuleName')
if not logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
```
Used in: `.claude/skills/organized-output-storage/organized_storage.py`

### What each module logs
| Module | What it logs |
|---|---|
| `ooe/postprocess/embedded.py` | "Found N post-processing files in {directory}" |
| `ooe/model/embedded_udr.py` | "Found N UDR files in {directory}" |
| `ooe/postprocess/von_mises.py` | CSV loading steps, validation warnings |
| `ooe/postprocess/polar_plots.py` | Warnings and errors only |

---

## OrcaFlex-generated .log Files

**Not controlled by Python logging** — written manually via `open()` in `IC_displacement_postprocess.py`.

**Location**: `C:\Hydro\{PROJECT}\csv_FLO\loadcases\IC_Analysis_{case_name}.log`

**Naming**: matches the corresponding CSV exactly, e.g.:
```
IC_Analysis_DUA023_WD23.8_Hs1.67_Tp4.25_Wdir000_Cd000_Cs000_const_floflex_m9.log
```

**Contents**: processing details per variable — critical floater found, t_max, max value, column count written.

---

## Summary: Where to look for what

| I want to know... | Look here |
|---|---|
| Which cases were created and when | `C:\Hydro\{PROJECT}\log\batch_creation_log.txt` |
| Current status of all simulations | `C:\Hydro\simulation_ledger.db` or `PROJECT_HEALTH_REPORT.md` |
| Hand-copied / unregistered case status | Appears in ledger after statics — hook self-registers it |
| Which cases failed and why | `FAILED` rows in ledger → `error_message` field |
| What happened during a specific IC analysis | `csv_FLO\loadcases\IC_Analysis_{case}.log` |
| Runtime errors during batch creation | Console stderr (no file) |
| What UDRs/PCAs were applied to a batch | `log\batch_creation_log.txt` for that batch entry |

## Cross-References

- [[synthesis/logging-architecture.md|Wiki: Logging Architecture]] — full 3-tier logging system, ledger schema, health reports
- [[synthesis/batch-scheduler.md|Wiki: Batch Scheduler]] — JSONL logging from the CLI scheduler
- [[synthesis/batch-gui.md|Wiki: Batch GUI]] — JSONL logging from the Tunaflex GUI
- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — the pipeline that generates ledger entries
- Skill: `workflow-overview` — simulation lifecycle and PCA hooks that write to the ledger
- Skill: `codebase-navigation` — repo-level layout for `simulation_ledger.py` and `create_project_batch.py`
