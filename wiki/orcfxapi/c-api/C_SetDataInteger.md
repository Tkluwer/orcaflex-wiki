---
title: "C_SetDataInteger"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetDataInteger(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, int Data, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetDataInteger.htm"
source_hash: "7fff5c6d3421b7af276a69cce43113a784717746.html"
topics: [set, data, integer, model-data, boolean]
related_functions: ["C_GetDataInteger.md", "C_SetDataDouble.md", "C_SetDataString.md", "C_SetDataRowCount.md", "C_GetDataType.md"]
---
# C_SetDataInteger

## Signature
```c
void C_SetDataInteger(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    int Data,
    int *lpStatus
);
```

## Description
Call `C_SetDataInteger` to set the value of an integer data item.

**Unicode/ANSI**: The Unicode function name is `C_SetDataIntegerW` and the ANSI function name is `C_SetDataIntegerA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| Index | int | IN | If the data item is part of a table then this is the row number of the table. The first row in the table is **always** 1. If the data item is not part of a table then this parameter is ignored. You can use `C_DataRequiresIndex` to determine whether or not an index is required. |
| Data | int | IN | The new value of the data item. If the data item itself represents the selected index of an indexed item (a data type of `dtIntegerIndex`), the first item in the list will **always** be numbered 1. If the data item is a boolean value (a data type of `dtBoolean`), then false is represented by zero, and true by a non-zero value. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## Notes
> **Note:** For backwards compatibility reasons the `dtBoolean` data type is only used if the `EnableBooleanDataType` policy has been activated via `C_SetLibraryPolicy`. If this policy is not activated then boolean data is treated as being of `dtString` type with possible values `Yes` and `No`.

## See Also
- [[C_GetDataInteger.md]] -- get an integer data value
- [[C_SetDataDouble.md]] -- set a double data value
- [[C_SetDataString.md]] -- set a string data value
- [[C_SetDataRowCount.md]] -- set table row count
- [[C_DataRequiresIndex.md]] -- check if data item needs an index
- [[C_DeleteDataRow.md]] -- delete a table row
- [[C_GetDataRowCount.md]] -- get table row count
- [[C_InsertDataRow.md]] -- insert a table row
- [[C_GetDataType.md]] -- get data type
- [[C_SetLibraryPolicy.md]] -- enable boolean data type support
