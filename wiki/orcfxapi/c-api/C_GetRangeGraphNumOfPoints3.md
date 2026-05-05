---
title: "C_GetRangeGraphNumOfPoints3"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "int C_GetRangeGraphNumOfPoints3(TOrcFxAPIHandle ObjectHandle, const TPeriod *lpPeriod, const TArclengthRange *lpArclengthRange, int VarID, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraphNumOfPoints3.htm"
source_hash: "bcf47eb05066f1460a924d07db45a18fdc67552f.html"
topics: [c-api, results, range-graph]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraphCurveNames.md"]
---
# C_GetRangeGraphNumOfPoints3

## Signature
```c
int C_GetRangeGraphNumOfPoints3(
    TOrcFxAPIHandle ObjectHandle,
    const TPeriod *lpPeriod,
    const TArclengthRange *lpArclengthRange,
    int VarID,
    int *lpStatus
);
```

## Description
Call `C_GetRangeGraphNumOfPoints3` to find out how many points there are in a range graph. This is needed to allocate memory for the results of calls to [[C_GetRangeGraph4.md]]. This is the recommended version, superseding `C_GetRangeGraphNumOfPoints` and `C_GetRangeGraphNumOfPoints2`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | The handle of the object for which you want range graph results. This must be the handle of a line or turbine. |
| lpPeriod | const TPeriod* | IN | Points to a `TPeriod` variable which specifies the period of the simulation over which results are to be extracted. |
| lpArclengthRange | const TArclengthRange* | IN | Points to a `TArclengthRange` variable which specifies the arclength ranges for which results are to be extracted. If `NULL` is passed then results will be extracted for the entire line or turbine blade. |
| VarID | int | IN | Specifies the OrcaFlex variable for which the range graph results are requested. Call [[C_GetVarID.md]] to obtain a `VarID` from a variable name. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| int | The number of points in the range graph. |

## Notes
The Unicode function name is `C_GetRangeGraphNumOfPoints3W` and the ANSI function name is `C_GetRangeGraphNumOfPoints3A`.

## See Also
- [[C_GetRangeGraph4.md]] -- extracts range graph
- [[C_GetRangeGraphCurveNames.md]] -- gets curve names for range graphs
- [[C_GetRangeGraphNumOfPointsCollated.md]] -- collated variant
