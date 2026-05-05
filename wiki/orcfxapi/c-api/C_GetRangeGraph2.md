---
title: "C_GetRangeGraph2"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRangeGraph2(TOrcFxAPIHandle ObjectHandle, const TPeriod *lpPeriod, TArclengthRange *lpArclengthRange, int VarID, TGraphCurve *lpExtremeGraph, TGraphCurve *lpMeanGraph, TGraphCurve *lpFGraph, TGraphCurve *lpStdDevGraph, TGraphCurve *lpTeGraph, TGraphCurve *lpTzGraph, TGraphCurve *lpValueGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraph2.htm"
source_hash: "4c9a8bb3aca03c1ca4d872af8ca57698ba7b2709.html"
topics: [c-api, results, range-graph]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraph.md"]
---
# C_GetRangeGraph2

## Signature
```c
void C_GetRangeGraph2(
    TOrcFxAPIHandle ObjectHandle,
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
`C_GetRangeGraph2` extracts range graph results. This function is superseded by [[C_GetRangeGraph4.md]]. It adds the `lpStdDevGraph` curve compared to the original `C_GetRangeGraph`.

For full parameter descriptions, see [[C_GetRangeGraph4.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object (e.g. a line or a turbine). |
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
The Unicode function name is `C_GetRangeGraph2W` and the ANSI function name is `C_GetRangeGraph2A`.

This function is superseded by [[C_GetRangeGraph4.md]].

## See Also
- [[C_GetRangeGraph4.md]] -- the recommended function for extracting range graphs
- [[C_GetRangeGraph.md]] -- the original range graph function
- [[C_GetRangeGraphNumOfPoints.md]] -- gets the number of points in a range graph
