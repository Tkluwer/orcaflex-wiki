---
title: "C_GetRangeGraph"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_GetRangeGraph(TOrcFxAPIHandle ObjectHandle, int VarID, const TPeriod *lpPeriod, double *lpXValues, double *lpMinValues, double *lpMaxValues, double *lpMeanValues, double *lpUpperValues, double *lpLowerValues, int *lpStatus)"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_GetRangeGraph.htm"
source_hash: "6ec9fce89a3fb911dafa2a03507b9172966f840b.html"
topics: [c-api, results, range-graph]
related_functions: ["C_GetRangeGraph4.md", "C_GetRangeGraphNumOfPoints3.md"]
---
# C_GetRangeGraph

## Signature
```c
void C_GetRangeGraph(
    TOrcFxAPIHandle ObjectHandle,
    int VarID,
    const TPeriod *lpPeriod,
    double *lpXValues,
    double *lpMinValues,
    double *lpMaxValues,
    double *lpMeanValues,
    double *lpUpperValues,
    double *lpLowerValues,
    int *lpStatus
);
```

## Description
Call `C_GetRangeGraph` to extract range graph results.

**Note:** `C_GetRangeGraph` has been superseded by `C_GetRangeGraph4`. We recommend that any new code you write uses `C_GetRangeGraph4`.

In many circumstances you will not wish to use all the parameters of this procedure. For instance you may be interested only in knowing the maximum value of a variable over the length of a line. In this case you can pass `NULL` for the parameters you wish to ignore.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| ObjectHandle | TOrcFxAPIHandle | IN | See the `ObjectHandle` parameter of `C_GetRangeGraph4`. |
| VarID | int | IN | See the `VarID` parameter of `C_GetRangeGraph4`. |
| lpPeriod | const TPeriod* | IN | See the `lpPeriod` parameter of `C_GetRangeGraph4`. |
| lpXValues | double* | OUT | See the `lpXValues` parameter of `C_GetRangeGraph4`. |
| lpMinValues | double* | OUT | See the `lpMinValues` parameter of `C_GetRangeGraph4`. |
| lpMaxValues | double* | OUT | See the `lpMaxValues` parameter of `C_GetRangeGraph4`. |
| lpMeanValues | double* | OUT | See the `lpMeanValues` parameter of `C_GetRangeGraph4`. |
| lpUpperValues | double* | OUT | See the `lpUpperValues` parameter of `C_GetRangeGraph4`. |
| lpLowerValues | double* | OUT | See the `lpLowerValues` parameter of `C_GetRangeGraph4`. |
| lpStatus | int* | OUT | See the `lpStatus` parameter of `C_GetRangeGraph4`. |

## Returns
| Type | Description |
|------|-------------|
| void | This function has no return value. Results are returned via the output pointer parameters, and status via `lpStatus`. |

## See Also
- [[C_GetRangeGraph4.md]] -- recommended replacement
- [[C_GetRangeGraphNumOfPoints3.md]] -- gets the number of range graph points
