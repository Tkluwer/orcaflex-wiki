---
title: "C_CalculateRratio"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CalculateRratio(int CycleCount, const double *lpRange, const double *lpAssociatedMean, double *lpRratio, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CalculateRratio.htm"
source_hash: "7e1feae83f744644401958b1bf2837375933fea2.html"
topics: ["results", "fatigue", "rainflow", "r-ratio"]
related_functions: ["C_CreateTimeHistorySummary2.md"]
---
# C_CalculateRratio

## Signature
```c
void C_CalculateRratio(
    int CycleCount,
    const double *lpRange,
    const double *lpAssociatedMean,
    double *lpRratio,
    int *lpStatus
);
```

## Description
`C_CalculateRratio` calculates R ratio values from cycle range and associated mean.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| CycleCount | int | IN | The number of cycle ranges. |
| lpRange | const double* | IN | Points to an array of cycle range values of length `CycleCount`. |
| lpAssociatedMean | const double* | IN | Points to an array of corresponding mean values of length `CycleCount`. Typically the cycle ranges and associated means would be obtained by calling `C_CreateTimeHistorySummary2` passing `thstRainflowAssociatedMean`. |
| lpRratio | double* | OUT | Points to an array of length `CycleCount` in which the R ratio values are returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateTimeHistorySummary2.md]] -- creates a time history summary with rainflow cycle data
