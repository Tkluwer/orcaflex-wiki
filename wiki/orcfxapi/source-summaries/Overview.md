---
title: "Overview"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Overview.htm"
toc_path: "Introduction"
source_hash: "e55b3fe0bac0c05c48609ace5556d16895acb063.html"
topics: ["api", "overview", "model", "objects", "workflow"]
entities_referenced: ["model", "environment"]
concepts_referenced: ["object-model", "time-history-extraction"]
related_pages: ["orcfxapi/source-summaries/Introduction.md", "orcfxapi/source-summaries/Typicaluse.md"]
last_ingested: "2026-05-05"
---
# Overview

## Summary
OrcaFlex is object-oriented. A marine system is represented by a `model` object — a data structure into which simulations and their results are loaded. Within the model, other objects represent the environment, vessels, buoys, lines, links, etc. The typical API workflow is: create a model, load a simulation, enumerate objects, extract time history results, then destroy the model.

## Key Content

### Object-Oriented Model
OrcaFlex creates a `model` object to represent a marine system. Within the model object, other objects are created for each component:
- An **environment** object representing the seabed, sea, waves, etc.
- Objects for each **vessel**, **buoy**, **line**, **link**, etc.

### API Workflow

1. **CreateModel** — Call `C_CreateModel` to create the model object. This returns the model handle and also creates the environment object.

2. **LoadSimulation** — Call `C_LoadSimulation` to load a simulation into the model. This creates all other objects (vessels, buoys, lines, etc.) included in that simulation and reads the simulation results into memory.

3. **EnumerateObjects** — Call `C_EnumerateObjects` to obtain the handles, types, and names of all objects. Store these in your own list of object information records.

4. **Extract Results** — Use three functions for time history extraction:
   - `C_GetNumOfSamples` — returns the number of samples in the time histories (all have the same count). Use this to allocate memory.
   - `C_GetSampleTimes` — returns the array of sample times that apply to all time histories.
   - `C_GetTimeHistory2` — returns the array of values for a given time history.

5. **DestroyModel** — Call `C_DestroyModel` when finished. This destroys the model and all objects within it.

### Handle Management
When calling OrcFxAPI functions you need the model handle and the handles of other objects in the model. You must set up your own storage for these handles — it is suggested to use a list of object information records, each holding the object handle, type, and name.
