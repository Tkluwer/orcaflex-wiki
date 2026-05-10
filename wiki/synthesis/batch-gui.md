# Batch GUI (Tunaflex)

`C:\Coding\Orcaflex_batch\orcaflex_batch_gui\` — a PySide6 desktop application for managing OrcaFlex batch simulations through a graphical interface. Codename: Tunaflex.

## Architecture

Three-layer separation:

```
gui/          — PySide6 widgets, theming, delegates (main_window, batch_pane, queue_item_delegate)
state/        — Qt models, session state (batch_session, queue_model)
engine/       — Business logic, no Qt (discovery, scheduler, types, worker)
```

## Key Features

### File Discovery
- Scans folders for `.dat`, `.sim`, `.yml`, `.yaml` files
- Shows both `.dat` and `.sim` siblings as separate rows (user chooses which to import)
- Displays file size and last-modified date on each row
- Stem-level deduplication prevents accidentally queueing both `foo.dat` and `foo.sim`

### Queue Management
- Import discovered files into a pending queue
- Requeue failed jobs
- Pause / resume batch execution
- Live status display: Running, Pending, Done, Warnings, Failed counts

### Simulation Execution
- Workers slider with numbered ticks (Amber-themed)
- Submits jobs to `ProcessPoolExecutor`
- Captures error messages and PCA errors in the status log
- Centralized JSONL logging to `C:\Coding\Orcaflex_batch\logs\`

## Amber Fluent Theme

Dark theme via `gui/theme.qss` with CSS object-name targeting:

| Widget | Object Name | Style |
|--------|-------------|-------|
| Topbar / bottom bar | `#topbar` | Dark background |
| Start button | `#primaryButton` | Amber fill (`#FFB020`) |
| Pause/Discard/Requeue buttons | `#secondaryButton` | Dark with amber border |
| Done counter | `#kpiTrendPositive` | Green |
| Warnings counter | `#kpiTrendWarning` | Amber |
| Failed counter | `#badgeLate` | Red |
| Error messages | `#errorLabel` | Red-pink (`#FF6B6B`) |
| Panel titles | `#panelTitle` | 11pt 600 weight |
| Placeholder text | `#mutedLabel` | Muted grey, italic |
| Cards (panels) | `#card` | Rounded dark panels |
| Progress bar | `QProgressBar` | Amber chunk fill |
| Slider | `QSlider` | Dark groove, amber handle |
| Status log | `QPlainTextEdit` | Dark background, monospace |

### Queue Item Chip Colors
| Chip Type | Background | Foreground |
|-----------|-----------|------------|
| `.sim` files | Dark amber `#3C2C0A` | Amber `#FFB020` |
| `.dat` with checkpoint | Dark green `#192D23` | Green `#7ED957` |
| Plain `.dat` | Slate `#252C39` | Muted `#A7B0BE` |

## Key Dataclasses

```python
@dataclass
class JobCandidate:
    path: Path
    sim_path: Path | None    # checkpoint to resume from, None = fresh
    size_bytes: int
    modified: float           # epoch seconds

@dataclass
class DiscoveredItem:
    path: Path
    sim_path: Path | None
    size_bytes: int
    modified: float

@dataclass
class QueueEntry:
    path: Path
    priority: float
    sim_path: Path | None
    size_bytes: int
    modified: float

@dataclass
class RunResult:
    path: Path
    status: RunStatus
    elapsed: float
    out: Path | None
    error: str | None
    pca_errors: tuple[str, ...]
```

## Worker Slider

Custom `NumberedSlider` widget with:
- Integer tick marks at positions 0..max_workers
- Tick labels painted in muted grey (`#A7B0BE`)
- Amber handle + groove styled via QSS
- Live worker count adjustment during batch execution

## Logging

- JSONL format: `C:\Coding\Orcaflex_batch\logs\batch_YYYYMMDD_HHMMSS.log.jsonl`
- Each run gets a fresh timestamped file (no appending to stale paths)
- Events: `batch_start`, `job_start`, `status_snapshot` (every 30s), `sim_complete`, `batch_end`
- Error details and PCA errors included in `sim_complete` entries

## Cross-References

- [[synthesis/batch-scheduler.md|Batch Scheduler]] — the CLI scheduler (`run_orcaflex_parallel.py`) with similar concepts
- [[synthesis/logging-architecture.md|Logging Architecture]] — JSONL logging shared with the CLI scheduler
- [[synthesis/workflow-overview.md|Workflow Overview]] — the simulations being managed
- Code: `C:\Coding\Orcaflex_batch\orcaflex_batch_gui\`
