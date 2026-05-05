---
title: "TAVIFileParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TAVIFileParameters.htm"
source_hash: "bfe5e8da65f0be7c880eef0ff4b2b6b69374193c.html"
topics: ["struct", "avi", "video"]
related_functions: ["../c-api/C_AVIFileInitialise.md"]
---
# TAVIFileParameters

## Purpose
The `TAVIFileParameters` data structure is used to control how an AVI video file is constructed.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set this member to `sizeof(TAVIFileParameters)` before calling a function with a `TAVIFileParameters` parameter. |
| Codec | char[4] | The four character code (FOURCC) of the codec to be used to compress the AVI file. For wire frame videos this should be "MRLE". For shaded graphics videos this would normally be set to "XVID" to specify the XVID codec. If a compressed video stream cannot be created using the specified codec then the AVI file will be generated uncompressed. |
| Interval | double | The interval in seconds between frames of the video. |

## Used By
- [[../c-api/C_AVIFileInitialise.md|C_AVIFileInitialise]]

## Notes
- The `Interval` is the interval between frames when the video is viewed. It is NOT the interval in OrcaFlex simulation time between frames.
- If a compressed video stream cannot be created using the specified codec, the AVI file is generated uncompressed (e.g. wrong FOURCC or codec does not allow encoding).
