---
title: "MATLAB interface: Running models"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABinterface,Runningmodels.htm"
toc_path: "MATLAB interface"
source_hash: "a4b80bbf34f36951a7469d94b519742d87c78a43.html"
topics: ["matlab-interface", "simulation", "model-state", "batch-scripts", "progress-reporting", "cancellation"]
entities_referenced: ["ofxModel"]
concepts_referenced: ["model-state", "statics", "simulation", "load-data", "load-simulation", "save-simulation", "save-data", "batch-script", "progress-handler", "cancel-simulation", "pause-simulation"]
related_pages: ["MATLABinterface,Introduction.md", "MATLABinterface,Results.md", "MATLABinterface,Creatingobjects.md"]
last_ingested: "2026-05-05"
---
# MATLAB interface: Running models

## Summary
This page documents how to load, run, and save OrcaFlex models using the MATLAB interface. It covers opening existing data and simulation files, running simulations (which also calculates statics if needed), calculating statics alone, checking model state, saving results, processing batch scripts, and setting progress handlers with support for cancellation and pausing of long-running operations.

## Key Content

### Opening existing files
To open an existing OrcaFlex file from within MATLAB you can either create a new `ofxModel` object with a file name as a constructor parameter:

```matlab
model = ofxModel('MyFile.dat')
```

or use an existing `ofxModel` instance and open a data or simulation file like this:

```matlab
model = ofxModel
model.LoadData('MyFile.dat')
model.LoadSimulation('MyFile.sim')
```

### Running simulations
To run a simulation (which also calculates statics if the model is in 'Reset' state), use:

```matlab
model.RunSimulation
```

To calculate statics only use the call:

```matlab
model.CalculateStatics
```

### Model state
You can determine what state the Model is in by reading the `state` property of `ofxModel`:

```matlab
modelstate = model.state
```

The return value, `modelstate`, will be equal to one of the following constants:

```matlab
ofx.msReset
ofx.msCalculatingStatics
ofx.msInStaticState
ofx.msSimulationStopped
ofx.msSimulationStoppedUnstable
```

### Saving files
To save a simulation or data file use the following calls:

```matlab
model.SaveSimulation('MyFile.sim')
model.SaveData('MyFile.dat')
```

Results can now be extracted from the `ofxModel` object, see MATLAB interface: Results.

### OrcaFlex Batch Scripts
Normally using the OrcaFlex spreadsheet is the most effective way of creating and running batch scripts and post-processing the results, but this can also be done through MATLAB if necessary. Use the `ProcessBatchScript` command of the `ofxModel` object, for example:

```matlab
model.ProcessBatchScript('MyScript.txt')
model.LoadSimulation('GeneratedModel.sim')
```

### Progress Reporting and Cancelling
Progress handlers can be set for statics, dynamics, processing batch scripts and other `TOrcFxAPIHandle` running operations, see `ProgressHandlers`. The progress handler also gives the opportunity to cancel a long running operation, and the dynamics progress handler allows the operation to be paused. The following example sets a dynamics progress handler:

```matlab
% Define a function which will handle the progress callback:
function cancel = DynamicsProgressHandler(model, time, start, stop)
    cancel = false;
    % Do something with the progress information, such as report it
    DoSomethingWithProgressInfo(time, start, stop);
    % Call your function to check if pausing is required
    if TestForPause
        model.PauseSimulation;
    end
    % Call your function to check if the operation should be cancelled
    cancel = TestForCancel;
end

% Code to set the progress handler and run it
model.dynamicsProgressHandler = @DynamicsProgressHandler
model.LoadData('LongRunningModel.dat')
model.RunSimulation
```

## Cross-References
- [[MATLABinterface,Introduction.md|MATLAB interface: Introduction]]
- [[MATLABinterface,Results.md|MATLAB interface: Results]]
- [[MATLABinterface,Creatingobjects.md|MATLAB interface: Creating objects]]
- `ofxModel` reference (not yet ingested: MATLABreference,ofxModel.htm)
- `ProgressHandlers` reference (not yet ingested: MATLABreference,ofxModel.htm#ProgressHandlers)
