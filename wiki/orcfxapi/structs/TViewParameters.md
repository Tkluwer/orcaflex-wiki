---
title: "TViewParameters"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TViewParameters.htm"
source_hash: "e423a47416b2527cb020406f0e615d8cb02206f0.html"
topics: [struct, 3d-view, graphics, view-parameters]
related_functions: ["C_CreateModel3DViewBitmap", "C_CreateViewFilter", "C_GetDefaultViewParameters", "C_SaveModel3DViewBitmapMem", "C_SaveModel3DViewBitmapToFile"]
---
# TViewParameters

## Purpose
The `TViewParameters` data structure defines the parameters of an OrcaFlex 3D View.

## Members
| Name | Type | Description |
|------|------|-------------|
| Size | int | Specifies the size, in bytes, of this data structure. Set to `sizeof(TViewParameters)` before calling a function with a `TViewParameters` parameter. |
| ViewSize | double | Determines the size of the view. |
| ViewAzimuth | double | The azimuth angle of the view. |
| ViewElevation | double | The elevation angle of the view. |
| ViewCentre | TVector | The 3D global coordinates of the point shown at the centre of the view. |
| RelativeToObjectHandle | TOrcFxAPIHandle | The view settings will be relative to this object. Use `NULL` for relative to global axes. |
| Height | int | The height of the view in pixels. |
| Width | int | The width of the view in pixels. |
| BackgroundColour | COLORREF | The background colour of the view. Set using the RGB Windows macro. |
| DrawViewAxes | BOOL | Whether view axes are drawn. |
| DrawScaleBar | BOOL | Whether the scale bar is drawn. |
| DrawGlobalAxes | BOOL | Whether global axes are drawn. |
| DrawEnvironmentAxes | BOOL | Whether environment axes are drawn. |
| DrawLocalAxes | BOOL | Whether local axes are drawn. |
| DrawOutOfBalanceForces | BOOL | Whether out-of-balance forces are drawn. |
| DrawNodeAxes | BOOL | Whether node axes are drawn. |
| GraphicsMode | int | The OrcaFlex graphics mode: `gmWireFrame` or `gmShaded`. |
| FileFormat | int | The bitmap file format. One of: `bffWindowsBitmap`, `bffPNG`, `bffGIF`, `bffJPEG`, `bffPDF`, or `bffRGB`. When `bffRGB`, pixel data is returned as a packed array of RGB values (8 bit colour channels), with size Height * Width * 3. Ignored by `C_CreateModel3DViewBitmap`. |
| ViewGamma | double | The gamma angle for the view. |
| DisturbanceVesselHandle | TOrcFxAPIHandle | Specifies that the sea surface will be drawn as if disturbed by the presence of this vessel. Use `NULL` for undisturbed sea surface. |
| DisturbancePosition | TVector2 | The position on the sea surface at which disturbance due to a vessel will be computed. Only used if sea state RAOs are interpolated on direction and period only. |
| ShadedFillMode | int | The fill mode for shaded graphics: `fmSolid` or `fmMesh`. |
| DrawNameLabels | BOOL | Whether name labels are drawn. |
| DrawConnections | BOOL | Whether connections are drawn. |
| LabelScale | int | A percentage value that determines the size of name labels and label shape text. |
| DrawOrigins | BOOL | Whether origins are drawn. |
| MonochromeOutput | BOOL | When `TRUE`, wire frame views are drawn in black and white. |
| AddDetailsToOutput | BOOL | When `TRUE`, 3D views are drawn with a text label identifying the program version and model details. |
| JpegCompressionQuality | int | A value between 1 and 100 determining JPEG quality. Lower = more compression, smaller files. If negative, defaults to 95. |
| PixelsPerInch | int | Controls how line thickness and fonts are scaled. 96 = 100% system font scaling (minimum). Should match the target display device. |
| DrawSupportCylinderAxes | BOOL | Whether support cylinder axes are drawn. |
| DrawTrails | BOOL | When `TRUE`, wire frame views replicate the show trails option. Fixed parts are not drawn, nor is the sea surface. Remaining parts are drawn in grey. Used to create replays with trails. |
| FilterHandle | TOrcFxAPIHandle | A handle to a view filter object created by `C_CreateViewFilter`. Controls which model components are drawn. `NULL` means no filtering. |
| AntiAliasingMaxSampleCount | int | For shaded graphics, the maximum number of samples per pixel for MSAA. Set to 1 to disable. Typical values: 2, 4, 8. Not advised above 8. |
| ShadedProjectionMode | int | The projection mode for shaded graphics: `pmPerspective` or `pmParallel`. |

## Used By
- [[C_CreateModel3DViewBitmap]]
- [[C_SaveModel3DViewBitmapMem]]
- [[C_SaveModel3DViewBitmapToFile]]
- [[C_GetDefaultViewParameters]]
