---
title: "C_SetDataDouble"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetDataDouble(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, double Data, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetDataDouble.htm"
source_hash: "b77f515148893aca15d0e41b3b1383220183b121.html"
topics: [set, data, double, model-data]
related_functions: ["C_GetDataDouble.md", "C_SetDataInteger.md", "C_SetDataString.md", "C_SetDataRowCount.md", "C_DataRequiresIndex.md"]
---
# C_SetDataDouble

## Signature
```c
void C_SetDataDouble(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    double Data,
    int *lpStatus
);
```

## Description
Call `C_SetDataDouble` to set the value of a floating point data item.

**Unicode/ANSI**: The Unicode function name is `C_SetDataDoubleW` and the ANSI function name is `C_SetDataDoubleA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| Index | int | IN | If the data item is part of a table then this is the row number of the table. The first row in the table is **always** 1. If the data item is not part of a table then this parameter is ignored. You can use `C_DataRequiresIndex` to determine whether or not an index is required. |
| Data | double | IN | The new value of the data item. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetDataDouble.md]] -- get a double data value
- [[C_SetDataInteger.md]] -- set an integer data value
- [[C_SetDataString.md]] -- set a string data value
- [[C_SetDataRowCount.md]] -- set table row count
- [[C_DataRequiresIndex.md]] -- check if data item needs an index
- [[C_DeleteDataRow.md]] -- delete a table row
- [[C_GetDataRowCount.md]] -- get table row count
- [[C_InsertDataRow.md]] -- insert a table row
- [[C_GetDataType.md]] -- get data type
