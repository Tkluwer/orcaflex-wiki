---
title: "C_GetRangeGraphNumOfPoints"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetRangeGraphNumOfPoints(TOrcFxAPIHandle ObjectHandle, const TPeriod *lpPeriod, int VarID, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraphNumOfPoints.htm"
source_hash: "49b6ce394db7c4c52d79ed1bb8404671eb1c043c.html"
topics: [c-api, results, range-graph]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraphNumOfPoints3.md"]
---
# C_GetRangeGraphNumOfPoints

## Signature
```c
int C_GetRangeGraphNumOfPoints(
    TOrcFxAPIHandle ObjectHandle,
    const TPeriod *lpPeriod,
    int VarID,
    int *lpStatus
);
```

## Description
`C_GetRangeGraphNumOfPoints` returns the number of data points in each curve of a range graph. This function is superseded by [[C_GetRangeGraphNumOfPoints3.md]], which adds the `lpArclengthRange` and `lpObjectExtra` parameters.

The returned value should be used to allocate appropriately sized arrays for the `TGraphCurve` structures passed to the range graph functions.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable specifying the period. |
| VarID | int | IN | The variable ID. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of data points in each range graph curve. |

## Notes
- The Unicode function name is `C_GetRangeGraphNumOfPointsW` and the ANSI function name is `C_GetRangeGraphNumOfPointsA`.
- This function is superseded. Use [[C_GetRangeGraphNumOfPoints3.md]] instead.

## See Also
- [[C_GetRangeGraphNumOfPoints3.md]] -- recommended function for getting number of range graph points
- [[C_GetRangeGraph4.md]] -- extracts range graph
- [[C_GetRangeGraph.md]] -- original range graph function (superseded)
