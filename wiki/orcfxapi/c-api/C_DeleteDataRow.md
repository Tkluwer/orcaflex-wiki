---
title: "C_DeleteDataRow"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DeleteDataRow(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DeleteDataRow.htm"
source_hash: "e16de200087bd4476cb08d94b1d00f94b3c91a18.html"
topics: ["data", "delete", "indexed"]
related_functions: ["C_GetDataRowCount.md", "C_GetDataDouble.md", "C_GetDataInteger.md", "C_GetDataString.md", "C_GetDataType.md", "C_InsertDataRow.md", "C_SetDataDouble.md", "C_SetDataInteger.md", "C_SetDataString.md"]
---
# C_DeleteDataRow

## Signature
```c
void C_DeleteDataRow(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    int *lpStatus
);
```

## Description
Call `C_DeleteDataRow` to delete a row from a table of indexed data.

An example of indexed data is the section data (line type, section length, target segment length etc.) for an OrcaFlex line. Calling `C_DeleteDataRow` for section data names (e.g. `LineType`, `Length`, `TargetSegmentLength`) results in the deletion of a section.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| Index | int | IN | The index of the row to be deleted. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_DeleteDataRowW` and the ANSI function name is `C_DeleteDataRowA`.

## See Also
- [[C_GetDataRowCount.md]] -- gets the row count
- [[C_GetDataDouble.md]] -- gets a double data value
- [[C_GetDataInteger.md]] -- gets an integer data value
- [[C_GetDataString.md]] -- gets a string data value
- [[C_GetDataType.md]] -- gets the data type
- [[C_InsertDataRow.md]] -- inserts a new data row
- [[C_SetDataDouble.md]] -- sets a double data value
- [[C_SetDataInteger.md]] -- sets an integer data value
- [[C_SetDataString.md]] -- sets a string data value
