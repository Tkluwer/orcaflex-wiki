---
title: "C_GetRangeGraphCollated"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRangeGraphCollated(TOrcFxAPIHandle ObjectHandle, const TObjectExtra *lpObjectExtra, const TPeriod *lpPeriod, TArclengthRange *lpArclengthRange, int VarID, TGraphCurve *lpExtremeGraph, TGraphCurve *lpMeanGraph, TGraphCurve *lpFGraph, TGraphCurve *lpStdDevGraph, TGraphCurve *lpTeGraph, TGraphCurve *lpTzGraph, TGraphCurve *lpValueGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraphCollated.htm"
source_hash: "0f1af327574cc117cc99b09448c8a6b7fd41e317.html"
topics: [c-api, results, range-graph, collated]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraphCurveNamesCollated.md", "C_GetRangeGraphNumOfPointsCollated.md"]
---
# C_GetRangeGraphCollated

## Signature
```c
void C_GetRangeGraphCollated(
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
`C_GetRangeGraphCollated` is the collated variant of [[C_GetRangeGraph4.md]]. It extracts range graph results with collated samples, meaning the output arrays are organized with time as the outer dimension rather than arc length. This function is typically used when you need the time-varying behavior at each arc length, rather than just the statistical summaries.

For parameter descriptions, see [[C_GetRangeGraph4.md]]. The parameters are identical.

Before calling this function, use [[C_GetRangeGraphNumOfPointsCollated.md]] to determine the number of points for array allocation.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpObjectExtra | const TObjectExtra* | IN | Points to a `TObjectExtra` variable specifying an object extra. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable specifying the period. |
| lpArclengthRange | TArclengthRange* | IN | Points to a `TArclengthRange` variable specifying the arc length range. |
| VarID | int | IN | The variable ID. |
| lpExtremeGraph | TGraphCurve* | OUT | Extreme value graph (collated). |
| lpMeanGraph | TGraphCurve* | OUT | Mean value graph (collated). |
| lpFGraph | TGraphCurve* | OUT | F graph (collated). |
| lpStdDevGraph | TGraphCurve* | OUT | Standard deviation graph (collated). |
| lpTeGraph | TGraphCurve* | OUT | Energy period graph (collated). |
| lpTzGraph | TGraphCurve* | OUT | Zero crossing period graph (collated). |
| lpValueGraph | TGraphCurve* | OUT | Value graph (collated). |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Range graph curves are returned via the output parameters, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetRangeGraphCollatedW` and the ANSI function name is `C_GetRangeGraphCollatedA`.
- In the collated variant, the output arrays are populated with arc length as the outer dimension and time as the inner dimension. In other words, all time samples for each arc length are stored contiguously.
- Call [[C_GetRangeGraphNumOfPointsCollated.md]] first to determine array sizes.

## See Also
- [[C_GetRangeGraph4.md]] -- the standard (non-collated) range graph function
- [[C_GetRangeGraphCurveNamesCollated.md]] -- gets collated curve names
- [[C_GetRangeGraphNumOfPointsCollated.md]] -- gets number of points for collated range graph
