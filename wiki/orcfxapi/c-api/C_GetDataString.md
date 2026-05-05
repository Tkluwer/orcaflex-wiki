---
title: "C_GetDataString"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetDataString(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, LPTSTR lpData, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDataString.htm"
source_hash: "5779b20352ce2b8b5aa1729c735519f9aaa4cbf6.html"
topics: [c-api, data-access, string]
related_functions: ["C_SetDataString.md", "C_GetDataDouble.md", "C_GetDataInteger.md", "C_GetDataType.md", "C_DataRequiresIndex.md"]
---
# C_GetDataString

## Signature
```c
int C_GetDataString(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    LPTSTR lpData,
    int *lpStatus
);
```

## Description
Call `C_GetDataString` to get the value of a string data item. To find out how much memory to allocate, call `C_GetDataString` passing `NULL` as the `lpData` parameter and use the return value to determine how much memory to allocate.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. |
| Index | int | IN | If the data item is part of a table then this is the row number of the table. The first row in the table is always 1. If the data item is not part of a table then this parameter is ignored. You can use `C_DataRequiresIndex` to determine whether or not an index is required. |
| lpData | LPTSTR | OUT | Points to a block of memory to receive the data item string. The block of memory must be large enough for the string. Pass `NULL` to query the required string length. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The length of the data item string (including the null-terminating character). If `lpData` is `NULL`, this value can be used to allocate a properly sized buffer. |

## Notes
The Unicode function name is `C_GetDataStringW` and the ANSI function name is `C_GetDataStringA`.

## See Also
- [[C_SetDataString.md]] -- sets a string data item
- [[C_GetDataDouble.md]] -- gets a floating point data item
- [[C_GetDataInteger.md]] -- gets an integer data item
- [[C_GetDataType.md]] -- gets the data type of a data item
