---
title: "C_AVIFileAddBitmap"
product: "OrcFxAPI"
type: reference
language: "C"
signature: "void C_AVIFileAddBitmap(TOrcFxAPIHandle AVIFileHandle, HBITMAP Bitmap, int *lpStatus);"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/C_AVIFileAddBitmap.htm"
source_hash: "d9c5ee29944a5fc8b28a12d96dc23c88727460f5.html"
topics: ["drawing", "avi", "video", "bitmap"]
related_functions: ["C_AVIFileFinalise.md", "C_AVIFileInitialise.md", "C_CreateModel3DViewBitmap.md"]
---
# C_AVIFileAddBitmap

## Signature
```c
void C_AVIFileAddBitmap(
    TOrcFxAPIHandle AVIFileHandle,
    HBITMAP Bitmap,
    int *lpStatus
);
```

## Description
`C_AVIFileAddBitmap` is called to add a new frame to an AVI video file. The function is called once per frame of the video. Each frame is added sequentially in the order in which this function was called. When all the frames have been added you must call `C_AVIFileFinalise`.

## Parameters
| Name | Type | Direction | Description |
|------|------|-----------|-------------|
| AVIFileHandle | TOrcFxAPIHandle | IN | The handle returned by `C_AVIFileInitialise`. |
| Bitmap | HBITMAP | IN | A handle to a bitmap representing the AVI file frame to be added. Typically this parameter will have been created by a call to `C_CreateModel3DViewBitmap`. After calling this function it is the caller's responsibility to delete this bitmap handle when it is no longer needed by calling the Windows function `DeleteObject`. Failure to do this will result in a Windows resource leak. |
| lpStatus | int* | OUT | Points to a variable in which the status result for the function call will be returned. |

## Returns
| Type | Description |
|------|-------------|
| void | No return value. Status is returned via the lpStatus parameter. |

## Notes
- All the bitmaps passed to this function during the creation of a single AVI file should be compatible with each other. That is they should have the same dimensions, colour depth etc. In addition, they must use a colour depth which is compatible with the specified codec.
- Usually the bitmaps will all come from the same simulation and will have the same view parameters. However, you can vary view parameters to zoom in and move around the model. You can also add bitmaps from different simulations so as to glue together separate replays. A watermark could be added to the bitmaps by using standard Windows GDI drawing functions.

## See Also
- [[C_AVIFileFinalise.md]] -- finalises and writes the AVI file
- [[C_AVIFileInitialise.md]] -- initialises AVI file creation
- [[../structs/TAVIFileParameters.md]] -- AVI file codec and parameters
