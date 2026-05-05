---
title: "Model States"
product: "OrcFxAPI"
type: concept
topics: ["model-states", "state-machine", "simulation-lifecycle", "statics", "dynamics"]
source_pages:
  - "orcfxapi/source-summaries/Typicaluse.md"
  - "orcfxapi/source-summaries/Pythoninterface,Runningmodels.md"
  - "orcfxapi/source-summaries/MATLABinterface,Runningmodels.md"
related_entities:
  - "orcfxapi/c-api/C_CalculateStatics.md"
  - "orcfxapi/c-api/C_RunSimulation.md"
  - "orcfxapi/c-api/C_RunSimulation2.md"
  - "orcfxapi/c-api/C_ResetModel.md"
  - "orcfxapi/c-api/C_GetModelState.md"
  - "orcfxapi/python/Model.md"
  - "orcfxapi/matlab/ofxModel.md"
related_concepts:
  - "orcfxapi/concepts/model-building.md"
  - "orcfxapi/concepts/time-history-extraction.md"
---
# Model States

## What It Is

Every OrcaFlex model exists in one of a fixed set of states that govern which operations are valid. The state machine tracks the model's progression through the simulation lifecycle: from an empty or freshly loaded configuration, through the statics calculation, to a completed or failed dynamics simulation. The state is queryable and determines what you can do next -- whether you can set data, run calculations, extract results, or save files.

The five model states, exposed as constants in all language bindings, are:

| State (MATLAB constant) | Meaning |
|---|---|
| `msReset` | Model is in its initial state. No calculation is active. Objects can be created/modified, data can be set, files can be loaded. |
| `msCalculatingStatics` | A statics calculation is in progress. This state is only observed inside a statics progress handler callback. |
| `msInStaticState` | Statics calculation completed successfully. The model holds a valid static equilibrium configuration. Dynamics simulation can be started, or static results can be extracted. |
| `msSimulationStopped` | Dynamics simulation completed successfully. Full time history results are available for extraction. The model can be re-run. |
| `msSimulationStoppedUnstable` | Dynamics simulation stopped due to instability. Partial results may be available but the simulation did not complete normally. |

## Why It Matters

The state machine enforces a strict ordering of operations. Attempting to run a dynamics simulation before calculating statics will fail (`C_RunSimulation` requires the model to be in `msInStaticState` or `msSimulationStopped`). Attempting to modify object data while a calculation is running is not allowed. Understanding the states and transitions is essential for writing correct automation scripts, especially those that loop over multiple simulations or that resume and extend existing runs.

The unstable state (`msSimulationStoppedUnstable`) is a particularly important trap: `C_RunSimulation` returns `stOK` even when the simulation goes unstable. If you do not check the model state after `RunSimulation`, you will unknowingly proceed to extract results from an unstable run. The results may be incomplete or physically meaningless.

## Where It Applies

Every API workflow involves model states. The post-processing workflow moves through: reset (after loading a simulation) or `msSimulationStopped` -> result extraction. The real-time monitoring workflow moves through: reset -> data modification -> `msInStaticState` (after statics) -> result extraction. A full simulation workflow moves through: reset -> `msCalculatingStatics` -> `msInStaticState` -> `msSimulationStopped`.

## How It Works

### State Transitions

```
                    C_CalculateStatics
msReset ─────────────────────────────────> msCalculatingStatics
                                                │
                                     (success)  │  (failure)
                                                v
                                          msInStaticState
                                                │
                              C_RunSimulation   │
                         ┌──────────────────────┘
                         v
                  (simulation runs)
                         │
            (success)    │    (instability)
                         v
               msSimulationStopped    msSimulationStoppedUnstable
                         │                    │
                         │ C_RunSimulation    │ C_ResetModel
                         │ (re-run)           │ or C_CalculateStatics
                         └────────────────────┘
                                  │
                                  v
                               msReset
```

**Loading a simulation file** (`C_LoadSimulation`) places the model directly into `msSimulationStopped`. This is the fast path for post-processing: no calculation is needed because the simulation was already run (and saved) previously.

**`C_CalculateStatics`** transitions from `msReset` to `msInStaticState` on success, or returns to `msReset` on failure. While running, the model is briefly in `msCalculatingStatics`.

**`C_RunSimulation`** (or `C_RunSimulation2`) can be called from `msInStaticState` or `msSimulationStopped`. If called from `msReset`, it automatically runs statics first. On completion, the state is `msSimulationStopped`. If the simulation goes unstable, the state is `msSimulationStoppedUnstable`, but the function still returns `stOK` -- you must check the state yourself.

**`C_ResetModel`** (or `model.Reset()` in Python/MATLAB) discards any active calculation and returns the model to `msReset`. Data modifications remain; only the calculation state is cleared.

### What Operations Are Valid in Each State

| State | Set Data | Create Objects | Calculate Statics | Run Simulation | Extract Results |
|---|---|---|---|---|---|
| `msReset` | Yes | Yes | Yes | No (statics first) | No |
| `msCalculatingStatics` | No | No | N/A | No | No |
| `msInStaticState` | No | No | No | Yes | Static results only |
| `msSimulationStopped` | No | No | No | Yes (re-run) | Yes |
| `msSimulationStoppedUnstable` | No | No | No | Yes (re-run) | Partial only |

### Checking Model State

In Python:
```python
modelstate = model.state
if modelstate == OrcFxAPI.ModelState.SimulationStoppedUnstable:
    print("Simulation went unstable -- results may be invalid")
```

In MATLAB:
```matlab
modelstate = model.state;
if modelstate == ofx.msSimulationStoppedUnstable
    disp('Simulation went unstable');
end
```

In C, call `C_GetModelState(ModelHandle, &State, &status)`.

### Reset and Re-Run Patterns

A common pattern for parametric studies: after each run, reset the model, modify the varying parameter, and recalculate:

```python
model = OrcFxAPI.Model("BaseCase.dat")
for depth in [50, 75, 100, 125]:
    model.Reset()
    model.environment.WaterDepth = depth
    model.CalculateStatics()
    model.RunSimulation()
    if model.state == OrcFxAPI.ModelState.SimulationStopped:
        # Extract and save results
        pass
    elif model.state == OrcFxAPI.ModelState.SimulationStoppedUnstable:
        print(f"Run at depth={depth} went unstable")
```

Note that `Reset()` preserves all data changes -- only the calculation state is discarded. To return the model to its original loaded state, reload the file instead.

## Key Parameters & Tradeoffs

- **Stability detection**: `C_RunSimulation` does not signal instability via the status code. Always check `state` after running. This is the single most common pitfall in simulation automation.
- **Re-run vs. re-load**: Calling `RunSimulation()` repeatedly from `msSimulationStopped` re-runs the same model. Calling `Reset()` first allows modifying parameters between runs. Re-loading the file gives a guaranteed clean starting point.
- **Partial results from unstable runs**: Results up to the point of instability may be extractable, but their validity is not guaranteed. The OrcaFlex solver stops when it can no longer converge; the final converged state before divergence may or may not be physically meaningful.
- **`ExtendSimulation()`**: When a model is in `msSimulationStopped`, you can extend the simulation by adding a new stage rather than re-running from the beginning. This preserves the existing results and continues from the end time.

## Limitations & Assumptions

- The state machine is linear and does not support branching or undo beyond `Reset`. There is no way to return from `msInStaticState` to `msReset` without calling `Reset` and discarding the statics solution.
- Object creation and data modification are only allowed in `msReset`. If you realize mid-workflow that a data value is wrong, you must reset (discarding any calculation results), fix the data, and recalculate.
- The state is a property of the model as a whole. You cannot have one part of the model in statics state while another part is in simulation state.

## Related

- [[model-building.md]] -- data can only be set when the model is in `msReset` state
- [[time-history-extraction.md]] -- result extraction behavior depends on model state (static results vs. full time histories)
- [[error-handling.md]] -- status codes vs. state checking for detecting simulation instability
- [[../c-api/C_CalculateStatics.md|C_CalculateStatics]] -- transitions from reset to static state
- [[../c-api/C_RunSimulation.md|C_RunSimulation]] -- runs dynamics; always check state afterward
- [[../python/Model.md|Model (Python)]] -- Python Model.state property documentation
- [[../matlab/ofxModel.md|ofxModel (MATLAB)]] -- MATLAB model state property and constants
