---
title: "C_GetDataInteger"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDataInteger(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, int *lpData, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDataInteger.htm"
source_hash: "9d63a11bcef509493d5bdfdf9ac16d57224ad24d.html"
topics: [c-api, data-access, integer]
related_functions: ["C_SetDataInteger.md", "C_GetDataDouble.md", "C_GetDataString.md", "C_GetDataType.md", "C_DataRequiresIndex.md", "C_GetDataRowCount.md"]
---
# C_GetDataInteger

## Signature
```c
void C_GetDataInteger(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    int *lpData,
    int *lpStatus
);
```

## Description
Call `C_GetDataInteger` to get the value of an integer data item.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. |
| Index | int | IN | If the data item is part of a table then this is the row number of the table. The first row in the table is always 1. If the data item is not part of a table then this parameter is ignored. You can use `C_DataRequiresIndex` to determine whether or not an index is required. |
| lpData | int* | OUT | Points to a variable which receives the value of the data item. If the data item itself represents the selected index of an indexed item (a data type of `dtIntegerIndex`), the first item in the list will always be numbered 1. If the data item is a boolean value (a data type of `dtBoolean`), then false is represented by zero, and true by a non-zero value. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The data value is returned via `lpData`, and status via `lpStatus`. |

## Notes
For backwards compatibility reasons the `dtBoolean` data type is only used if the `EnableBooleanDataType` policy has been activated via `C_SetLibraryPolicy`. If this policy is not activated then boolean data is treated as being of `dtString` type with possible values `Yes` and `No`.

The Unicode function name is `C_GetDataIntegerW` and the ANSI function name is `C_GetDataIntegerA`.

## See Also
- [[C_SetDataInteger.md]] -- sets an integer data item
- [[C_GetDataDouble.md]] -- gets a floating point data item
- [[C_GetDataString.md]] -- gets a string data item
- [[C_GetDataType.md]] -- gets the data type of a data item
