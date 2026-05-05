---
title: "C_GetDataRowCount"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetDataRowCount(TOrcFxAPIHandle ObjectHandle, LPCTSTR lpDataName, int *lpRowCount, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetDataRowCount.htm"
source_hash: "03e606415ccc5acdf419aa7f45ad1406b9cf7cac.html"
topics: [c-api, data-access, row-count, table]
related_functions: ["C_SetDataRowCount.md", "C_GetDataDouble.md", "C_GetDataInteger.md", "C_GetDataString.md", "C_DataRequiresIndex.md"]
---
# C_GetDataRowCount

## Signature
```c
void C_GetDataRowCount(
    TOrcFxAPIHandle ObjectHandle,
    LPCTSTR lpDataName,
    int *lpRowCount,
    int *lpStatus
);
```

## Description
Call `C_GetDataRowCount` to find the row count for a column of indexed data, and therefore determine the range of valid indices.

An example of indexed data is the section data (line type, section length, target segment length etc.) for an OrcaFlex line. Calling `C_GetDataRowCount` for section data names (e.g. `LineType`, `Length`, `TargetSegmentLength`) simply returns the number of sections in the line. In other words this is equivalent to calling `C_GetDataInteger` for the data name `NumberOfSections`.

A value of -1 is returned for data which is not indexed (e.g. object name, line contents density).

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpDataName | LPCTSTR | IN | Points to a null-terminated string containing the name of the data item. This is the same name as used in OrcaFlex script files. |
| lpRowCount | int* | OUT | Points to a variable which receives the row count. A value of -1 is returned for data which is not indexed. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. The row count is returned via `lpRowCount`, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetDataRowCountW` and the ANSI function name is `C_GetDataRowCountA`.

## See Also
- [[C_SetDataRowCount.md]] -- sets the number of rows in a data table
- [[C_DataRequiresIndex.md]] -- determines if a data item requires an index
- [[C_GetDataDouble.md]] -- gets a floating point data item
- [[C_GetDataInteger.md]] -- gets an integer data item
