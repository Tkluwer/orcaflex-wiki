---
title: "Python interface: Running models"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythoninterface,Runningmodels.htm"
toc_path: "Python interface"
source_hash: "266491de35a467f443e993c15dec9e65963f8720.html"
topics: ["python", "api", "model", "simulation", "statics", "batch"]
entities_referenced: ["Model"]
concepts_referenced: ["model-states", "simulation", "progress-handlers", "batch-processing"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Results.md", "orcfxapi/python/Model.md"]
last_ingested: "2026-05-05"
---
# Python interface: Running models

## Summary
How to open OrcaFlex files, run simulations, calculate statics, save results, process batch scripts, and set up progress reporting/cancellation handlers via the Python interface.

## Key Content

### Opening Files
To open an existing OrcaFlex file, create a `Model` object with a file name as constructor parameter:

```python
model = OrcFxAPI.Model("MyFile.dat")   # data file
model = OrcFxAPI.Model("MyFile.sim")   # simulation file
```

Alternatively, use an existing `Model` instance:
```python
model = OrcFxAPI.Model()
model.LoadData("MyFile.dat")
model.LoadSimulation("MyFile.sim")
```

### Running Simulations
To run a simulation (which also calculates statics if the model is in reset state):
```python
model.RunSimulation()
```

To calculate statics only:
```python
model.CalculateStatics()
```

### Model State
Determine the model state via the `state` property:
```python
modelstate = model.state  # returns e.g. Reset or SimulationStopped
```

### Saving Files
```python
model.SaveSimulation("MyFile.sim")
model.SaveData("MyFile.dat")
```

### Batch Scripts
Normally the OrcaFlex spreadsheet is the most effective way of creating and running batch scripts, but this can also be done through the Python API:
```python
model.ProcessBatchScript("MyScript.txt")
model.LoadSimulation("GeneratedModel.sim")
```

### Progress Reporting and Cancelling
Progress handlers can be set for statics, dynamics, batch scripts, and other operations. The handler also allows cancelling or pausing a long-running operation:

```python
def DynamicsProgressHandler(model, time, start, stop):
    Cancel = False
    DoSomethingWithProgressUpdate(start, time, stop)
    if TestForPause():
        model.PauseSimulation()
    else:
        Cancel = TestForCancel()
    return Cancel

model.dynamicsProgressHandler = DynamicsProgressHandler
model.LoadData("LongRunningModel.dat")
model.RunSimulation()
```
