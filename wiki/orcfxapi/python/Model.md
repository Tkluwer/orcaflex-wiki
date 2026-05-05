---
title: "Python reference: Model"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,Model.htm"
toc_path: "Python interface|Python reference"
source_hash: "ea1276b08599e57355f9d124ddf49158d5cc2ae3.html"
topics: ["python", "api", "reference", "model"]
entities_referenced: ["Model", "OrcaFlexObject", "ViewParameters", "WaveComponent", "WindComponent", "FrequencyDomainProcessComponent", "Period", "ObjectExtra"]
concepts_referenced: ["python-interface", "model-states", "progress-handlers", "thread-affinity", "frequency-domain", "batch-processing"]
related_pages: ["orcfxapi/python/OrcaFlexObject.md", "orcfxapi/python/OrcFxAPImodule.md", "orcfxapi/source-summaries/Pythoninterface,Introduction.md"]
last_ingested: "2026-05-05"
---
# Python reference: Model

## Summary
The `Model` class is the Python interface representation of an OrcaFlex model. It provides construction methods (empty, from file, with thread count), model state management, data loading/saving (file and memory), simulation execution with progress handlers and autosave, object creation/cloning/destruction, spreadsheet/report generation, view rendering, batch processing, restart analysis, variation models, and frequency domain results.

## Key Content

### Construction
```python
Model(filename=None, threadCount=None, handle=None)
```
- `filename` — optional file to open (tried as .sim first, then .dat)
- `threadCount` — optional number of processing threads (default: CPU core count)
- `handle` — optional handle from another Model instance (for internal/external function use; not for general use)
- If both `filename` and `handle` are omitted, creates an empty model
- When garbage collected with ownership, calls `C_DestroyModel`

### Key Properties
| Property | Description |
|----------|-------------|
| `objects` | Tuple of all objects in the model. Dict access: `model["Name"]` |
| `state` | Current model state (from `C_GetModelState`) |
| `simulationStartTime`, `simulationStopTime`, `simulationComplete` | Simulation timing info |
| `type` | `ModelType.Standard`, `ModelType.Variation`, or `ModelType.Restart` |
| `threadCount` | Number of processing threads (get/set) |
| `latestFileName` | Most recently loaded/saved file (get/set) |
| `warnings` | List of warning texts from the model |
| `waveComponents` | List of `WaveComponent` objects |
| `windComponents` | List of `WindComponent` objects |
| `simulationDrawTime` | Time used by view rendering functions |
| `isTimeDomainDynamics`, `isFrequencyDomainDynamics` | Solution method indicators |
| `canResumeSimulation` | Whether simulation can be resumed |
| `EulerBucklingLimitExceeded` | Whether any line exceeded Euler buckling limit |
| `licenceStatus` | How the OrcaFlex licence is provided |
| `restartParentFileNames`, `restartFileNames` | Restart analysis file chain |
| `targetRestartStateRecordingTimes`, `actualRestartStateRecordingTimes` | Restart recording times |
| `simulationTimeStatus` | Object with `StartTime`, `StopTime`, `CurrentTime` |
| `simulationTimeToGo` | Estimated remaining runtime |
| `recommendedTimeSteps` | Object with `InnerTimeStep`, `OuterTimeStep` |
| `simulationDrawFrequencyDomainSolveType` | FD solve type for drawing (relevant for low freq combined linearisation) |
| `groupFirstChild` | First child in model's group structure |
| `outputBrowserGroupStructureWhenTrackingChanges` | Boolean for variation/restart models |

### Progress Handlers
```python
model.staticsProgressHandler = StaticsProgress(model, progress)
model.dynamicsProgressHandler = DynamicsProgress(model, time, start, stop)
model.progressHandler = PercentProgress(model, percent)
model.batchProgressHandler = BatchProgress(model, progress)
```
- `staticsProgressHandler` — called during `CalculateStatics()` and `InvokeLineSetupWizard()`
- `dynamicsProgressHandler` — called while simulation is running
- `progressHandler` — called during load/save operations
- `batchProgressHandler` — called when running batch scripts
- All handlers return `False` to continue or `True` to cancel
- `PauseSimulation()` can be called from dynamics progress handler
- **Warning**: 32-bit Python 3.8-3.11 bug causes crash with `dynamicsProgressHandler`

### Object Management
| Method | Description |
|--------|-------------|
| `CreateObject(type, name=None)` | Creates new object; returns `OrcaFlexObject` or subclass |
| `DestroyObject(obj)` | Removes object by reference or name |
| `CreateClones(objects, model=None)` | Clones collection of objects (also clones dependencies) |
| `DeleteUnusedTypes()` | Deletes unused type objects |
| `DeleteUnusedVariableDataSources()` | Deletes unused variable data sources |
| `Reset()` | Discards active calculation, returns to reset state |
| `Clear()` | Removes all objects, resets general/environment to defaults, sets model to standard |

### Data Loading/Saving
| Method | Description |
|--------|-------------|
| `LoadData(filename)` | Load data from .dat, .sim (data part), or OrcaWave results file |
| `LoadDataMem(buffer, dataFileType)` | Load data from bytes/bytearray |
| `SaveData(filename)` | Save data file (.yml extension = text, otherwise binary) |
| `SaveDataMem(dataFileType)` | Save data to bytearray |
| `LoadSimulation(filename)` | Load simulation file |
| `LoadSimulationMem(buffer)` | Load simulation from bytes/bytearray |
| `SaveSimulation(filename)` | Save simulation file |
| `SaveSimulationMem()` | Save simulation to bytearray |

### Simulation Execution
```python
RunSimulation(enableAutoSave=False, autoSaveIntervalMinutes=DefaultAutoSaveIntervalMinutes, autoSaveFileName=None)
```
- Includes statics if model is in reset state
- Default autosave interval: 60 minutes

```python
CalculateStatics()
ExtendSimulation(time)  # Add new simulation stage (paused/completed states only)
PauseSimulation()  # Call from within dynamics progress handler
```

### Model State & Variation
| Method | Description |
|--------|-------------|
| `NewVariationModel(parentFileName)` | Sets model as variation model |
| `NewRestartAnalysis(parentFileName)` | Sets model as restart analysis |
| `UseCalculatedPositions(...)` | Equivalent to Model | Use calculated positions menu |
| `UseStaticLineEndOrientations()` | Equivalent to Model | Use static line end orientations menu |

### Logging Control
| Method | Description |
|--------|-------------|
| `DefaultInMemoryLogging()` | Default logging storage policy |
| `DisableInMemoryLogging()` | Disable in-memory logging |
| `ForceInMemoryLogging()` | Force in-memory logging |
| `UseVirtualLogging()` | No log files; post-processing reads directly from simulation file |

### Thread Affinity
```python
DetachFromThread()  # Call from current affinity thread
AttachToThread()    # Call from new thread to transfer affinity
```

### Spreadsheet/Report Generation
`SaveWaveSearchSpreadsheet`, `SaveLineTypesPropertiesSpreadsheet`, `SaveCodeChecksProperties`, `SaveConnectionsReport`, `SaveReferencesReport`, `SaveSummaryResults` — all support .xlsx/.xls/.txt/.csv based on extension. Memory variants (`*Mem`) available for all.

### View Rendering
| Method | Description |
|--------|-------------|
| `defaultViewParameters` | Returns `ViewParameters` with defaults |
| `SaveModelView(filename, viewParameters)` | Save 3D view bitmap |
| `SaveModelViewMem(viewParameters)` | Save 3D view bitmap to bytearray |
| `SaveModelViewMetafile(filename, viewParameters)` | Save enhanced metafile (requires DPI awareness set before import) |
| `SaveModelViewMetafileMem(viewParameters)` | Save enhanced metafile to bytearray |

### Sample Times & Results Collation
| Method | Description |
|--------|-------------|
| `SampleTimes(period)` | Array of sample times within period |
| `SampleCount(period)` | Number of samples within period |
| `SampleTimesCollated(period, restartModels)` | Collated sample times across restart models |

### Frequency Domain Methods
| Method | Description |
|--------|-------------|
| `frequencyDomainProcessComponents(solveType)` | Tuple of `FrequencyDomainProcessComponent` objects |
| `FrequencyDomainResultsFromProcess(process)` | FD results for a process (not variable name) |
| `FrequencyDomainSpectralDensityFromProcess(process)` | FD spectral density for a process |
| `FrequencyDomainSpectralResponseRAOFromProcess(process)` | FD spectral response RAO for a process |
| `FrequencyDomainTimeHistoryFromProcess(process, period, sampleInterval)` | Synthesised time history from process (static value unknown, not added) |
| `FrequencyDomainTimeHistorySampleTimes(period, sampleInterval)` | Sample times for synthesised time history |
| `FrequencyDomainTimeHistorySampleCount(period, sampleInterval)` | Sample count for synthesised time history |

### Additional Methods
| Method | Description |
|--------|-------------|
| `ModuleEnabled(module)` | Check if optional module is enabled |
| `ExecutePostCalculationActions(filename, actionType, treatErrorsAsWarnings)` | Execute post calculation actions |
| `ProcessBatchScript(filename, enableAutoSave, ...)` | Run batch script file |
| `InvokeLineSetupWizard()` | Invokes the line setup wizard |
| `correctExternalFileReferencesHandler` | Callback to fix out-of-date external file references during load |
