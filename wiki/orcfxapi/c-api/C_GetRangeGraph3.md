---
title: "C_GetRangeGraph3"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRangeGraph3(TOrcFxAPIHandle ObjectHandle, const TObjectExtra *lpObjectExtra, const TPeriod *lpPeriod, TArclengthRange *lpArclengthRange, int VarID, TGraphCurve *lpExtremeGraph, TGraphCurve *lpMeanGraph, TGraphCurve *lpFGraph, TGraphCurve *lpStdDevGraph, TGraphCurve *lpTeGraph, TGraphCurve *lpTzGraph, TGraphCurve *lpValueGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraph3.htm"
source_hash: "2eaeaa24bc3fe9f03ccc9c9089ec8b6dbdb288c2.html"
topics: [c-api, results, range-graph]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraph2.md"]
---
# C_GetRangeGraph3

## Signature
```c
void C_GetRangeGraph3(
    TOrcFxAPIHandle ObjectHandle,
    const TObjectExtra *lpObjectExtra,
    const TPeriod *lpPeriod,
    TArclengthRange *lpArclengthRange,
    int VarID,
    TGraphCurve *lpExtremeGraph,
    TGraphCurve *lpMeanGraph,
    TGraphCurve *lpFGraph,
    TGraphCurve *lpStdDevGraph,
    TGraphCurve *lpTeGraph,
    TGraphCurve *lpTzGraph,
    TGraphCurve *lpValueGraph,
    int *lpStatus
);
```

## Description
`C_GetRangeGraph3` extracts range graph results. This function is superseded by [[C_GetRangeGraph4.md]]. It adds the `lpObjectExtra` parameter compared to `C_GetRangeGraph2`, allowing specification of an object extra value.

For full parameter descriptions, see [[C_GetRangeGraph4.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object (e.g. a line or a turbine). |
| lpObjectExtra | const TObjectExtra* | IN | Points to a `TObjectExtra` variable which specifies an extra value for the range graph. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. |
| lpArclengthRange | TArclengthRange* | IN | Points to a `TArclengthRange` variable which specifies the range of arc lengths over which the range graph is to be calculated. |
| VarID | int | IN | Specifies the variable (result) which is to be output as the range graph. |
| lpExtremeGraph | TGraphCurve* | OUT | Extreme value graph. |
| lpMeanGraph | TGraphCurve* | OUT | Mean value graph. |
| lpFGraph | TGraphCurve* | OUT | F graph. |
| lpStdDevGraph | TGraphCurve* | OUT | Standard deviation graph. |
| lpTeGraph | TGraphCurve* | OUT | Energy period graph. |
| lpTzGraph | TGraphCurve* | OUT | Zero crossing period graph. |
| lpValueGraph | TGraphCurve* | OUT | Value graph. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Range graph curves are returned via the output parameters, and status via `lpStatus`. |

## Notes
The Unicode function name is `C_GetRangeGraph3W` and the ANSI function name is `C_GetRangeGraph3A`.

This function is superseded by [[C_GetRangeGraph4.md]].

## See Also
- [[C_GetRangeGraph4.md]] -- the recommended function for extracting range graphs
- [[C_GetRangeGraph2.md]] -- the previous version
- [[C_GetRangeGraphNumOfPoints2.md]] -- gets the number of points in a range graph
