---
title: "C_LocalExtremaGet"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_LocalExtremaGet(TOrcFxAPIHandle LocalExtremaHandle, int *lpIndices, int *lpCount, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_LocalExtremaGet.htm"
source_hash: "f47bd0a63d4a1a35a2e9d5301671467402776f0c.html"
topics: [local-extrema, time-series, results]
related_functions: ["C_CreateLocalExtrema.md", "C_DestroyLocalExtrema.md", "C_LocalExtremaAddSamples.md"]
---
# C_LocalExtremaGet

## Signature
```c
void C_LocalExtremaGet(
    TOrcFxAPIHandle LocalExtremaHandle,
    int *lpIndices,
    int *lpCount,
    int *lpStatus
);
```

## Description
Call `C_LocalExtremaGet` to retrieve the indices of local extrema of the time series defined by earlier calls to `C_LocalExtremaAddSamples`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| LocalExtremaHandle | TOrcFxAPIHandle | IN | The local extrema handle obtained by calling `C_CreateLocalExtrema`. |
| lpIndices | int* | OUT | Points to an array in which the zero-based indices of local extrema will be returned. The array must have a length of at least `*lpCount`. A value of `NULL` can be passed, in which case this argument is not used. |
| lpCount | int* | OUT | Points to a variable in which the number of local extrema is returned. A value of `NULL` can be passed, in which case this argument is not used. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | This function does not return a value. Status is returned via lpStatus. |

## Notes
This function typically needs to be called twice. The first time, pass `NULL` to `lpIndices` and read the local extrema count from the `lpCount` parameter. Then allocate an array large enough to hold these local extrema indices, and pass the address of that array in the second call to the function.

## See Also
- [[C_CreateLocalExtrema.md]] — create a local extrema object
- [[C_DestroyLocalExtrema.md]] — destroy a local extrema object
- [[C_LocalExtremaAddSamples.md]] — add time series samples
