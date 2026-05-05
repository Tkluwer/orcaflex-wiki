---
title: "Line statics: User specified starting shape"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linestatics,Userspecifiedstartingshape.htm"
toc_path: "Theory|Static analysis|Line statics"
source_hash: "74e948bb768e3e137a07d4b0b66bc840c7c46657.html"
topics: ["statics", "line-statics", "user-specified", "starting-shape", "restart", "deprecated"]
entities_referenced: ["Line"]
concepts_referenced: ["line-statics", "user-specified-starting-shape", "restart-analysis", "node-positions", "torsion"]
related_pages: ["Linestatics.md", "Restartanalyses.md", "Modelmenu.md", "Generaldata,Statics.md"]
last_ingested: "2026-05-05"
---
# Line statics: User specified starting shape

## Summary
The user specified starting shape method involves no calculation — the user specifies node positions and optionally orientations directly. This allows starting from previously calculated line configurations. However, Orcina no longer recommends this method, as restart analyses are now preferred for most use cases where this method was once applicable.

## Key Content

> **Warning:** We no longer recommend user specified starting shape because there are now more efficient and effective ways of solving problems that would previously have been solved with this method. For many of the use cases where user specified starting shape would once have been applicable, **restart analyses** should now be preferred.

### Method
The user specified starting shape statics method involves **no calculation**. Instead, you specify the node positions and, if **torsion is included**, their orientations, directly.

### Usage
This method allows you to start calculations using line configurations that have already been calculated. The starting shape data can be set from the configuration of a completed calculation by using the **Model | Use specified starting shape for lines** menu item.

In order to use the user specified starting shape statics configuration directly in a subsequent dynamic analysis, you also need to **suppress the other parts of the static analysis** by disabling **step 2 line statics** and **whole system statics**.

## Cross-References
- [[Linestatics.md|Line statics]] -- overall line statics process
- [[Restartanalyses.md|Restart analyses]] -- preferred alternative
- [[Modelmenu.md|Model menu]] -- use specified starting shape for lines command
- [[Generaldata,Statics.md|General data: Statics]] -- step 2 line statics policy, whole system statics
- [[Linedata.md]] -- include torsion
