---
title: "Python reference: WaveComponent"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythonreference,WaveComponent.htm"
toc_path: "Python interface|Python reference"
source_hash: "0e62d8dd4c4e01cf3c6a70037d160dc88cb9b083.html"
topics: ["python", "api", "reference", "wave", "environment"]
entities_referenced: ["WaveComponent", "Model"]
concepts_referenced: ["python-interface", "wave-environment"]
related_pages: ["orcfxapi/python/Model.md"]
last_ingested: "2026-05-05"
---
# Python reference: WaveComponent

## Summary
`WaveComponent` represents the C API `TWaveComponent2` structure. It describes a single wave component in the environment (direction, significant height, period, spectrum type, etc.).

## Key Content

### Construction
Not created directly. A list of `WaveComponent` objects is returned by the Model property `waveComponents`.

### Attributes
The attributes are the same as in `TWaveComponent2`.

## Cross-References
- [[Model.md|Model]] — provides waveComponents property
