---
title: "C_LocalExtremaAddSamples"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LocalExtremaAddSamples(TOrcFxAPIHandle LocalExtremaHandle, const double *lpValues, int Count, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LocalExtremaAddSamples.htm"
source_hash: "41b3cb05bb5d4e6ec12f1c1b339cd19b133bd50b.html"
topics: [local-extrema, time-series, results]
related_functions: ["C_CreateLocalExtrema.md", "C_DestroyLocalExtrema.md", "C_LocalExtremaGet.md"]
---
# C_LocalExtremaAddSamples

## Signature
```c
void C_LocalExtremaAddSamples(
    TOrcFxAPIHandle LocalExtremaHandle,
    const double *lpValues,
    int Count,
    int *lpStatus
);
```

## Description
Call `C_LocalExtremaAddSamples` to add time series samples. The function can be called multiple times, and each new set of values extends the time series defined by previous calls.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| LocalExtremaHandle | TOrcFxAPIHandle | IN | The local extrema handle obtained by calling `C_CreateLocalExtrema`. |
| lpValues | const double* | IN | Points to an array of time series values of length `Count`. |
| Count | int | IN | The number of time series values to be added. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## See Also
- [[C_CreateLocalExtrema.md]] — create a local extrema object
- [[C_DestroyLocalExtrema.md]] — destroy a local extrema object
- [[C_LocalExtremaGet.md]] — retrieve indices of local extrema
