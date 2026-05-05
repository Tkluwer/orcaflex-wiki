---
title: "C_DestroyCycleHistogramBins"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyCycleHistogramBins(TCycleBin *lpBins, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyCycleHistogramBins.htm"
source_hash: "d33cbfdfd481552409d3e7f3a03e4e0f9d88cf11.html"
topics: ["results", "histogram", "cycles", "destroy"]
related_functions: ["C_CreateCycleHistogramBins.md"]
---
# C_DestroyCycleHistogramBins

## Signature
```c
void C_DestroyCycleHistogramBins(
    TCycleBin *lpBins,
    int *lpStatus
);
```

## Description
Call `C_DestroyCycleHistogramBins` to free memory allocated by `C_CreateCycleHistogramBins`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpBins | TCycleBin* | IN | Points to an array of bins allocated by a successful call to `C_CreateCycleHistogramBins`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[../structs/TCycleBin.md]] -- structure for a histogram bin
- [[C_CreateCycleHistogramBins.md]] -- creates the histogram bins
