---
title: "C_ExtendSimulation"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ExtendSimulation(TOrcFxAPIHandle ModelHandle, double Time, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ExtendSimulation.htm"
source_hash: "40ea9baf3ca4776544b0a5df21f0fd0a8366a39c.html"
topics: ["calculation", "simulation", "extend"]
related_functions: ["C_RunSimulation.md", "C_RunSimulation2.md"]
---
# C_ExtendSimulation

## Signature
```c
void C_ExtendSimulation(
    TOrcFxAPIHandle ModelHandle,
    double Time,
    int *lpStatus
);
```

## Description
`C_ExtendSimulation` adds a new stage to a simulation.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| Time | double | IN | The length of the new stage. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
If the procedure is successful then the simulation can be continued by calling `C_RunSimulation` or `C_RunSimulation2`.

## See Also
- [[C_RunSimulation.md]] -- runs the simulation
- [[C_RunSimulation2.md]] -- runs the simulation (variant)
