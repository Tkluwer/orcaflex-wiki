---
title: "C_GetRangeGraphCurveNamesCollated"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRangeGraphCurveNamesCollated(TOrcFxAPIHandle ObjectHandle, TRangeGraphCurveNames *lpNames, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraphCurveNamesCollated.htm"
source_hash: "30ae44dbced13c26f728c411cc3df6e69da9a10f.html"
topics: [c-api, results, range-graph, curve-names, collated]
related_functions: ["C_GetRangeGraphCollated.md", "C_GetRangeGraphCurveNames.md"]
---
# C_GetRangeGraphCurveNamesCollated

## Signature
```c
void C_GetRangeGraphCurveNamesCollated(
    TOrcFxAPIHandle ObjectHandle,
    TRangeGraphCurveNames *lpNames,
    int *lpStatus
);
```

## Description
`C_GetRangeGraphCurveNamesCollated` returns the names of the seven curves produced by the collated range graph function. This is the collated counterpart to [[C_GetRangeGraphCurveNames.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object. |
| lpNames | TRangeGraphCurveNames* | OUT | Points to a `TRangeGraphCurveNames` structure which the function will populate with the names of the collated range graph curves. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Curve names are returned via `lpNames`, and status via `lpStatus`. |

## Notes
- The Unicode function name is `C_GetRangeGraphCurveNamesCollatedW` and the ANSI function name is `C_GetRangeGraphCurveNamesCollatedA`.
- The `TRangeGraphCurveNames` structure should be initialized with `sizeof(TRangeGraphCurveNames)`.

## See Also
- [[C_GetRangeGraphCollated.md]] -- extracts collated range graph
- [[C_GetRangeGraphCurveNames.md]] -- gets curve names for standard range graphs
