---
title: "The model"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Themodel.htm"
toc_path: "User interface|Introduction"
source_hash: "7271c2c4fdea3e3aaf303883c8f2a388566a745c.html"
topics: [model, objects, general, environment, model-browser, data-files]
entities_referenced: [General, Environment]
concepts_referenced: [model-structure, object-naming, case-insensitivity]
related_pages: ["Modelbrowser.md", "Datafiles.md"]
last_ingested: "2026-05-05"
---
# The model

## Summary
This page introduces the fundamental concept of an OrcaFlex model -- a mathematical computer model built from objects representing the parts of a physical offshore system (vessels, buoys, lines, etc.). Every model always contains two standard objects (General and Environment), and additional objects can be added via the model browser or toolbar with no limit other than computer capacity. Object names are case-insensitive (matching Windows file name behaviour), and the model can be saved to a data file at any time.

## Key Content

### What is a model
OrcaFlex works by building a mathematical computer model of your system. This model consists of a number of objects that represent the parts of the system -- e.g. vessels, buoys, lines etc.

### Object naming
Each object has a name, which can be any length. Object names are **not** case-sensitive, so **Riser**, **riser** and **RISER** would all refer to the same object. This behaviour is the same as for Windows file names.

### Standard objects
The model always has two standard objects:

- **General** contains general data, such as title, units etc.
- **Environment** represents the sea, seabed, waves, current etc.

### Adding objects and saving
You can then use the model browser or the toolbar to add other objects to represent the parts of your system. There is no limit, other than the capacity of your computer, to the number of objects you can add to the model. At any time, you can save your model to a data file.

## Cross-References
- [[Modelbrowser.md|Model browser]] -- for adding and managing objects
- [[Datafiles.md|Data files]] -- for saving models
