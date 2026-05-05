---
title: "C_SetDataRowCount"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_SetDataRowCount(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int RowCount, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_SetDataRowCount.htm"
source_hash: "8079de70e43ec668bddd0b6f52dc792c156458d8.html"
topics: [set, data, row-count, table, indexed-data]
related_functions: ["C_GetDataRowCount.md", "C_SetDataDouble.md", "C_SetDataInteger.md", "C_SetDataString.md", "C_InsertDataRow.md", "C_DeleteDataRow.md"]
---
# C_SetDataRowCount

## Signature
```c
void C_SetDataRowCount(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int RowCount,
    int *lpStatus
);
```

## Description
Call `C_SetDataRowCount` to set the row count for a column of indexed data.

An example of indexed data is the section data (line type, section length, target segment length etc.) for an OrcaFlex line. Calling `C_SetDataRowCount` for section data names (e.g. `LineType`, `Length`, `TargetSegmentLength`) simply sets the number of sections in the line. In other words this is equivalent to calling `C_SetDataInteger` for the data name `NumberOfSections`.

**Unicode/ANSI**: The Unicode function name is `C_SetDataRowCountW` and the ANSI function name is `C_SetDataRowCountA`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| RowCount | int | IN | The new row count. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | The status is returned via lpStatus. |

## See Also
- [[C_GetDataRowCount.md]] -- get current row count
- [[C_SetDataDouble.md]] -- set a double data value
- [[C_SetDataInteger.md]] -- set an integer data value
- [[C_SetDataString.md]] -- set a string data value
- [[C_DataRequiresIndex.md]] -- check if data item needs an index
- [[C_DeleteDataRow.md]] -- delete a table row
- [[C_InsertDataRow.md]] -- insert a table row
- [[C_GetDataType.md]] -- get data type
