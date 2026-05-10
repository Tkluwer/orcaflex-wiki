# Logging Architecture

Three-tier logging system for the offshore simulation workflow. No centralized logging config file — each tier is independently managed.

```
Tier 1: Batch audit log           C:\Hydro\{PROJECT}\log\batch_creation_log.txt
Tier 2: Simulation state machine  C:\Hydro\simulation_ledger.db  (SQLite, WAL mode)
Tier 3: Runtime Python logging    stderr/console only (no log files)
```

## Tier 1 — Batch Audit Log

**File**: `C:\Hydro\{PROJECT}\log\batch_creation_log.txt`
**Written by**: `C:\Coding\scripts\create_project_batch.py`

Append-only structured text with one block per batch run, separated by `===` lines. Each block records:
- Project, batch number, timestamp
- Base model path, extension, polynomial mode
- Case range and total count
- Farm configuration (grid size, floater count)
- Seastates and wave directions used
- UDRs and postprocessing scripts applied
- Per-case details (Hs, Tp, Wdir)

`get_next_batch_number()` parses this file to find the highest batch number and increment it.

## Tier 2 — Simulation State Machine

**Database**: `C:\Hydro\simulation_ledger.db` (SQLite, WAL mode)
**Implementation**: `C:\Coding\shared\simulation_ledger.py`

### Status Lifecycle
```
PENDING → RUNNING → SUCCESS
                 ↘ FAILED
```

`statics_end_time` is a timestamp column (set by `mark_statics_done()`), NOT a status value.

### Schema (key fields)
| Field | Set by |
|---|---|
| `case_id` | `register_case()` at batch creation |
| `project_code`, `batch_id` | `register_case()` |
| `hs`, `tp`, `wdir`, `wd` | `register_case()` |
| `start_time` | `mark_running()` |
| `statics_end_time` | `mark_statics_done()` |
| `end_time`, `duration_sec` | `mark_success()` / `mark_failed()` |
| `max_result` | `mark_success(case_id, max_result)` |
| `error_message` | `mark_failed(case_id, error_message)` |

### Hooks That Write to the Ledger
| Hook | Function | Trigger |
|------|----------|---------|
| `post_statics_hook.py` (PCA) | `mark_running()` + `mark_statics_done()` | After static equilibrium |
| `IC_displacement_postprocess.py` (PCA) | `mark_success()` or `mark_failed()` | After dynamics PCA completes |

`post_statics_hook.py` is embedded in each model as a PCA with `RunAfterStatics=Yes`. It handles both:
- **Batch-registered cases**: calls `mark_running` (sets `start_time`) then `mark_statics_done`
- **Unregistered cases** (hand-copied `.dat`/`.sim`): self-registers via `ensure_registered()` with wave params from the live model, then calls `mark_statics_done`

### Concurrency Safety
- WAL journaling — multiple OrcaFlex processes can write simultaneously
- Retry logic: 5 attempts with 1s delays on `OperationalError`
- Isolation level: `IMMEDIATE` to prevent deadlocks

### Health Reports (Auto-Generated)
Generated automatically when `mark_success()` or `mark_failed()` is called:
- `C:\Hydro\{PROJECT}\PROJECT_HEALTH_REPORT.md` — per-project stats
- `C:\Hydro\GLOBAL_HEALTH_REPORT.md` — fleet-wide summary

Report contents (Markdown tables):
- Progress bar (SUCCESS / total)
- Count breakdown by status
- Top 5 highest `max_result` cases
- Top 5 slowest (longest `duration_sec`) cases
- List of PENDING and FAILED cases

## Tier 3 — Runtime Python Logging

No log files — all output to `stderr`/console. Three patterns in use:

### Pattern 1 — Standalone scripts (configures root logger)
```python
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
```
Used in: `create_project_batch.py`, `multi_variable_polar_plots_from_csv.py`, `von_mises.py`

### Pattern 2 — ooe package modules (inherits root logger)
```python
logger = logging.getLogger(__name__)
# No handler configured — relies on caller to configure root logger
```
Used in: `ooe/postprocess/embedded.py`, `ooe/model/embedded_udr.py`, `ooe/postprocess/polar_plots.py`

### Pattern 3 — Skill helpers (explicit StreamHandler)
```python
logger = logging.getLogger('ModuleName')
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter('%(name)s - %(levelname)s - %(message)s'))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
```
Used in: organized-output-storage skill helper

## Key API Functions

```python
import sys
sys.path.insert(0, r"C:\Coding\shared")
import simulation_ledger as ledger

ledger.register_case(case_id, project_code, batch_id, hs, tp, wdir, wd)      # PENDING
ledger.case_exists(case_id)                                                    # True/False
ledger.ensure_registered(case_id, project_code, batch_id, hs, tp, wdir, wd)   # INSERT OR IGNORE as RUNNING
ledger.mark_running(case_id)                                                   # PENDING → RUNNING
ledger.mark_statics_done(case_id)                                              # sets statics_end_time
ledger.mark_success(case_id, max_result)                                       # RUNNING → SUCCESS
ledger.mark_failed(case_id, error_message)                                     # RUNNING → FAILED
ledger.generate_reports(project_code)                                          # regenerate health reports
```

## Where to Look for What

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

- [[synthesis/workflow-overview.md|Workflow Overview]] — the pipeline that generates ledger entries
- [[synthesis/batch-scheduler.md|Batch Scheduler]] — JSONL logging from the CLI scheduler
- [[synthesis/batch-gui.md|Batch GUI]] — JSONL logging from the GUI
- Skill: `logging-architecture` at `E:\Coding\.claude\skills\logging-architecture\`
- Code: `C:\Coding\shared\simulation_ledger.py`
