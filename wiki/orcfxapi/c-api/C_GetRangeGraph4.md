---
title: "C_GetRangeGraph4"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRangeGraph4(TOrcFxAPIHandle ObjectHandle, const TObjectExtra *lpObjectExtra, const TPeriod *lpPeriod, TArclengthRange *lpArclengthRange, int VarID, TGraphCurve *lpExtremeGraph, TGraphCurve *lpMeanGraph, TGraphCurve *lpFGraph, TGraphCurve *lpStdDevGraph, TGraphCurve *lpTeGraph, TGraphCurve *lpTzGraph, TGraphCurve *lpValueGraph, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraph4.htm"
source_hash: "aeca1db661553d9d4f6b71db44362a439bb8ad62.html"
topics: [c-api, results, range-graph]
related_functions: ["C_GetRangeGraphCollated.md", "C_GetRangeGraphCurveNames.md", "C_GetRangeGraphNumOfPoints3.md"]
---
# C_GetRangeGraph4

## Signature
```c
void C_GetRangeGraph4(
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
`C_GetRangeGraph4` extracts range graph results. This is the recommended version for extracting range graphs, replacing `C_GetRangeGraph`, `C_GetRangeGraph2`, and `C_GetRangeGraph3`.

A range graph is a graph of a result variable against arc length, showing statistical properties of the variable over a specified period of a simulation. The graph includes seven curves: extreme, mean, F value, standard deviation, energy period (Te), zero crossing period (Tz), and the raw value curve.

Before calling this function, call [[C_GetRangeGraphNumOfPoints3.md]] to determine the number of points in each curve, so you can allocate appropriately sized arrays for the `TGraphCurve` structures.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. For lines it specifies the line; for turbines it specifies the turbine. |
| lpObjectExtra | const TObjectExtra* | IN | Points to a `TObjectExtra` variable which can be used to specify an object extra for range graphs. The `TObjectExtra` structure allows specifying an `Extra` (object extra type) and an `ObjectHandle` (the handle associated with the extra). |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. The period may be `SpecifiedPeriod(0.0, 0.0)` to indicate the whole simulation, or a specific time range. |
| lpArclengthRange | TArclengthRange* | IN | Points to a `TArclengthRange` variable which specifies the range of arc lengths over which the range graph is to be calculated. The arc length range is specified by minimum and maximum values. For lines, arc length is measured from end A; for turbines, it varies by turbine type. |
| VarID | int | IN | Specifies the variable (result) which is to be output as the range graph. For example, `vtEffectiveTension` for effective tension. |
| lpExtremeGraph | TGraphCurve* | OUT | Points to a `TGraphCurve` structure whose `lpX` and `lpY` arrays the function will populate with the extreme value curve. The extreme value is typically the maximum absolute value observed at each arc length over the specified period. |
| lpMeanGraph | TGraphCurve* | OUT | Points to a `TGraphCurve` structure whose `lpX` and `lpY` arrays the function will populate with the mean value curve. The mean is the arithmetic mean over the specified period. |
| lpFGraph | TGraphCurve* | OUT | Points to a `TGraphCurve` structure whose `lpX` and `lpY` arrays the function will populate with the F value curve. F is the ratio of extreme to standard deviation, representing the number of standard deviations from the mean that the extreme value represents. |
| lpStdDevGraph | TGraphCurve* | OUT | Points to a `TGraphCurve` structure whose `lpX` and `lpY` arrays the function will populate with the standard deviation curve. |
| lpTeGraph | TGraphCurve* | OUT | Points to a `TGraphCurve` structure whose `lpX` and `lpY` arrays the function will populate with the energy period (Te) curve. |
| lpTzGraph | TGraphCurve* | OUT | Points to a `TGraphCurve` structure whose `lpX` and `lpY` arrays the function will populate with the zero crossing period (Tz) curve. |
| lpValueGraph | TGraphCurve* | OUT | Points to a `TGraphCurve` structure whose `lpX` and `lpY` arrays the function will populate with the instantaneous value curve at the last sample time of the specified period. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Range graph curves are returned via the `TGraphCurve` output parameters, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetRangeGraph4W` and the ANSI function name is `C_GetRangeGraph4A`.
- Each `TGraphCurve` structure contains `NumOfPoints` (the number of data points), `lpX` (array of arc length values), and `lpY` (array of result values). The caller must pre-allocate these arrays.
- Call [[C_GetRangeGraphNumOfPoints3.md]] first to determine `NumOfPoints`.
- For the collated variant (results at all time steps), use [[C_GetRangeGraphCollated.md]].
- Curve names can be obtained with [[C_GetRangeGraphCurveNames.md]].

## See Also
- [[C_GetRangeGraphCollated.md]] -- collated version of range graph
- [[C_GetRangeGraphCurveNames.md]] -- gets names for the range graph curves
- [[C_GetRangeGraphNumOfPoints3.md]] -- gets the number of points in a range graph
- [[C_GetRangeGraph.md]] -- original (superseded) range graph function
- [[C_GetRangeGraph2.md]] -- adds StdDev curve (superseded)
- [[C_GetRangeGraph3.md]] -- adds lpObjectExtra (superseded)
