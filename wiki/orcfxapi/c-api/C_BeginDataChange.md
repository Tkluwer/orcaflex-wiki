---
title: "C_BeginDataChange"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_BeginDataChange(TOrcFxAPIHandle ObjectHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_BeginDataChange.htm"
source_hash: "8e1be1c60bed86c222943b054457c295f85b74aa.html"
topics: ["data", "performance", "batch"]
related_functions: ["C_EndDataChange.md", "C_SetDataRowCount.md", "C_SetDataDouble.md", "C_SetDataInteger.md", "C_SetDataString.md"]
---
# C_BeginDataChange

## Signature
```c
void C_BeginDataChange(
    TOrcFxAPIHandle ObjectHandle,
    int *lpStatus
);
```

## Description
`C_BeginDataChange` and `C_EndDataChange` are used to optimise performance when setting large amounts of data. Setting a data item results in the model being reset and internal derived data being re-calculated. This re-calculation can be expensive and can become a performance problem if you are setting a large number of data items. This performance problem can be alleviated by postponing the re-calculation of derived data until all data has been set, by calling `C_BeginDataChange` and `C_EndDataChange`.

The sequence of calls is as follows:

1. Call `C_BeginDataChange`.
2. Make repeated calls to set data using, for example, `C_SetDataRowCount`, `C_SetDataDouble` etc. Derived data will not be re-calculated.
3. Call `C_EndDataChange`. The postponed re-calculation of internal derived data will now be performed.

In between a pair of calls to `C_BeginDataChange` and `C_EndDataChange`, you may only call functions that set data.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object which owns the data. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
It is essential that each call to `C_BeginDataChange` is paired with a subsequent call to `C_EndDataChange`. If you are programming in a language that uses exceptions then you must ensure that `C_EndDataChange` is called, even if an exception is raised after having called `C_BeginDataChange`.

## See Also
- [[C_EndDataChange.md]] -- completes the batched data change and recalculates derived data
- [[C_SetDataRowCount.md]] -- sets the row count for a data item
- [[C_SetDataDouble.md]] -- sets a double data value
- [[C_SetDataInteger.md]] -- sets an integer data value
- [[C_SetDataString.md]] -- sets a string data value
