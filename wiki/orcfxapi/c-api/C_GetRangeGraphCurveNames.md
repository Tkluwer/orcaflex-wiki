---
title: "C_GetRangeGraphCurveNames"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRangeGraphCurveNames(TOrcFxAPIHandle ObjectHandle, TRangeGraphCurveNames *lpNames, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraphCurveNames.htm"
source_hash: "baf410b2a982b31188ee0195a7619c0adfa88ba6.html"
topics: [c-api, results, range-graph, curve-names]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraphCurveNamesCollated.md"]
---
# C_GetRangeGraphCurveNames

## Signature
```c
void C_GetRangeGraphCurveNames(
    TOrcFxAPIHandle ObjectHandle,
    TRangeGraphCurveNames *lpNames,
    int *lpStatus
);
```

## Description
`C_GetRangeGraphCurveNames` returns the names of the seven curves produced by range graph functions. These names are useful for labeling graph axes and legends in user interfaces.

The `TRangeGraphCurveNames` structure contains seven string fields, one for each curve. Before calling this function, allocate a `TRangeGraphCurveNames` structure and pass its address. The size of the structure should be set using `sizeof(TRangeGraphCurveNames)`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpNames | TRangeGraphCurveNames* | OUT | Points to a `TRangeGraphCurveNames` structure which the function will populate with the names of the range graph curves. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Curve names are returned via `lpNames`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetRangeGraphCurveNamesW` and the ANSI function name is `C_GetRangeGraphCurveNamesA`.
- The `TRangeGraphCurveNames` structure should be initialized with its size set correctly, typically using `lpNames->SizeOfStructure = sizeof(TRangeGraphCurveNames)`.
- The seven curves correspond to: Extreme, Mean, F, Standard Deviation, Energy Period (Te), Zero Crossing Period (Tz), and Value.

## See Also
- [[C_GetRangeGraph4.md]] -- extracts range graph with all seven curves
- [[C_GetRangeGraphCurveNamesCollated.md]] -- gets curve names for collated range graphs
