---
title: "Python reference: BitmapCanvas"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,BitmapCanvas.htm"
toc_path: "Python interface|Python reference"
source_hash: "c4711bfbef9ed8cadad1024ff4dd5630e5ed49bc.html"
topics: ["python", "api", "reference", "bitmap", "image", "rendering"]
entities_referenced: ["BitmapCanvas", "Model"]
concepts_referenced: ["python-interface", "image-export"]
related_pages: ["orcfxapi/python/Model.md", "orcfxapi/python/ViewParameters.md"]
last_ingested: "2026-05-05"
---
# Python reference: BitmapCanvas

## Summary
`BitmapCanvas` creates a bitmap image composed of multiple snapshots from one or more models. Snapshots are added via repeated `Draw` calls, the image is saved via `Save` or `SaveMem`, and resources are released with `Close`. Two context managers are available: `CreateBitmapCanvas` and `CreateBitmapCanvasClone`.

## Key Content

### Construction
```python
BitmapCanvas(width=None, height=None, canvas=None)
```
Two creation modes:
1. Specify `width` and `height` (pixels) to determine canvas size, or
2. Specify `canvas` (an existing `BitmapCanvas` instance) to initialise with an existing image.

### Methods

#### Draw
```python
Draw(model, viewParameters=None)
```
Called repeatedly to draw snapshots on the canvas. Each snapshot is from the specified `model`. To draw at a specific simulation time, set `model.simulationDrawTime` before calling `Draw`.

- **viewParameters**: 3D view parameters for the frame. Omitted = model defaults. `Height`, `Width`, `FileFormat`, and `JpegCompressionQuality` fields are ignored.

#### Save
```python
Save(fileName, fileFormat, jpegCompressionQuality=None)
```
Saves the completed image to `fileName`. `fileFormat` is a `BitmapFileFormat` enum value. `jpegCompressionQuality` (1-100, default 95) only applies to JPEG files.

#### SaveMem
```python
SaveMem(fileFormat, jpegCompressionQuality=None)
```
Saves the completed image, returning it as a `bytearray`. Parameters same as `Save`.

#### Close
```python
Close()
```
Must be called after saving to release memory and resources.

### Context managers

#### CreateBitmapCanvas
```python
CreateBitmapCanvas(width, height)
```
Context manager that ensures `Close` is called on exit. Returns a `BitmapCanvas` instance.

```python
with OrcFxAPI.CreateBitmapCanvas(width, height) as canvas:
    for model in models:
        canvas.Draw(model, viewParameters)
    canvas.Save("image.png", OrcFxAPI.BitmapFileFormat.PNG)
```

#### CreateBitmapCanvasClone
```python
CreateBitmapCanvasClone(canvas)
```
Creates a new `BitmapCanvas` initialised with the existing image in `canvas`. Returns the new instance.

```python
with OrcFxAPI.CreateBitmapCanvasClone(existingCanvas) as canvas:
    for model in models:
        canvas.Draw(model, viewParameters)
    canvas.Save("image.png", OrcFxAPI.BitmapFileFormat.PNG)
```

## Cross-References
- [[Model.md|Model]] — the OrcaFlex model from which snapshots are drawn
- [[ViewParameters.md|ViewParameters]] — controls 3D view appearance and rendering options
