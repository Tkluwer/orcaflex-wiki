---
title: "C_GetRangeGraphNumOfPoints2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetRangeGraphNumOfPoints2(TOrcFxAPIHandle ObjectHandle, const TPeriod *lpPeriod, TArclengthRange *lpArclengthRange, int VarID, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraphNumOfPoints2.htm"
source_hash: "16c6b616252395025862d3c953a9dd143a69f30c.html"
topics: [c-api, results, range-graph]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraphNumOfPoints3.md"]
---
# C_GetRangeGraphNumOfPoints2

## Signature
```c
int C_GetRangeGraphNumOfPoints2(
    TOrcFxAPIHandle ObjectHandle,
    const TPeriod *lpPeriod,
    TArclengthRange *lpArclengthRange,
    int VarID,
    int *lpStatus
);
```

## Description
`C_GetRangeGraphNumOfPoints2` returns the number of data points in each curve of a range graph. This function is superseded by [[C_GetRangeGraphNumOfPoints3.md]], which adds the `lpObjectExtra` parameter. It adds the `lpArclengthRange` parameter compared to the original `C_GetRangeGraphNumOfPoints`, allowing specification of the arc length range for which points are to be counted.

For full parameter descriptions, see [[C_GetRangeGraphNumOfPoints3.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable specifying the period. |
| lpArclengthRange | TArclengthRange* | IN | Points to a `TArclengthRange` variable specifying the arc length range. |
| VarID | int | IN | The variable ID. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of data points in each range graph curve. |

## Notes
- The Unicode function name is `C_GetRangeGraphNumOfPoints2W` and the ANSI function name is `C_GetRangeGraphNumOfPoints2A`.
- This function is superseded. Use [[C_GetRangeGraphNumOfPoints3.md]] instead.

## See Also
- [[C_GetRangeGraphNumOfPoints3.md]] -- the recommended function for getting number of range graph points
- [[C_GetRangeGraph4.md]] -- extracts range graph
- [[C_GetRangeGraph2.md]] -- range graph function with StdDev curve (superseded)
