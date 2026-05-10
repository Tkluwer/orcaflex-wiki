# Batch Scheduler

`C:\Coding\run_orcaflex_parallel.py` — a priority-aware, dynamically scalable, interruptible batch scheduler for OrcaFlex simulations. Runs simulations in parallel using `ProcessPoolExecutor` with user-typed commands for scaling, saving, and discarding.

## Architecture

```
Scheduler loop (main process)
  ├── ProcessPoolExecutor (max 32 workers, fixed pool)
  ├── Priority queues: paused_queue (deque) + new_queue (list)
  ├── cmd_queue (thread-safe, stdin watcher feeds it)
  ├── msg_queue (mp.Queue, cross-process worker -> main)
  └── display_state (dict[str, WorkerMsg])
```

**Workers never call `print()`.** All display is driven by `WorkerMsg` objects drained from `msg_queue` by the scheduler loop.

### Key Design Decisions

- **Pool is static, not elastic.** `MAX_WORKERS = 32` fixed at creation. `desired_workers` only controls how many jobs are *submitted* at any one time. Idle pool workers cost zero CPU.
- **PCAs run inline** in each worker process after its own sim+save. PCA parallelism = `min(num_sims, workers)`.
- **Priority is always the primary sort key.** Within equal priority, alphabetical by stem.

## Core Dataclasses

### RunStatus
```python
class RunStatus(Enum):
    COMPLETE   = "complete"
    PARTIAL    = "partial"     # save+exit via "save" command
    DISCARDED  = "discarded"
    FAILED     = "failed"
    PAUSED     = "paused"      # pause+save+requeue for scaling
```

### JobSpec
```python
@dataclass(frozen=True)
class JobSpec:
    path:          Path          # .dat / .yml / .sim (always original source)
    priority:      float         # lower = runs first
    sim_path:      Path | None   # .sim checkpoint path, None = fresh run
    requeue_ev:    object        # mp.Event — scheduler: pause+save+return PAUSED
    checkpoint_ev: object        # mp.Event — ProgressReporter: save at 25/50/75%
```

### WorkerMsg
```python
@dataclass(frozen=True)
class WorkerMsg:
    name:    str    # path.stem
    kind:    str    # "started" | "started_resume" | "progress" | "complete" | "paused" | "failed"
    pct:     float  # 0.0-100.0
    elapsed: float  # wall seconds
    eta:     float  # estimated seconds remaining (0.0 if unknown)
```

## Priority System

Two-tier priority with wave-param sorting within each tier:

- **Tier 0** (`.sim` resume jobs): priority = 0 + within_tier. Always sort before any `.dat`.
- **Tier 1** (`.dat` fresh jobs): priority = 1,000,000 + within_tier.

`within_tier` depends on mode:
- **filename mode**: extracted wave param value (Hs, Tp, Wdir) optionally negated for descending sort
- **list mode**: index in explicit order file (unrecognized stems get 999,999)

`.sim` jobs also get a -1,000,000 priority boost (via `_SIM_RESUME_PRIORITY`) to ensure they sort first regardless of the sorting mode.

## Checkpoint / Resume Lifecycle

### Progress Reporter
At 25%, 50%, 75% simulation progress: sets `spec.checkpoint_ev`, which triggers `PauseSimulation()` -> save -> resume. This creates a `.sim` checkpoint file mid-run.

### PauseWatcher
Separate thread polling `requeue_ev` and `checkpoint_ev` at 0.5s intervals. On signal: calls `model.PauseSimulation()` and exits.

### Resume
When a worker loads a spec with `sim_path` set, it calls `model.LoadSimulation(sim_path)` instead of `model.LoadData(dat_path)`. The progress reporter adjusts ETA to account for the starting fraction:

```python
delta_frac = frac - self._start_frac    # progress made since this run started
eta = wall * (1.0 - frac) / delta_frac
```

### Completion Check
Before resuming a `.sim`: if `model.simulationComplete` is True, the job returns immediately as COMPLETE (near-0s elapsed).

## Dynamic Worker Scaling

### Runtime Commands
Typed into the terminal while the scheduler is running:
- `workers N` — scale to N concurrent jobs (0 = pause all)
- `save` / `s` — save all running jobs and exit
- `discard` / `d` — discard all and exit

### Downscale Selection (completion-weighted)
When scaling down, jobs with the highest downscale score are paused first:

```python
def downscale_score(spec, display_state):
    pct  = display_state.get(spec.path.stem).pct
    comp = max(0.0, 1.0 - pct / 100.0)   # 0.0 = done, 1.0 = just started
    return spec.priority + 10_000.0 * comp  # near-complete jobs strongly protected
```

### Oscillation Guard
Tracks `_pending_requeues` count. Rejects new scale-down commands while previous requeues haven't resolved yet (PAUSED result not yet harvested).

## `.sim` Deduplication

When a folder contains both `foo.dat` and `foo.sim` with the same stem:
- The `.dat` is dropped — only the `.sim` runs (it contains the checkpoint)
- The `.sim` gets tier 0 priority
- If the `.sim` was previously logged as COMPLETE, it's skipped entirely
- `--ignore-checkpoints` strips all `.sim` files and runs `.dat` fresh

## CLI Arguments

```
--priority-mode {filename,list}   default: filename
--sort-key {Hs,Tp,Wdir,name}     default: Hs  (filename mode only)
--sort-dir {asc,desc}            default: desc
--priority-list FILE             required when --priority-mode list
--skip-list FILE                 one stem per line; case-insensitive matching
--workers N                      max concurrent sims (also caps PCA concurrency)
--threads-per-sim N              OrcaFlex thread count per worker
--no-pca                         skip post-calculation actions
--ignore-checkpoints             run all .dat fresh, ignore .sim
--log FILE                       JSONL log path
--no-preflight                   skip pre-flight checks
```

## Live Display

```
=== [12:34:56] 5 running  3 pending  12 done / 20 total ===
  Case001_Hs4.0_Tp8.0   73.4%  rt 12m30s  ETA  4m35s
  Case002_Hs3.5_Tp7.5   51.2%  rt  8m10s  ETA  7m45s
  Case003_Hs3.0_Tp7.0   28.7%  rt  4m20s  ETA 10m45s
  Case005_Hs4.0_Tp9.0    0.0%  rt   0m10s  ETA     --
  Case007_Hs2.5_Tp6.5    6.3%  rt   1m05s  ETA 16m10s
============================================================
```

Updated on every job start/completion and every 30 seconds. Always sorted alphabetically by stem.

## Key Constants

```python
MAX_WORKERS         = 32
_COMPLETION_WEIGHT  = 10_000.0    # near-complete job protection in downscale
_DISPLAY_INTERVAL_S = 30.0
_SCHEDULER_SLEEP_S  = 0.1
_SIM_RESUME_PRIORITY = -1_000_000.0  # guarantees .sim before .dat
```

## Cross-References

- [[synthesis/workflow-overview.md|Workflow Overview]] — the batch creation stage that generates the `.dat` files
- [[synthesis/logging-architecture.md|Logging Architecture]] — JSONL log, simulation ledger
- [[synthesis/batch-gui.md|Batch GUI]] — GUI alternative with queue management
- Code: `C:\Coding\run_orcaflex_parallel.py`
