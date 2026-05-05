---
title: "C_InsertDataRow"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_InsertDataRow(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_InsertDataRow.htm"
source_hash: "eb8dd806852a1bf1b23acdd86d068c2f421712eb.html"
topics: [data, indexed-data, table, row]
related_functions: ["C_DataRequiresIndex.md", "C_DeleteDataRow.md", "C_GetDataRowCount.md", "C_GetDataDouble.md", "C_GetDataInteger.md", "C_GetDataString.md", "C_GetDataType.md", "C_SetDataDouble.md", "C_SetDataInteger.md", "C_SetDataString.md"]
---
# C_InsertDataRow

## Signature
```c
void C_InsertDataRow(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    int *lpStatus
);
```

## Description
Call `C_InsertDataRow` to insert a new row in a table of indexed data.

An example of indexed data is the section data (line type, section length, target segment length etc.) for an OrcaFlex line. Calling `C_InsertDataRow` for section data names (e.g. `LineType`, `Length`, `TargetSegmentLength`) results in the creation of a new section. The row can be inserted at any point within the table.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| Index | int | IN | The new row will be inserted immediately before this row. If `Index` is equal to $N + 1$, where $N$ is the row count, then the row will be added after the last row in the table. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
- **Unicode**: The Unicode function name is `C_InsertDataRowW` and the ANSI function name is `C_InsertDataRowA`.

## See Also
- [[C_DataRequiresIndex.md]] — check whether an index is required for a data name
- [[C_DeleteDataRow.md]] — delete a row from indexed data
- [[C_GetDataRowCount.md]] — get the number of rows in indexed data
- [[C_GetDataDouble.md]] — get a double data value
- [[C_GetDataInteger.md]] — get an integer data value
- [[C_GetDataString.md]] — get a string data value
- [[C_GetDataType.md]] — get the data type of a data item
- [[C_SetDataDouble.md]] — set a double data value
- [[C_SetDataInteger.md]] — set an integer data value
- [[C_SetDataString.md]] — set a string data value
