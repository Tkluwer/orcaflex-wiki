---
title: "C_DataRequiresIndex"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DataRequiresIndex(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, BOOL *lpDataRequiresIndex, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DataRequiresIndex.htm"
source_hash: "431ff022899ba26555ad2ba866423cb5c149b1cc.html"
topics: ["data", "index", "query"]
related_functions: ["C_DeleteDataRow.md", "C_GetDataRowCount.md", "C_GetDataDouble.md", "C_GetDataInteger.md", "C_GetDataString.md", "C_GetDataType.md", "C_InsertDataRow.md", "C_SetDataRowCount.md", "C_SetDataDouble.md", "C_SetDataInteger.md", "C_SetDataString.md"]
---
# C_DataRequiresIndex

## Signature
```c
void C_DataRequiresIndex(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    BOOL *lpDataRequiresIndex,
    int *lpStatus
);
```

## Description
Call `C_DataRequiresIndex` to determine whether or not a call to get or set a data item (e.g. `C_GetDataDouble`, `C_SetDataDouble` etc.) requires the `Index` parameter to be specified.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7. |
| lpDataRequiresIndex | BOOL* | OUT | Points to a variable which receives a boolean indicating whether or not the specified data requires an index. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_DataRequiresIndexW` and the ANSI function name is `C_DataRequiresIndexA`.

## See Also
- [[C_DeleteDataRow.md]] -- deletes a row from indexed data
- [[C_GetDataRowCount.md]] -- gets the row count for a data table
- [[C_GetDataDouble.md]] -- gets a double data value
- [[C_GetDataInteger.md]] -- gets an integer data value
- [[C_GetDataString.md]] -- gets a string data value
- [[C_GetDataType.md]] -- gets the data type of a data item
- [[C_InsertDataRow.md]] -- inserts a row into indexed data
- [[C_SetDataRowCount.md]] -- sets the row count for a data table
- [[C_SetDataDouble.md]] -- sets a double data value
- [[C_SetDataInteger.md]] -- sets an integer data value
- [[C_SetDataString.md]] -- sets a string data value
