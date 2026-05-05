---
title: "Object tags"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Objecttags.htm"
toc_path: "Modelling, data and results"
source_hash: "419ba840fbafc9c64d9721f062b2bed7b874aec4.html"
topics: [object-tags, user-data, metadata, external-functions, post-processing, YAML]
entities_referenced: []
concepts_referenced: ["object-tags", "external-functions", "batch-script", "YAML"]
related_pages: []
last_ingested: "2026-05-05"
---
# Object tags

## Summary
This page documents OrcaFlex's object tags system -- user-defined name/value pairs attached to model objects. Tags are ignored by built-in calculation routines and are intended for use by external functions, post-calculation actions, and post-processing scripts. The page covers editing, YAML import/export, and programmatic access from code (Python example provided).

## Key Content

### Overview
Objects in an OrcaFlex model maintain a set of name/value pairs known as **tags**. These tags are:
- **User-defined**: Entirely up to the user to decide if and how to use them.
- **Ignored by built-in routines**: The OrcaFlex calculation code does not refer to tags.
- **Intended for**: External functions, post calculation actions, post-processing scripts, etc.

### Editing Tags
Each object that supports tags has a tags data page on the object data form where tags can be viewed and edited.

- **Names must be unique** (tags are referred to by name).
- **Names are not case-sensitive**.
- **Values can be multi-line strings**, although it may be more convenient to split multi-line values into separate tags with single line values.
- Tags can be exported and imported as **YAML files** -- useful for reusing tags across objects or copying between models.
- Selected tags can be copied using standard Ctrl+C and Ctrl+V keyboard actions.

### Using Tags
Built-in OrcaFlex calculation code does not refer to tags. Typically, user code refers to them. Example Python code to read PID controller constants:

```python
k0 = float(obj.tags.k0)
kP = float(obj.tags.kP)
kI = float(obj.tags.kI)
kD = float(obj.tags.kD)
```

where `obj` refers to the model object that owns the tags.

Tags can be modified by batch script and in text data files. Detailed examples demonstrating use of tags from code can be found in the external function examples.

## Cross-References
- Links to pages not yet ingested: Externalfunctions.htm; Batchscript,Examplesofsettingdata.htm; Textdatafiles,Examplesofsettingdata.htm; Dataforms.htm
