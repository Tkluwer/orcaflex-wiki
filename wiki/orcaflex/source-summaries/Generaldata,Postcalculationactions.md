---
title: "General data: Post calculation actions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Postcalculationactions.htm"
toc_path: "Modelling, data and results|General data"
source_hash: "7e9a2749556aabf5d0d6f73702ec779c7514aaf8.html"
topics: [post-calculation-actions, automation, post-processing, python, command-script, batch-processing, distributed-orcaflex, embedded-python]
entities_referenced: [Line]
concepts_referenced: [post-calculation-actions, batch-processing, distributed-orcaflex, embedded-python, in-process-python, command-script, post-processing, automation, OrcFxAPI, MATLAB, simulation-file]
related_pages: []
last_ingested: "2026-05-05"
---
# General data: Post calculation actions

## Summary
This page documents post calculation actions, a mechanism for integrating custom post-processing into the OrcaFlex automation workflow. Two action types are supported: in-process Python actions (executed by an embedded Python interpreter before the simulation file is saved) and command script actions (executed in a separate process after the file is saved). The page provides complete details on both types, including the sequence of events, the `info` object attributes available to scripts, progress reporting, and worked examples for Python and MATLAB. It also covers debugging strategies.

## Key Content

Post calculation actions provide a means to include post-processing as part of your wider OrcaFlex automation process. A model can define one or more post calculation actions. The actions can be executed after a static analysis is completed or after a dynamic analysis is completed. Post calculation actions are executed when you perform a calculation using batch mode or Distributed OrcaFlex (requires version 5 or later). Post calculation actions can also be invoked from the OrcaFlex programming interface, and interactively from the calculation menu for debugging purposes. Note that post calculation actions are not executed automatically when an analysis is performed interactively in OrcaFlex.

There are two types of post calculation action: **in-process Python** actions and **command script** actions.

### In-process Python actions

> **Note:** See Python Interface: Installation for more information on installing Python, and on the embedded Python distribution that can be automatically installed as part of the OrcaFlex installation process.

This action type takes advantage of the Python interface to OrcaFlex. The script is run inside the OrcaFlex process, by an embedded Python interpreter. The benefit of using an in-process execution model is that the script has direct access to the same model that OrcaFlex used to perform the analysis. This is in contrast to the command script actions which need to start separate processes to execute the script, and then load the model and simulation file into memory. In fact an in-process Python action is executed *before* the simulation file is saved.

The action is specified by a Python script containing Python code. The script must define a function named `Execute` which receives a single parameter. The sequence of events that are carried out around the action's execution is as follows:

1. The OrcaFlex analysis, either statics or dynamics, is performed.
2. The embedded Python engine is loaded into the process.
3. The action's specified script is imported.
4. The `Execute` function is called.
5. Control returns to OrcaFlex which then saves the simulation file.

The single parameter that is received by the `Execute` function can be named whatever you like: for the sake of discussion, we adopt the convention of naming it `info`. The `info` object defines the following attributes: `model`, `params`, `modelDirectory` and `modelFileName`.

- The `model` attribute is an instance of the `Model` class defined in the `OrcFxAPI` module. Through this object you can perform your post-processing in exactly the same way as with a standalone Python script.
- The `params` attribute is a string containing the Parameters text specified on the data form.
- The `modelDirectory` and `modelFileName` attributes provide information about the file on which the analysis was performed. The `modelFileName` attribute contains the absolute path of the simulation file. Note that the simulation file is yet to be saved. You would typically use `modelFileName` to create the file name for any output files that your post-processing script saves. The `modelDirectory` attribute is simply the name of the directory that contains `modelFileName`.

Post-processing actions can be quite time consuming. If you wish to report progress, you can call `model.ReportActionProgress(progressText)`. OrcaFlex will then display the contents of the string `progressText` in the batch form's list of jobs. If the action is executing in the context of Distributed OrcaFlex, then the progress text will appear in the Distributed OrcaFlex viewer's list of jobs.

### Command script actions
If your post-processing tool of choice is other than Python, then you must use the command script action type. This action type executes in a separate process. The sequence of events is a little different for command script actions:

1. The OrcaFlex analysis, either statics or dynamics, is performed.
2. OrcaFlex saves the simulation file.
3. A new command interpreter (cmd) process is created.
4. The command interpreter executes the commands in the action's script.

Since the command interpreter cannot perform OrcaFlex post-processing, your script will typically contain a command to launch another process that can. For example you may launch a MATLAB process.

> **Note:** Command scripts that invoke MATLAB cannot be used when processing using Distributed OrcaFlex. Distributed OrcaFlex runs as a Windows service which does not allow interaction with the desktop, and the MATLAB executable always interacts with the desktop.

The command script has access to the same information that is passed to in-process Python actions. However, for a command script these values are passed using environment variables with the following names: `PostCalcActionParams`, `PostCalcActionModelDirectory` and `PostCalcActionModelFileName`.

Progress is reported simply by writing to the standard output device. If your process buffers the standard output then you will need to flush those buffers in order for the progress to be delivered to OrcaFlex in a timely manner.

> **Note:** MATLAB uses its own console which captures the standard output and standard error output buffers. Consequently these outputs are not available to OrcaFlex to display.

## Data

Each post calculation action is defined by the following data.

### Run after
Determines whether the action is run after the static analysis, or after the dynamic analysis.

> **Note:** Command script actions that are scheduled to run after statics are sometimes not executed. If the overall analysis is a dynamic analysis, then a command script action will not execute after the statics calculation. The issue is that the statics calculation is performed as a pre-requisite step for the ultimate dynamic analysis, but the simulation file is not saved until the dynamic simulation is completed. On the other hand, in-process Python actions can run because they are not dependent on the existence of the simulation file. This issue is not usually a problem since, commonly, a single set of OrcaFlex data files is designed with *either* static analysis *or* dynamic analysis in mind, and the post calculation actions would be configured to run after statics or dynamics respectively. Furthermore, both types of action can extract *static* results after a *dynamic* simulation.

### Action type
Specifies whether the action is an **in-process Python** action or a **command script** action.

### Action source
Specifies whether the script is **embedded** directly in the data, or defined in an **external file**.

### Script (embedded scripts only)
The action script.

### Script file name (external files only)
The file name of the action script. You can give either its full path or a relative path.

### Parameters (external files only)
Text which is passed to the action. This text can be used for whatever purposes you like. For example, you could define a list of results that are to be extracted.

### Skip simulation file save
Suppresses the saving of simulation files when running in batch mode or Distributed OrcaFlex (i.e. whenever post calculation actions are active). This is useful if the post calculation action extracts all the output you need from the simulation. Skipping the saving of the simulation file allows you to reduce storage and bandwidth demands.

Note that this data item is only available if there are some actions defined. And the data item can only be checked if *all* of the actions are in-process Python actions, since command script actions rely on the presence of a simulation file.

## Examples

### In-process Python example
```
import os.path

def Execute(info):
    line = info.model["Line1"]
    tension = line.TimeHistory("Effective tension", objectExtra=OrcFxAPI.oeEndA)
    outputFileName = os.path.splitext(info.modelFileName)[0] + ".txt"
    with open(outputFileName, "w") as f:
        f.write(line.name + " End A effective tension\n")
        for value in tension:
            f.write(str(value) + "\n")
```

> **Note:** The `OrcFxAPI` module is imported implicitly into your post calculation action module by the host OrcaFlex process. Therefore, post calculation action code can access the implicitly imported `OrcFxAPI` module without explicitly importing it, as is demonstrated in this example. In some cases it is permitted to explicitly import the `OrcFxAPI` module, and in some cases this is not permitted. Full details are provided in the Python API documentation.

> **Note:** If you are extracting large numbers of time histories, it is significantly more efficient to make a single call to `OrcFxAPI.GetMultipleTimeHistories()` than it is to make multiple calls to `modelObject.TimeHistory()`.

### Command script example (MATLAB)
Command script (`script.bat`):
```
rem Requires that matlab.exe is on the system path.
rem Alternatively, set the PATH variable here:
rem     set path=path\to\matlab\bin;%path%
matlab.exe -wait -nodesktop -minimize -r "PostProcess, exit"
```

> **Note:** If there is no explicit **exit** command then MATLAB will remain open and not return to OrcaFlex. If an error occurs within the script then the exit command in the script.bat file will not be reached, so we need to include **try**...**catch** statements around our code to trap an error and exit with an error code to OrcaFlex.

## Development, debugging and testing
Post calculation actions are typically invoked in batch mode or by Distributed OrcaFlex. However, when developing the post calculation action code, this can be inconvenient. As an aid to debugging and testing, post calculation actions can be invoked interactively from the calculation menu. Note that the model must be in the statics complete or the dynamics complete model state in order to invoke the actions interactively.

An alternative is to use a short Python script to load the simulation file, via the Python interface, and then invoke the post calculation actions:

```python
import sys
import OrcFxAPI

for file in sys.argv[1:]:
    model = OrcFxAPI.Model(file)
    model.ExecutePostCalculationActions(file, OrcFxAPI.PostCalculationActionType.InProcPython)
```

An advantage to this approach is that, if you are using a Python debugger, you can step through your post calculation action using that debugger.

### Debugging MATLAB command scripts
As noted previously, MATLAB does not output to the conventional standard output and error buffers. To capture error information from a script, the following methods can be used:

1. Run your script in the MATLAB GUI first to test for obvious errors. You will need to change the working directory of MATLAB to the location of your model and script, and you will need to substitute values for the environment variables set by OrcaFlex.
2. Modify your scripts to remove the **exit** commands and run the model in the OrcaFlex batch form. If an error occurs in your script, the MATLAB console will remain open for you to see the error message.
3. Modify the **catch** statement in your script to output the error details to a file.

## Cross-References
- Python Interface: Installation (OrcFxAPI)
- Python Interface: Introduction
- MATLAB Interface: Installation
- Batch processing
- Distributed OrcaFlex
- OrcaFlex spreadsheet (post-processing)
- Calculation menu (execute post calculation actions)
- Automation introduction (OrcFxAPI)
- Relative paths
- Model states
