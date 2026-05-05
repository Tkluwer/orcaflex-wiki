---
title: "C_GetDataDouble"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDataDouble(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int Index, double *lpData, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDataDouble.htm"
source_hash: "a991e7f28544bbfaa83eb8417d5382c4f4b846de.html"
topics: [c-api, data-access, double, floating-point]
related_functions: ["C_SetDataDouble.md", "C_GetDataInteger.md", "C_GetDataString.md", "C_GetDataType.md", "C_DataRequiresIndex.md", "C_GetDataRowCount.md", "C_DeleteDataRow.md", "C_InsertDataRow.md", "C_SetDataRowCount.md", "C_SetDataInteger.md", "C_SetDataString.md"]
---
# C_GetDataDouble

## Signature
```c
void C_GetDataDouble(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int Index,
    double *lpData,
    int *lpStatus
);
```

## Description
Call `C_GetDataDouble` to get the value of a floating point data item. The data name is the same name as used in OrcaFlex script files. To find what the name is for a particular data item you should select the data item on the OrcaFlex data form and press F7.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. |
| Index | int | IN | If the data item is part of a table then this is the row number of the table. The first row in the table is always 1. If the data item is not part of a table then this parameter is ignored. You can use `C_DataRequiresIndex` to determine whether or not an index is required. |
| lpData | double* | OUT | Points to a variable which receives the value of the data item. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The data value is returned via `lpData`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetDataDoubleW` and the ANSI function name is `C_GetDataDoubleA`.

## See Also
- [[C_SetDataDouble.md]] -- sets a floating point data item
- [[C_GetDataInteger.md]] -- gets an integer data item
- [[C_GetDataString.md]] -- gets a string data item
- [[C_GetDataType.md]] -- gets data type information
- [[C_DataRequiresIndex.md]] -- determines if a data item requires an index
- [[C_GetDataRowCount.md]] -- gets the number of rows in a data table
