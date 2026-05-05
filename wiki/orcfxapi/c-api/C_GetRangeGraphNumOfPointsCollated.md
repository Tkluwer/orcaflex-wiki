---
title: "C_GetRangeGraphNumOfPointsCollated"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetRangeGraphNumOfPointsCollated(TOrcFxAPIHandle CollatedResultsHandle, TOrcFxAPIHandle ObjectHandle, const TArclengthRange *lpArclengthRange, int VarID, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraphNumOfPointsCollated.htm"
source_hash: "a1a02d996e30f41e0affc5eb1e26ced68359a905.html"
topics: [c-api, results, range-graph, collated]
related_functions: ["C_GetRangeGraphCollated.md", "C_GetRangeGraphCurveNamesCollated.md"]
---
# C_GetRangeGraphNumOfPointsCollated

## Signature
```c
int C_GetRangeGraphNumOfPointsCollated(
    TOrcFxAPIHandle CollatedResultsHandle,
    TOrcFxAPIHandle ObjectHandle,
    const TArclengthRange *lpArclengthRange,
    int VarID,
    int *lpStatus
);
```

## Description
Call `C_GetRangeGraphNumOfPointsCollated` to find out how many points there are in a collated range graph. This is needed to allocate memory for the results of calls to [[C_GetRangeGraphCollated.md]].

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CollatedResultsHandle | TOrcFxAPIHandle | IN | The collated results handle obtained by calling [[C_CreateCollatedResultsAdmin.md]]. |
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want range graph results. This must be the handle of a line or turbine. |
| lpArclengthRange | const TArclengthRange* | IN | Points to a `TArclengthRange` variable which specifies the arclength ranges for which results are to be extracted. If `NULL` is passed then results will be extracted for the entire line or turbine blade. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the range graph results are requested. Call [[C_GetVarID.md]] to obtain a `VarID` from a variable name. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of points in the range graph. |

## Notes
The Unicode function name is `C_GetRangeGraphNumOfPointsCollatedW` and the ANSI function name is `C_GetRangeGraphNumOfPointsCollatedA`.

## See Also
- [[C_GetRangeGraphCollated.md]] -- extracts collated range graph
- [[C_GetRangeGraphCurveNamesCollated.md]] -- gets curve names for collated range graphs
