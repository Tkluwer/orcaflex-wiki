---
title: "C_CalculateStatics"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CalculateStatics(TOrcFxAPIHandle ModelHandle, TStaticsProgressHandlerProc StaticsProgressHandlerProc, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CalculateStatics.htm"
source_hash: "f24fb4bd915795bcd03fadb913fa60332c360df4.html"
topics: ["calculation", "statics"]
related_functions: ["C_GetRangeGraph4.md", "C_GetStaticResult2.md", "C_RunSimulation.md", "C_RunSimulation2.md"]
---
# C_CalculateStatics

## Signature
```c
void C_CalculateStatics(
    TOrcFxAPIHandle ModelHandle,
    TStaticsProgressHandlerProc StaticsProgressHandlerProc,
    int *lpStatus
);
```

## Description
`C_CalculateStatics` performs the OrcaFlex Single Statics calculation. This function is the equivalent of selecting **Calculation | Single statics** from the OrcaFlex menu.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ModelHandle | TOrcFxAPIHandle | IN | The handle of the model. |
| StaticsProgressHandlerProc | TStaticsProgressHandlerProc | IN | A callback function to handle progress notifications. If you do not want to receive progress notification pass `NULL`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
- If the procedure is successful then results can be extracted by calling `C_GetStaticResult2` or `C_GetRangeGraph4`.
- The Unicode function name is `C_CalculateStaticsW` and the ANSI function name is `C_CalculateStaticsA`.

## See Also
- [[C_GetRangeGraph4.md]] -- gets range graph data after statics
- [[C_GetStaticResult2.md]] -- gets statics results
- [[C_RunSimulation.md]] -- runs a dynamic simulation
- [[C_RunSimulation2.md]] -- runs a dynamic simulation (variant)
