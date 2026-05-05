---
title: "C_AVIFileFinalise"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_AVIFileFinalise(TOrcFxAPIHandle AVIFileHandle, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_AVIFileFinalise.htm"
source_hash: "b759f3fd95c311a5fa363bd5bc29ba6c5db5af39.html"
topics: ["drawing", "avi", "video"]
related_functions: ["C_AVIFileAddBitmap.md", "C_AVIFileInitialise.md"]
---
# C_AVIFileFinalise

## Signature
```c
void C_AVIFileFinalise(
    TOrcFxAPIHandle AVIFileHandle,
    int *lpStatus
);
```

## Description
`C_AVIFileFinalise` is called to free internal storage used by the `C_AVIFileInitialise` and `C_AVIFileAddBitmap` functions.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| AVIFileHandle | TOrcFxAPIHandle | IN | The handle returned by `C_AVIFileInitialise`. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## See Also
- [[C_AVIFileAddBitmap.md]] -- adds bitmap frames to the AVI file
- [[C_AVIFileInitialise.md]] -- initialises AVI file creation
