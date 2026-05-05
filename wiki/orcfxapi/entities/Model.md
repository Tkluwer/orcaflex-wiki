---
title: "Model"
product: "OrcFxAPI"
type: entity
category: "class"
topics: ["model", "simulation", "statics", "dynamics", "lifecycle", "thread-affinity", "object-management"]
source_pages:
  - "orcfxapi/c-api/C_CreateModel.md"
  - "orcfxapi/c-api/C_DestroyModel.md"
  - "orcfxapi/c-api/C_CalculateStatics.md"
  - "orcfxapi/c-api/C_RunSimulation.md"
  - "orcfxapi/structs/TOrcFxAPIHandle.md"
  - "orcfxapi/python/Model.md"
  - "orcfxapi/matlab/ofxModel.md"
related_entities:
  - "orcfxapi/entities/OrcaFlexObject.md"
  - "orcfxapi/entities/OrcaFlexLineObject.md"
related_concepts: []
---
# Model

## Overview

Model is the top-level container that holds an entire OrcaFlex simulation. It encompasses all objects (lines, vessels, buoys, constraints, etc.), all environmental and general data, all calculation state, and all results. Across the three OrcFxAPI language bindings, the same concept appears under different names: `TOrcFxAPIHandle` in C (an opaque pointer), the `Model` class in Python, and the `ofxModel` class in MATLAB. Regardless of language, a Model is the single entry point for creating, loading, configuring, executing, and saving an OrcaFlex analysis.

The Model owns every object within it. Destroying the Model destroys all contained objects. A Model is a heavyweight resource -- its lifecycle must be managed carefully, and due to thread-affinity constraints in the underlying C API, only one thread may interact with a given Model at a time.

## Purpose and Typical Use

A Model serves as the root of all OrcFxAPI operations. Every workflow begins with creating or loading a Model and ends with saving results and destroying it. Typical scenarios include:

- **Batch analysis**: create a Model, load a data file, run statics, run dynamics, extract results, repeat for many files.
- **Parametric studies**: create an empty Model programmatically, populate it with objects, vary parameters across runs.
- **Post-processing**: load an existing simulation file, extract time histories and range graphs, generate reports.
- **Integrated design tools**: embed an OrcaFlex Model inside a larger engineering application that controls the Model's configuration and consumes its results.

The Model is not just a data container -- it has a distinct state machine that governs which operations are valid at which point in the lifecycle.

## Key Properties and Members

### Cross-Language Type Names

| Language | Type / Class | Handle Type |
|----------|-------------|-------------|
| C | `TOrcFxAPIHandle` | Opaque pointer (`struct TOrcFxAPIHandleImpl *`) |
| Python | `Model` | Attribute `.handle` |
| MATLAB | `ofxModel` | Passed via constructor or `modelHandle` property |

### Construction

| Language | Construction |
|----------|-------------|
| C | `C_CreateModel(&handle, 0, &status)` -- creates empty model, returns handle in `lpModelHandle` |
| Python | `Model(filename=None, threadCount=None, handle=None)` -- empty, from file, or from another handle |
| MATLAB | `ofxModel([filename][, createModelParams])` or `ofxModel(modelHandle)` -- empty, from file, or handle copy |

In Python and MATLAB, constructing with no arguments creates an empty model. Passing a filename attempts to open it as a simulation file (`.sim`) first, then as a data file (`.dat`). The optional `threadCount` / `createModelParams` argument sets the number of processing threads (defaults to CPU core count).

### Model State

The Model's `state` property (read via `C_GetModelState` in C, `.state` in Python and MATLAB) reports one of the following values:

| State Constant | Meaning |
|---------------|---------|
| `msReset` / `ofx.msReset` | Empty or freshly reset. No calculation active. |
| `msCalculatingStatics` | Statics calculation is in progress (transient). |
| `msInStaticState` / `ofx.msInStaticState` | Statics calculation completed successfully. Results available for extraction. |
| `msSimulationStopped` / `ofx.msSimulationStopped` | Dynamics simulation completed successfully. |
| `msSimulationStoppedUnstable` / `ofx.msSimulationStoppedUnstable` | Dynamics simulation aborted due to instability. `C_RunSimulation` returns `stOK` even in this case -- always check state after running. |

### Model Type

The `type` property indicates the kind of model:

| Type | Description |
|------|-------------|
| `ModelType.Standard` / `ofx.mtStandard` | A normal, standalone model. |
| `ModelType.Variation` / `ofx.mtVariation` | A variation model that tracks data changes relative to a parent. |
| `ModelType.Restart` / `ofx.mtRestart` | A restart analysis that continues from a parent model's saved state. |

### Key Properties (Python focus, with MATLAB/C equivalents noted)

| Property | Description | Language Availability |
|----------|-------------|----------------------|
| `objects` | Tuple/cell-array of all objects in the model. Dict-style access: `model["ObjectName"]`. | Python, MATLAB |
| `state` | Current model state (as above). | All |
| `simulationStartTime` / `simulationStopTime` | Simulation time range. | Python, MATLAB |
| `simulationComplete` | Boolean: has the simulation finished? | Python, MATLAB |
| `threadCount` | Number of processing threads (get/set). | Python, MATLAB |
| `latestFileName` | Most recently loaded or saved file name (get/set). | Python, MATLAB |
| `warnings` | List/cell-array of warning texts from the model. | Python, MATLAB |
| `waveComponents` | List of `WaveComponent` objects / structure array of `TWaveComponent2`. | Python, MATLAB |
| `windComponents` | List of `WindComponent` objects / structure array of `TWindComponent`. | Python, MATLAB |
| `isTimeDomainDynamics` / `isFrequencyDomainDynamics` | Solution method indicators. | Python, MATLAB |
| `canResumeSimulation` | Whether simulation can be resumed after save/load. | Python, MATLAB |
| `EulerBucklingLimitExceeded` | Whether any line exceeded the Euler buckling limit. | Python, MATLAB |
| `licenceStatus` | How the OrcaFlex licence is provided (dongle, FlexNet, etc.). | Python, MATLAB |
| `simulationTimeStatus` | Object/structure with `StartTime`, `StopTime`, `CurrentTime`. | Python, MATLAB |
| `simulationTimeToGo` | Estimated remaining runtime during a long simulation. | Python, MATLAB |
| `recommendedTimeSteps` | Object/structure with `InnerTimeStep`, `OuterTimeStep`. | Python, MATLAB |
| `restartParentFileNames` / `restartFileNames` | File chain for restart analysis. | Python, MATLAB |
| `targetRestartStateRecordingTimes` / `actualRestartStateRecordingTimes` | Restart state recording times. | Python, MATLAB |
| `groupFirstChild` | First child in the model's group structure. | Python, MATLAB |
| `outputBrowserGroupStructureWhenTrackingChanges` | Boolean for group structure in variation/restart text output. | Python, MATLAB |
| `simulationDrawTime` | Time used by view rendering functions. | Python, MATLAB |
| `simulationDrawFrequencyDomainSolveType` | FD solve type for drawing (low freq combined linearisation). | Python, MATLAB |

### Progress Handlers

All three language bindings support callback functions for progress reporting during long operations. In C these are passed as function pointer arguments (`TStaticsProgressHandlerProc`, `TDynamicsProgressHandlerProc`). In Python and MATLAB they are assignable properties on the Model object.

| Handler | Triggered During | Cancellation |
|---------|-----------------|--------------|
| `staticsProgressHandler` | `CalculateStatics()` and `InvokeLineSetupWizard()` | Return `True` (Python) or nonzero (C) |
| `dynamicsProgressHandler` | `RunSimulation()` while dynamics is running | Return `True` (Python) or nonzero (C) |
| `progressHandler` | Load and save operations | Return `True` |
| `batchProgressHandler` | Batch script execution | Return `True` |

In Python, `PauseSimulation()` can be called from within the dynamics progress handler. A known bug exists: 32-bit Python 3.8--3.11 can crash when a `dynamicsProgressHandler` is assigned.

## Relationships

- **Contains**: Model contains zero or more `OrcaFlexObject` instances (lines, vessels, buoys, constraints, line types, etc.). These are accessible via `model.objects` or `model["Name"]`.
- **Owns lifecycle**: Creating an object via `CreateObject()` adds it to the Model. Destroying the Model destroys all objects. Destroying an individual object via `DestroyObject()` removes it from the Model.
- **Depends on**: The Model depends on an OrcaFlex licence being available. The `licenceStatus` property reports how the licence is provided.
- **State-dependent**: All calculation operations (`CalculateStatics`, `RunSimulation`, `ExtendSimulation`) are gated on the Model's current state. Calling them in the wrong state is an error.
- **Thread affinity**: Each Model handle is bound to the thread that created it. Explicit `DetachFromThread()` / `AttachToThread()` calls are required to transfer a Model between threads.

## Common Workflows

### Lifecycle: Create, Configure, Run, Extract, Destroy

The canonical Model lifecycle follows this sequence:

**Step 1: Create or Load**

```c
// C -- create empty model
TOrcFxAPIHandle model;
int status;
C_CreateModel(&model, 0, &status);
```

```python
# Python -- create empty or load from file
model = Model()                        # Empty
model = Model("myAnalysis.sim")        # From simulation file
model = Model("myData.dat")            # From data file
```

```matlab
% MATLAB -- create empty or load from file
model = ofxModel();                    % Empty
model = ofxModel('myAnalysis.sim');    % From file
```

**Step 2: Load Data or Create Objects**

If starting from an empty model, either load data from a file or create objects programmatically:

```python
model.LoadData("template.dat")
# or
line = model.CreateObject(ObjectType.Line, "MyLine")
```

**Step 3: Run Statics**

```c
// C
C_CalculateStatics(model, NULL, &status);
```

```python
# Python
model.CalculateStatics()
```

```matlab
% MATLAB
model.CalculateStatics()
```

After a successful statics calculation, the model enters the `msInStaticState` / `ofx.msInStaticState` state. Statics results can be extracted via `C_GetStaticResult2`, `C_GetRangeGraph4`, or the Python/MATLAB convenience methods (`StaticResult`, `RangeGraph`, `TimeHistory` with a `StaticState` period).

**Step 4: Run Dynamics**

The model must be in `msInStaticState` or `msSimulationStopped` before running dynamics.

```python
# Python -- run dynamics with optional auto-save
model.RunSimulation(enableAutoSave=True, autoSaveIntervalMinutes=60)
```

In C, `C_RunSimulation` has been superseded by `C_RunSimulation2`. The model state should always be checked after simulation -- `C_RunSimulation` returns `stOK` even when the simulation goes unstable:

```c
C_RunSimulation(model, NULL, &status);
int state;
C_GetModelState(model, &state, &status);
if (state == msSimulationStoppedUnstable) {
    // Handle instability
}
```

**Step 5: Extract Results**

After dynamics, extract time histories, range graphs, spectral densities, and statistics from individual objects. See `OrcaFlexObject.md` for result extraction patterns.

**Step 6: Save and Destroy**

```python
model.SaveData("result.dat")
model.SaveSimulation("result.sim")

# In C:
C_DestroyModel(model, &status);
```

In Python and MATLAB, the Model object's destructor calls `C_DestroyModel` automatically when the reference count reaches zero, provided the Model has ownership of its handle.

### Batch Processing

```python
# Python -- batch processing with progress
model.batchProgressHandler = BatchProgress(model, progress)
model.ProcessBatchScript("myscript.txt", enableAutoSave=False)
```

### Variation and Restart Models

```python
# Variation model -- tracks changes relative to parent
model.NewVariationModel("baseAnalysis.dat")
model.general.SomeSetting = newValue  # Marked as changed

# Restart analysis -- continues from parent's state
model.NewRestartAnalysis("parent.sim")
```

### Object Enumeration

```python
# Python -- access objects by name or iterate
myLine = model["Line1"]
for obj in model.objects:
    print(obj.typeName, obj.handle)
```

## Gotchas and Notes

- **One model per thread**: Each Model handle has thread affinity. Do not call API functions on a Model from a different thread without first calling `DetachFromThread()` on the original thread and `AttachToThread()` on the new thread.
- **State-machine enforcement**: Calling `RunSimulation` when the model is in `msReset` implicitly runs statics first. Calling it in other invalid states produces an error. Always check `model.state` before invoking calculations.
- **Stability is not an error**: `C_RunSimulation` and `model.RunSimulation()` return success (`stOK`) even if the simulation goes unstable. The model will be in `msSimulationStoppedUnstable` state. Always check state after simulation.
- **Memory ownership in C**: When `C_CreateModel` succeeds, the caller owns the handle and must call `C_DestroyModel` to free resources. In Python and MATLAB, the wrapper classes manage this automatically via destructors -- unless a Model was constructed from another Model's handle, in which case ownership is not transferred.
- **Licence dependency**: A Model cannot be created or loaded without a valid OrcaFlex licence. Check `licenceStatus` for how the licence is being provided.
- **Python 3.8--3.11 bug**: On 32-bit Python 3.8 through 3.11, assigning a `dynamicsProgressHandler` may cause a crash. This affects 32-bit builds only.
- **Save format**: Saving with a `.yml` extension produces text-format data files; any other extension (or `.dat`) produces binary data files. Both formats contain the same information.
- **`C_RunSimulation` vs `C_RunSimulation2`**: `C_RunSimulation` is deprecated. New code should use `C_RunSimulation2`, which offers auto-save support.

## See Also

- [[OrcaFlexObject.md]] -- base type for all objects contained within the Model
- [[OrcaFlexLineObject.md]] -- line-specific object subclass with range graph and SHEAR7/VIVA methods
- [[../../orcfxapi/c-api/C_CreateModel.md]] -- C API function for creating a Model
- [[../../orcfxapi/c-api/C_DestroyModel.md]] -- C API function for destroying a Model
- [[../../orcfxapi/c-api/C_CalculateStatics.md]] -- C API function for statics calculation
- [[../../orcfxapi/c-api/C_RunSimulation.md]] -- C API function for running a simulation (superseded by C_RunSimulation2)
- [[../../orcfxapi/structs/TOrcFxAPIHandle.md]] -- opaque handle type definition
- [[../../orcfxapi/python/Model.md]] -- full Python reference for the Model class
- [[../../orcfxapi/matlab/ofxModel.md]] -- full MATLAB reference for the ofxModel class
