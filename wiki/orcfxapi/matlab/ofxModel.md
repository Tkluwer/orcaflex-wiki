---
title: "MATLAB reference: ofxModel"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxModel([filename][, createModelParams])"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxModel.htm"
source_hash: "911cb1902b820174c653370168c360484501106f.html"
topics: [matlab, model, simulation]
related_functions: ["ofx.md", "ofxObject.md", "ofxLineObject.md", "ofxVesselObject.md"]
---
# MATLAB reference: ofxModel

## Description
The class `ofxModel` is the MATLAB interface representation of an OrcaFlex model.

## Construction
```matlab
ofxModel([filename][, createModelParams])
ofxModel(modelHandle)
```
Creates a new OrcaFlex model object. If `filename` is specified, attempts to open as simulation file first, data file second. If `modelHandle` is specified (from another `ofxModel`), creates a copy without ownership. If no parameters, creates an empty model. See `C_CreateModel`. The optional `createModelParams` specifies thread count via `CreateModelParams`. When destroyed, calls `C_DestroyModel`.

## Properties

### State and simulation
| Name | Description |
|------|-------------|
| state | Current model state: `ofx.msReset`, `ofx.msCalculatingStatics`, `ofx.msInStaticState`, `ofx.msSimulationStopped`, `ofx.msSimulationStoppedUnstable`. |
| simulationComplete | Returns true if simulation has completed. |
| simulationStartTime / simulationStopTime | Simulation start and stop times. |
| simulationTimeStatus | Structure with `StartTime`, `StopTime`, `CurrentTime`. |
| simulationTimeToGo | Estimated remaining runtime for long-running simulation. |
| simulationDrawTime | Get/set simulation time used by drawing functions. |
| simulationDrawFrequencyDomainSolveType | Get/set frequency domain solve type for drawing: `ofx.fdstLatest`, `ofx.fdstWaveFrequency`, `ofx.fdstLowFrequency`. |
| recommendedTimeSteps | Structure with `InnerTimeStep`, `OuterTimeStep`. |
| canResumeSimulation | Whether simulation can be resumed after save/load. |
| targetRestartStateRecordingTimes | Target times for mid-simulation restart state recording. |
| actualRestartStateRecordingTimes | Actual times where mid-simulation restart state was recorded. |
| EulerBucklingLimitExceeded | Whether a line has exceeded Euler buckling limit. |
| isFrequencyDomainDynamics / isTimeDomainDynamics | Dynamics method indicators. |

### Licensing
| Name | Description |
|------|-------------|
| dongleName, dongleAccessMode, donglePort, dongleServer, licenceFileLocation | Dongle/licence details (not available for FlexNet). |
| licenceStatus | String detailing how licence is provided. |

### Model management
| Name | Description |
|------|-------------|
| latestFileName | Most recently loaded or saved file name. Can be assigned. |
| type | Model type: `ofx.mtStandard`, `ofx.mtVariation`, or `ofx.mtRestart`. Can be set to `ofx.mtStandard` only. |
| outputBrowserGroupStructureWhenTrackingChanges | Boolean for group structure in text data files for variation/restart types. |
| restartParentFileNames | Full chain of parent file names for restart analysis. |
| restartFileNames | Full chain of file names including this model and parents. |
| threadCount | Get/set number of processing threads. |
| objects | Cell array of `ofxObject` instances for each model object. |
| groupFirstChild | First child in model's group structure. |
| waveComponents | Structure array of wave components (`TWaveComponent2`). |
| windComponents | Structure array of wind components (`TWindComponent`). |
| frequencyDomainProcessComponents | Structure array of frequency domain process components. |
| defaultViewParameters | Structure representing `TViewParameters`. Additional attributes: `RelativeToObject`, `DisturbanceVessel`, `Filter`. |
| warnings | Cell array of warning texts. |

### Progress handlers
`staticsProgressHandler`, `dynamicsProgressHandler`, `progressHandler`, `batchProgressHandler` — assignable functions for progress callbacks during statics, dynamics, handle operations, and batch scripts respectively.

## Methods

### Object management
- **CreateObject(type[, name])** — creates a new model object. Calls `C_CreateObject`.
- **DestroyObject(obj)** — removes an object from the model. Calls `C_DestroyObject`.
- **CreateClones(objects[, model])** — creates clones of objects with their dependencies.

### Model state
- **Reset** — discards active calculation, returns to reset state.
- **Clear** — removes all objects, returns data to defaults, sets to standard model.
- **NewVariationModel(parentFileName)** — sets model to variation model.
- **NewRestartAnalysis(parentFileName)** — sets model to restart analysis.
- **DeleteUnusedTypes** — deletes unused types via `C_ModifyModel`.
- **DeleteUnusedVariableDataSources** — deletes unused variable data sources.

### Logging
- **DefaultInMemoryLogging / DisableInMemoryLogging / ForceInMemoryLogging** — control logging storage policy.
- **UseVirtualLogging** — enables virtual logging.

### File I/O
- **LoadData(filename)** — load model data from file (data, simulation, or OrcaWave results).
- **LoadDataMem(buffer[, dataFileType])** — load model data from memory.
- **SaveData(filename)** — save model data. `.yml` extension saves text, otherwise binary.
- **SaveDataMem([dataFileType])** — save model data to memory.
- **LoadSimulation(filename)** — load simulation file.
- **LoadSimulationMem(buffer)** — load simulation from memory.
- **SaveSimulation(filename)** — save simulation.
- **SaveSimulationMem** — save simulation to memory.

### Calculation
- **CalculateStatics** — run statics calculation. Calls `C_CalculateStatics`.
- **RunSimulation([enableAutoSave, autoSaveFileName[, autoSaveIntervalMinutes]])** — run simulation with optional auto-save.
- **ExtendSimulation(time)** — extends simulation by adding a new stage. Only when paused or completed.
- **PauseSimulation** — pauses running simulation (from progress handler). Calls `C_PauseSimulation`.
- **InvokeLineSetupWizard()** — invokes line setup wizard.
- **ProcessBatchScript(filename[, ...])** — runs batch script with optional auto-save.
- **ExecutePostCalculationActions(filename, actionType[, treatExecutionErrorsAsWarnings])** — executes post calculation actions.

### View and graphics
- **SaveModelView(filename[, viewParameters])** — saves bitmap of model view.
- **SaveModelViewMem([viewParameters])** — saves bitmap to memory.
- **SaveModelViewMetafile(filename[, viewParameters])** — saves enhanced metafile.
- **SaveModelViewMetafileMem([viewParameters])** — saves enhanced metafile to memory.

### Spreadsheets and reports
- **SaveWaveSearchSpreadsheet**, **SaveLineTypesPropertiesSpreadsheet**, **SaveCodeChecksProperties**, **SaveConnectionsReport**, **SaveReferencesReport**, **SaveSummaryResults**(filename[, abbreviated]).

### Results
- **SampleTimes([period])** — returns sample times within specified period.
- **SampleTimesCollated([period][, restartModels])** — sample times collated for restart models.
- **FrequencyDomainResultsFromProcess**, **FrequencyDomainSpectralDensityFromProcess**, **FrequencyDomainSpectralResponseRAOFromProcess** — frequency domain results from process.

### Other
- **UseCalculatedPositions([setLinesToUserSpecifiedStartingShape][, simulationTime])** — sets positions from calculation.
- **UseStaticLineEndOrientations()** — uses static line end orientations.

## See Also
- [[ofx.md]] — static utility class
- [[ofxObject.md]] — base class for model objects
- [[ofxLineObject.md]] — line object subclass
- [[ofxVesselObject.md]] — vessel object subclass
