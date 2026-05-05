---
title: "C_CreateLocalExtrema"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_CreateLocalExtrema(TOrcFxAPIHandle *lpLocalExtremaHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_CreateLocalExtrema.htm"
source_hash: "5cb25475f7c657ed9edf78e7ae14fb0c9591981b.html"
topics: ["results", "local-extrema", "time-series"]
related_functions: ["C_DestroyLocalExtrema.md", "C_LocalExtremaAddSamples.md", "C_LocalExtremaGet.md"]
---
# C_CreateLocalExtrema

## Signature
```c
void C_CreateLocalExtrema(
    TOrcFxAPIHandle *lpLocalExtremaHandle,
    int *lpStatus
);
```

## Description
`C_CreateLocalExtrema` is used to find local extrema within a time series.

In order to find local extrema, you must make a sequence of function calls, always starting with a call to `C_CreateLocalExtrema`:

1. `C_CreateLocalExtrema`.
2. `C_LocalExtremaAddSamples`, one or more times, to add time series values.
3. `C_LocalExtremaGet` to obtain the indices of the local extrema.
4. `C_DestroyLocalExtrema` to free memory allocated by `C_CreateLocalExtrema`.

Once you have finished finding local extrema, you must call `C_DestroyLocalExtrema` to free memory allocated by `C_CreateLocalExtrema`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpLocalExtremaHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which the local extrema handle will be returned. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_DestroyLocalExtrema.md]] -- frees memory allocated by this function
- [[C_LocalExtremaAddSamples.md]] -- adds time series samples
- [[C_LocalExtremaGet.md]] -- gets the local extrema indices
