---
title: "C_SetNamedValue"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetNamedValue(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpName, INT_PTR Value, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetNamedValue.htm"
source_hash: "6c4505a9c1c7f72749db5a29c222f78c0ea89510.html"
topics: [set, named-value, external-function, coordination, pointer-storage]
related_functions: ["C_GetNamedValue.md", "C_SetCallerLong.md", "C_GetCallerLong.md"]
---
# C_SetNamedValue

## Signature
```c
void C_SetNamedValue(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpName,
    INT_PTR Value,
    int *lpStatus
);
```

## Description
Each OrcaFlex object maintains a table of integers, indexed by a user-specified name, which is intended for use by related external functions to co-ordinate their related working data. The integer type used, `INT_PTR`, is pointer sized to enable you to store pointers in the table.

> **Note:** These tables are cleared when OrcaFlex begins its statics calculation.

Call `C_SetNamedValue` to write to the table. Values can be read from the table by calling `C_GetNamedValue`.

**Unicode/ANSI**: The Unicode function name is `C_SetNamedValueW` and the ANSI function name is `C_SetNamedValueA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an object. |
| lpName | LPCTSTR | IN | The name of the item in the table. |
| Value | INT_PTR | IN | The value to be written to the table. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetNamedValue.md]] -- read a named value from the table
- [[C_SetCallerLong.md]] -- set a caller-defined value per handle
- [[C_GetCallerLong.md]] -- get the caller-defined value
