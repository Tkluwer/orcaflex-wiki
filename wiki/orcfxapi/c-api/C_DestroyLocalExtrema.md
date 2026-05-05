---
title: "C_DestroyLocalExtrema"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_DestroyLocalExtrema(TOrcFxAPIHandle LocalExtremaHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_DestroyLocalExtrema.htm"
source_hash: "68e8fee8410d83146568837c7562daa1ea8f77f0.html"
topics: ["results", "local-extrema", "destroy"]
related_functions: ["C_CreateLocalExtrema.md", "C_LocalExtremaAddSamples.md", "C_LocalExtremaGet.md"]
---
# C_DestroyLocalExtrema

## Signature
```c
void C_DestroyLocalExtrema(
    TOrcFxAPIHandle LocalExtremaHandle,
    int *lpStatus
);
```

## Description
Call `C_DestroyLocalExtrema` to free memory allocated by `C_CreateLocalExtrema`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| LocalExtremaHandle | TOrcFxAPIHandle | IN | The local extrema handle obtained by calling `C_CreateLocalExtrema`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_CreateLocalExtrema.md]] -- creates a local extrema handle
- [[C_LocalExtremaAddSamples.md]] -- adds samples to the local extrema
- [[C_LocalExtremaGet.md]] -- gets local extrema results
