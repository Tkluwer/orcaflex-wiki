---
title: "C_ExternalFunctionPrint"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_ExternalFunctionPrint(LPCTSTR lpText, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_ExternalFunctionPrint.htm"
source_hash: "8e9709b8db2c1caf1acf75401772343b6a8d95a3.html"
topics: ["general", "external-function", "output"]
related_functions: []
---
# C_ExternalFunctionPrint

## Signature
```c
void C_ExternalFunctionPrint(
    LPCTSTR lpText,
    int *lpStatus
);
```

## Description
Call `C_ExternalFunctionPrint` to append text to the OrcaFlex external code output window.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpText | LPCTSTR | IN | The text to be output to the external code output window. Text will be appended to the last line of the window. If you wish to terminate a line, include a line feed character, code 0x0A. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_ExternalFunctionPrintW` and the ANSI function name is `C_ExternalFunctionPrintA`.
