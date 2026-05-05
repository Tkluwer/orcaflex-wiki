---
title: "C_GetNamedValue"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "INT_PTR C_GetNamedValue(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpName, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetNamedValue.htm"
source_hash: "7425de26102707ffe7290f034e6986e0d8bf54dd.html"
topics: [c-api, named-value, table, caller-data]
related_functions: ["C_SetNamedValue.md", "C_GetCallerLong.md", "C_SetCallerLong.md"]
---
# C_GetNamedValue

## Signature
```c
INT_PTR C_GetNamedValue(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpName,
    int *lpStatus
);
```

## Description
Each OrcaFlex object maintains a table of integers, indexed by a user-specified name, which is intended for use by related external functions to co-ordinate their related working data. The integer type used, `INT_PTR`, is pointer sized to enable you to store pointers in the table.

**Note:** These tables are cleared when OrcaFlex begins its statics calculation.

Call `C_GetNamedValue` to read from the table. Values can be written to the table by calling `C_SetNamedValue`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of an object. |
| lpName | LPCTSTR | IN | The name of the item in the table. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| INT_PTR | The value stored in the table. If no value has been stored in the table then 0 is returned. |

## Notes
The Unicode function name is `C_GetNamedValueW` and the ANSI function name is `C_GetNamedValueA`.

## See Also
- [[C_SetNamedValue.md]] -- writes a value to the named table
- [[C_GetCallerLong.md]] -- gets the caller defined value
- [[C_SetCallerLong.md]] -- sets the caller defined value
