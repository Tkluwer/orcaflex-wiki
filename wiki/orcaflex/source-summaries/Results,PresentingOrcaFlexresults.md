---
title: "Results: Presenting OrcaFlex results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Results,PresentingOrcaFlexresults.htm"
toc_path: "User interface|Results"
source_hash: "5332033dbe3df18af5c091a49918416ab1044260.html"
topics: [results, presentation, PowerPoint, graphs, copy-paste, replays, video-export, AVI, XVID]
entities_referenced: []
concepts_referenced: ["results-presentation", "enhanced-metafile", "video-export", "XVID-codec", "paste-special"]
related_pages: ["Resultsmenu.md", "Replays.md", "Graphs.md"]
last_ingested: "2026-05-05"
---
# Results: Presenting OrcaFlex results

## Summary
This page provides practical tips for transferring OrcaFlex results into slide presentations (such as Microsoft PowerPoint). It covers two main methods: copy/paste of graphs (recommending Paste Special with enhanced metafile format for better resolution), and exporting replays to AVI video files for embedding. Specific guidance is given for inserting XVID-encoded AVI files correctly as video clip objects in PowerPoint, including avoiding aliasing from resizing and the need for the XVID codec on the presentation computer.

## Key Content

### Graphs
Graphs can be transferred from OrcaFlex to presentation programs by simple copy + paste.

**Note:** In PowerPoint, instead of using paste, it is better to use paste special and then select the enhanced metafile format. This gives better resolution than the default paste action.

### Replays
[Replays](Replays.htm) can be transferred by [exporting](Replays.htm#ReplaysExportVideo) to an AVI file and then importing that video clip file into the presentation program.

An XVID encoded AVI file (and possibly other codecs) added to Microsoft PowerPoint slides as a movie object may not play correctly (displaying a blank screen on replay, or the video only appearing in full screen mode). To avoid these problems, an XVID AVI file needs to be inserted as a **video clip** object. This can be done in two ways:

1. Drag and drop the AVI file onto the PowerPoint slide, or
2. From the PowerPoint menu, choose Insert | Object. Select 'create from file' and browse to your file (do not select the 'link' option).

To set options such as auto repeat, right-click on the image in the slide, then select Video clip object | Open, this displays the video player window and menus.

The video clip object links to the AVI file (it is not embedded within PowerPoint) so the file location needs to be accessible when running the presentation. The computer running the presentation must also have the XVID codec installed.

**Note:** Resizing video clips (after pasting into your presentation) will introduce aliasing (re-digitisation errors) so it is best to set the OrcaFlex 3D view window to the required size **before** you export the video.

## Cross-References
- [[Replays.md|Replays]] -- replay functionality and video export
- [[Graphs.md|Graphs]] -- graph windows in OrcaFlex
- [[Resultsmenu.md|Results menu]] -- results menu overview
