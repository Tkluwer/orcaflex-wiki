---
title: "C_AVIFileInitialise"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_AVIFileInitialise(TOrcFxAPIHandle *lpAVIFileHandle, LPCTSTR lpAVIFileName, const TAVIFileParameters *lpAVIFileParameters, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_AVIFileInitialise.htm"
source_hash: "69cda317529c081299ae2a1a82b5d176dc909019.html"
topics: ["drawing", "avi", "video"]
related_functions: ["C_AVIFileAddBitmap.md", "C_AVIFileFinalise.md"]
---
# C_AVIFileInitialise

## Signature
```c
void C_AVIFileInitialise(
    TOrcFxAPIHandle *lpAVIFileHandle,
    LPCTSTR lpAVIFileName,
    const TAVIFileParameters *lpAVIFileParameters,
    int *lpStatus
);
```

## Description
`C_AVIFileInitialise` is used to create an AVI video file. This function must be called to initialise internal storage needed for creating the AVI file. You then call `C_AVIFileAddBitmap` to add each frame of the video. Finally `C_AVIFileFinalise` must be called to free the internal storage.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| lpAVIFileHandle | TOrcFxAPIHandle* | OUT | Points to a variable in which a handle to the internal storage used in the AVI file construction will be returned. This handle must be passed to the `C_AVIFileAddBitmap` and `C_AVIFileFinalise` functions. |
| lpAVIFileName | LPCTSTR | IN | Points to a null-terminated string containing the name of the AVI file to be saved. |
| lpAVIFileParameters | const TAVIFileParameters* | IN | Points to a `TAVIFileParameters` variable which specifies the parameters of the AVI file. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
The Unicode function name is `C_AVIFileInitialiseW` and the ANSI function name is `C_AVIFileInitialiseA`.

## See Also
- [[C_AVIFileAddBitmap.md]] -- adds bitmap frames to the AVI file
- [[C_AVIFileFinalise.md]] -- finalises and frees internal storage
- [[../structs/TAVIFileParameters.md]] -- AVI file parameters structure
