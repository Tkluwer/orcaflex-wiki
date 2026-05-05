---
title: "Building a library"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Buildingalibrary.htm"
toc_path: "User interface|Libraries"
source_hash: "4dfd220f85807d7781edeb0630ab702d0321483f.html"
topics: [libraries, model browser, data files, object reuse, QA]
entities_referenced: [Line Type, Attachment Type, Vessel Type, Variable Data]
concepts_referenced: [library building, model browser, object import, library files, data files as libraries]
related_pages: ["Libraries.md", "Usinglibraries.md"]
last_ingested: "2026-05-05"
---
# Building a library

## Summary
This page explains that an OrcaFlex library file is simply an ordinary OrcaFlex data file. To build a library, you start from a blank model, add objects in the usual way, or import objects from existing project data files using the model browser. You can combine objects from multiple data files into one library file, which can then be saved and reused. Separate libraries can be maintained for different object categories (line types, vessel types, etc.).

## Key Content

### What a Library Is
A library file is simply an OrcaFlex data file -- you can use any OrcaFlex data file as a library. In practice it is most convenient to put commonly used OrcaFlex objects into files designated as library files.

### How to Build a Library
You build a library file in the same way as a standard OrcaFlex data file. Starting with a blank model you can add objects and set their data. Typically, you would want to reuse objects previously created for a project.

To do this:
1. Open the model browser.
2. Load your project data file as a library using the open button on the model browser.
3. Import the required objects as described in using libraries.
4. Repeat with different data files until you have all the objects you wish to keep.
5. Close the model browser and save the data file. This saved file can now be used as a library.

**Notes:**
- Because they are OrcaFlex models, libraries contain general and environment data, but these would not usually be used, except perhaps for the general data comment field which can act as a title.
- Because the library file is just an ordinary OrcaFlex data file, it can also be opened using File | Open. This allows you to edit the data of the objects in the library.

### Library Organisation
You can set up as many library files as you wish. For example, you might have separate libraries for line types, attachment types, vessel types, variable data sources etc., or you may choose to use just one library for everything. The model browser's **Library** menu contains a list of the most recently used libraries.

## Cross-References
- [[Libraries.md|Libraries]] -- concept overview
- [[Usinglibraries.md|Using libraries]] -- how to use libraries to import objects
- Modelbrowser.htm -- model browser
- Linetypes,Data.htm -- line type data
- Attachmenttypes.htm -- attachment types
- Vesseltypes.htm -- vessel types
- Variabledata.htm -- variable data sources
- Datafiles.md -- data files
- Filemenu.htm -- File | Open
- Generaldata.htm -- general data comments field
