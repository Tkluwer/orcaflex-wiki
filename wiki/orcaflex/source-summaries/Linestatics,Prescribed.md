---
title: "Line statics: Prescribed"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linestatics,Prescribed.htm"
toc_path: "Theory|Static analysis|Line statics"
source_hash: "b70b7c628342c8f960ac988682a4d343d0bb7b19.html"
topics: ["statics", "line-statics", "prescribed", "pull-in", "seabed-track", "as-laid"]
entities_referenced: ["Line"]
concepts_referenced: ["line-statics", "prescribed-starting-shape", "pull-in-analysis", "seabed-track", "as-laid-configuration"]
related_pages: ["Linestatics.md", "Linedata,Prescribedstartingshape.md", "Staticanalysis.md"]
last_ingested: "2026-05-05"
---
# Line statics: Prescribed

## Summary
The prescribed method is intended primarily for pull-in analyses. It provides a convenient way of setting up the line in its as-laid (pre-pull-in) starting position, ready for a time simulation of the pull-in. The starting shape is defined by a track on the seabed, specified as a sequence of circular arc sections, each with user-specified length and angle of turn.

## Key Content

### Purpose
The prescribed method is intended primarily for **pull-in analyses**. It provides a convenient way of setting the line up in the **as laid** (i.e. before pull-in) starting position, ready for a time simulation of the pull-in.

### Method
The starting shape of the line is specified by **defining a track on the seabed**. The track is defined as a sequence of **track sections**, each of which is a **circular arc** of user-specified length and angle of turn. The line is then laid along this track.

## Cross-References
- [[Linestatics.md|Line statics]] -- overall line statics process
- [[Linedata,Prescribedstartingshape.md|Line data: Prescribed starting shape]] -- track definition and laying out the line
- [[Staticanalysis.md|Static analysis]] -- overall statics analysis
