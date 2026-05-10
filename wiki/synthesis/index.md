# Synthesis — Engineering Toolchain

These pages document the in-house engineering toolchain built on top of OrcaFlex — the scripts, packages, and workflows used to create, run, and post-process offshore floating array simulations.

## Pipeline & Workflow

- [[synthesis/workflow-overview.md|Workflow Overview]] — The 3-stage simulation pipeline: batch creation → contour postprocessing → IC displacement analysis. Start here if you're new to the toolchain.
- [[synthesis/logging-architecture.md|Logging Architecture]] — Three-tier logging system: batch audit log, SQLite simulation ledger, and runtime Python logging. How simulation status is tracked end-to-end.

## Core Tools

- [[synthesis/ooe-package.md|ooe Package]] — The `ooe` pip-installable Python package: subpackage architecture, key functions, import patterns, and end-to-end recipes.
- [[synthesis/batch-scheduler.md|Batch Scheduler]] — `run_orcaflex_parallel.py`: priority-aware, dynamically scalable, interruptible scheduler for OrcaFlex batch simulations.
- [[synthesis/batch-gui.md|Batch GUI (Tunaflex)]] — PySide6 GUI for batch simulation management: file discovery, queue management, Amber Fluent dark theme.

## Physics & Computation

- [[synthesis/constraint-systems.md|Constraint Systems]] — Constraint model taxonomy: Basic FloaterFlex → Mode 9 polynomial → Mode 9B velocity damping → Model E full 6-DOF.
- [[synthesis/udr-system.md|User Defined Results (UDR) System]] — The 30 UDR scripts that power stress, force, and hydrodynamic calculations. Embedding workflow, calculation patterns, and unit codes.

## Cross-References

- **OrcaFlex Product Documentation** — see [[index.md|root index]] for entities, concepts, and source summaries
- **Skills** — `E:\Coding\.claude\skills\` — 13 domain-specific skills that complement these wiki pages
- **Code** — `E:\Coding\scripts\` (entry-point scripts), `E:\Coding\ooe\` (library), `E:\Coding\orcaflex_batch_gui\` (GUI)
