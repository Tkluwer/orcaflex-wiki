---
title: "MATLAB reference: ofxBitmapCanvas"
product: "OrcFxAPI"
type: reference
language: "MATLAB"
signature: "ofxBitmapCanvas"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/MATLABreference,ofxBitmapCanvas.htm"
source_hash: "82062b55be24e892e9421c31b04781c6218e931d.html"
topics: [matlab, bitmap, canvas, view, snapshot]
related_functions: ["ofxModel.md"]
---
# MATLAB reference: ofxBitmapCanvas

## Description
The `ofxBitmapCanvas` class is used to create a bitmap image formed from multiple snapshots from one or more models.

A canvas is created by first constructing an instance of `ofxBitmapCanvas`. The `Draw` method is then called repeatedly to draw snapshots to the canvas. When all snapshots are drawn, the `Save` or `SaveMem` methods are called to obtain the completed image. Finally, the `Close` method must be called to release memory and resources allocated by the canvas.

## Construction
```matlab
canvas = ofxBitmapCanvas(width, height)
canvas = ofxBitmapCanvas(sourceCanvas)
```
For the first option, `width` and `height` (in pixels) specify the dimensions of the canvas. For the second option, the new instance is initialised with the existing image in `sourceCanvas`.

## Methods

### Draw
```matlab
Draw(model[, viewParameters])
```
Called repeatedly to draw snapshots on the canvas. Each snapshot is created from the OrcaFlex model specified by `model`. To draw a snapshot at a specific time, set `model.simulationDrawTime` before calling `Draw`. The `viewParameters` parameter specifies the 3D view parameters. The `Height`, `Width`, `FileFormat`, and `JpegCompressionQuality` fields of the view parameters are ignored.

### Save
```matlab
Save(fileName, fileFormat[, jpegCompressionQuality])
```
Saves the completed image to the file named `fileName`. The `fileFormat` parameter should be one of: `bffWindowsBitmap`, `bffPNG`, `bffGIF`, `bffJPEG`, `bffPDF` or `bffRGB`. The `jpegCompressionQuality` parameter (1-100) defaults to 95.

### SaveMem
```matlab
SaveMem(fileFormat[, jpegCompressionQuality])
```
Saves the completed image returning it as an array of bytes.

### Close
```matlab
Close()
```
Call after the image has been saved to release memory and resources.

## See Also
- [[ofxModel.md]] — OrcaFlex model for generating snapshots
