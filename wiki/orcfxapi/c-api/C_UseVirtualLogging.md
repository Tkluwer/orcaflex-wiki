---
title: "C_UseVirtualLogging"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_UseVirtualLogging(TOrcFxAPIHandle ModelHandle, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_UseVirtualLogging.htm"
source_hash: "c901521f2897b47a8d33819478375144f6266d35.html"
topics: [virtual-logging, post-processing, performance, simulation]
related_functions: ["C_DisableInMemoryLogging.md"]
---
# C_UseVirtualLogging

## Signature
```c
void C_UseVirtualLogging(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_UseVirtualLogging` to speed up post-processing of simulation files, in certain scenarios.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Remarks
OrcaFlex uses log files to store the logged values from a simulation. Log files are either held in memory or stored in temporary disk files. An OrcaFlex simulation file essentially comprises the data file and the log file: when OrcaFlex saves a simulation, the log file is copied to the simulation file.

When post-processing results it is often more efficient to avoid the creation of a log file and simply read the log directly from the simulation file -- this is known as virtual logging.

Virtual logging is particularly beneficial when post-processing multiple simulation files in parallel. This is because virtual logging avoids overloading the file I/O system of the machine with multiple simultaneous reads of large simulation files. Instead small blocks of data are read on demand which often proves to be more efficient.

In addition, if you are only extracting results for a relatively short period of time (where relative means in comparison with the entire simulation duration) then virtual logging is usually more efficient. In such a scenario it is wasteful to read the entire simulation file when you only wish to extract results for a small portion of it and virtual logging takes advantage of this. OrcaFlex uses virtual logging when performing fatigue analyses.

You must call `C_UseVirtualLogging` before loading a simulation file. Once you have enabled virtual logging for a model, you will not be able to run, save or extend simulation files since these actions are not compatible with virtual logging.

## See Also
- [[C_DisableInMemoryLogging.md]] -- disable in-memory logging
