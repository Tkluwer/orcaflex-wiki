---
title: "Python external function examples: Current functions"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonexternalfunctionexamples,Currentfunctions.htm"
toc_path: "External functions|Python external functions|Python external function examples"
source_hash: "757953f3687a69b0ed41e5603662fd807af11cde.html"
topics: ["python-external-functions", "examples", "current-functions", "state-storage", "workspace", "coupled-data", "object-tags"]
entities_referenced: ["ExternalFunctionInfo", "Model"]
concepts_referenced: ["external-function-class", "calculate", "initialise", "store-state", "workspace", "dataname", "coupled-data-items", "external-function-calling-order", "moving-average", "json-serialization"]
related_pages: ["Pythonexternalfunctions.md", "Pythonexternalfunctions,ExternalFunctionInfo.md", "Pythonexternalfunctionexamples,Introduction.md", "Pythonexternalfunctionexamples,Currentfunctionsusedelsewhere.md"]
last_ingested: "2026-05-05"
---
# Python external function examples: Current functions

## Summary
This page documents a progressive series of Python external function examples for calculating current speed and direction. Starting with the simplest `IncreasingSpeed` class (only a `Calculate` method), it builds through wind-proportional speed (adding `Initialise` and callbacks to OrcaFlex for wind speed), moving average speed (adding `StoreState` with JSON serialization for state persistence), and finally moving average speed & direction (demonstrating coupled data items shared via `info.Workspace` and `info.DataName`). This is the recommended starting point for learning Python external functions.

## Key Content

### Overview
This example comprises the Python script `CurrentFunctionExamples.py`, an OrcaFlex model `CurrentExamples.dat` and a workspace file.

Open the model in OrcaFlex and the Python module in your preferred editor. On the variable data form in OrcaFlex there are external function variable data sources set up for each of the examples. And on the current page of the environment data form you can select which variable data source is used for the current speed (and direction, for the last example).

### Increasing speed
The simplest Python external function is the Python class `IncreasingSpeed`, which implements just one method, `Calculate`. This method sets `info.Value` to give a current speed that is zero in the build-up stage (simulation time less than zero) and rises steadily after that.

For details of the `info` object that is passed by OrcaFlex to all the external function methods, see `ExternalFunctionInfo`.

### Wind-proportional speed
Suppose we want our surface current speed to depend on the wind speed. The `WindProportionalSpeed` class shows how this can be done.

The OrcaFlex model uses a spectral wind speed, and the `Calculate` method of the `WindProportionalSpeed` class calls OrcaFlex back to get the instantaneous wind speed and then set the current speed accordingly. This example uses an `Initialise` method, so that it can initialise some variables once at the start, which avoids wastefully setting them at each time step in the `Calculate` method.

The constant parameters that are initialised in the `Initialise` method could be more conveniently specified in the OrcaFlex model, using object tags. Later examples in this documentation demonstrate how this can be done.

### Moving average speed
To get a smoother current variation, we might want to use a moving average of the wind speed, rather than the instantaneous wind speed. To do this we need to keep a history of the recent wind speed values, and this means that we also need to store and restore this information if the simulation is paused and saved.

The class `MovingAverageSpeed` shows how this is done. If the simulation is paused and saved, then the `StoreState` method will be called and anything it puts in `info.StateData` will be stored in the simulation file. When the saved simulation is re-opened and continued the `Initialise` method will be called again, but this time the attribute `info.StateData` will contain what was stored by `StoreState`. This information is used to re-initialise the external function to the state it was in when the simulation file was stored.

The `json` module is used to serialise our Python state data into a form suitable to be saved in the OrcaFlex simulation file, and to restore it again when the simulation file is reloaded.

### Moving average speed & direction
Often the external function wants to handle more than one data item. The `MovingAverageSpeedAndDirection` example shows how to do something similar, setting both the current speed and current direction using a single external function class.

When the simulation is run OrcaFlex now creates two instances of the `MovingAverageSpeedAndDirection` class, one for current speed and one for current direction. The class methods will be called twice, once for current speed and once for current direction, in that order. The methods can tell which instance is being called using the `info.DataName` attribute.

For this external function we want to do combined speed and direction calculations, and do most of them only once, not once per instance. In this class each of the methods does the bulk of the work when it is called for current speed, which is called first, as noted in external function calling order. In the call for speed the calculated current direction value is saved in the `info.Workspace` attribute, which is shared at the model level and can be accessed by both instances of the class.

The `StoreState` method now needs to store more than one piece of state data, so for clarity it stores a dictionary containing the information it requires using the Python built-in `json` module.

## Cross-References
- [[Pythonexternalfunctions.md|Python External Functions]] -- main documentation
- [[Pythonexternalfunctions,ExternalFunctionInfo.md|ExternalFunctionInfo]]
- [[Pythonexternalfunctionexamples,Introduction.md|Python External Function Examples: Introduction]]
- [[Pythonexternalfunctionexamples,Currentfunctionsusedelsewhere.md|Current functions used elsewhere]]
- External Function Calling Order concept (not yet ingested)
