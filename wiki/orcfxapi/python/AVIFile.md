---
title: "Python reference: AVIFile"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,AVIFile.htm"
toc_path: "Python interface|Python reference"
source_hash: "4f1063fddca464bd6c360111d2bf37f4ce514d40.html"
topics: ["python", "api", "reference", "video", "avi", "rendering"]
entities_referenced: ["AVIFile", "Model"]
concepts_referenced: ["python-interface", "video-export"]
related_pages: ["orcfxapi/python/Model.md", "orcfxapi/python/ViewParameters.md"]
last_ingested: "2026-05-05"
---
# Python reference: AVIFile

## Summary
`AVIFile` is the Python interface to the OrcaFlex video file creation capability. Frames are added via repeated `AddFrame` calls and the file is finalised with `Close`. A context manager (`OpenAVIFile`) is also available.

## Key Content

### Construction
```python
AVIFile(filename, codec, interval, width, height)
```
- **filename**: Name of the AVI file to create.
- **codec**: Four-character string identifying the video encoding algorithm. Use `"MRLE"` for wire frame videos, `"XVID"` for shaded graphics.
- **interval**: Time in seconds between replay frames.
- **width**, **height**: Dimensions of each replay frame in pixels.

### Methods

#### AddFrame
```python
AddFrame(model, drawTime, viewParameters=None)
```
Called repeatedly to add frames to the video in order. Each frame is created from the specified `model`.

- **drawTime**: Simulation time of the frame. If before simulation start, the model is drawn at start. If after simulation end, drawn at end. Pass `OrcinaDefaultReal()` to draw the model in its latest state:
  1. Reset state → reset model configuration
  2. Statics calculating → configuration after latest static iteration
  3. Statics complete, simulation not started → static configuration
  4. Simulation active → configuration after latest time step

- **viewParameters**: 3D view parameters for the frame. Omitted = model defaults. `Height` and `Width` fields are ignored since they're set in the constructor.

#### Close
```python
Close()
```
Must be called after all frames are added to finalise the video file.

### Context manager

```python
OpenAVIFile(filename, codec, interval, width, height)
```
Creates a context manager that ensures `Close` is called when exiting the `with` block. Returns an instance of `AVIFile`.

```python
with OpenAVIFile(filename, codec, interval, width, height) as aviFile:
    aviFile.AddFrame(model, 1)
    aviFile.AddFrame(model, 2)
    aviFile.AddFrame(model, 3)
    # etc.
```

## Cross-References
- [[Model.md|Model]] — the OrcaFlex model from which frames are drawn
- [[ViewParameters.md|ViewParameters]] — controls the 3D view appearance
- [[OrcFxAPImodule.md|OrcFxAPI module]] — provides `OrcinaDefaultReal()`
