---
title: "C_DisableInMemoryLogging"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DisableInMemoryLogging(TOrcFxAPIHandle ModelHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DisableInMemoryLogging.htm"
source_hash: "384b040e7b9772d19bab495274baa7c09f5c786a.html"
topics: ["general", "logging"]
related_functions: ["C_DefaultInMemoryLogging.md", "C_ForceInMemoryLogging.md", "C_UseVirtualLogging.md", "C_CreateModel.md"]
---
# C_DisableInMemoryLogging

## Signature
```c
void C_DisableInMemoryLogging(
    TOrcFxAPIHandle ModelHandle,
    int *lpStatus
);
```

## Description
Call `C_DisableInMemoryLogging` to force all log files to be stored on disk.

OrcaFlex uses log files to store the logged values from a simulation. Log files are either held in memory or stored in temporary disk files. An OrcaFlex simulation file essentially comprises the data file and the log file: when OrcaFlex saves a simulation, the log file is copied to the simulation file.

Storing the log file in memory results in faster read and write access. However, system memory is a limited resource and it is quite possible to have log files which are larger than the total available system memory. Multithreading compounds this problem since, if multiple simulations are running simultaneously, then they each require a separate log file. OrcaFlex will only use an in-memory log if there is sufficient memory available.

There are two main scenarios to consider:

1. When running a simulation, OrcaFlex writes to the log file. The performance benefits of in-memory logging are less significant when running simulations, because the time spent performing the calculations tends to dominate the time spent logging.
2. When post-processing results, OrcaFlex reads from the log file. Here the time spent reading the log is rather more significant, and the performance benefit of in-memory logging is very valuable.

This analysis suggests the following strategy: use file-based logs when running simulations, and in-memory log files when extracting results. This avoids consuming a lot of system memory resources for minimal performance gain. OrcaFlex implements this strategy as follows:

1. Models run from the OrcaFlex batch form always use file-based logs.
2. Models run from Distributed OrcaFlex always use file-based logs.
3. Models accessed interactively use in-memory logs (provided that sufficient memory is available).

The `C_DefaultInMemoryLogging`, `C_DisableInMemoryLogging` and `C_ForceInMemoryLogging` functions enable you to implement a similar policy for your application.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
Existing log files are not converted between disk files and in-memory files. Therefore the typical use is to call this function immediately after calling `C_CreateModel`.

## See Also
- [[C_DefaultInMemoryLogging.md]] -- uses the default logging storage policy
- [[C_ForceInMemoryLogging.md]] -- forces in-memory logging
- [[C_UseVirtualLogging.md]] -- uses virtual logging
