---
title: "Custom replays"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Customreplays.htm"
toc_path: "User interface|Replays"
source_hash: "08513d8fb06c1b1c2ee1422aaa532f134f9aa7d2.html"
topics: [user-interface, replays, custom-replays, animation, static-snapshots, view-parameters, panning, rotating, zooming]
entities_referenced: []
concepts_referenced: [custom-replay, static-snapshots, replay-specification, replay-wizard, view-parameters-in-replay]
related_pages: ["Replays.md", "Customreplaywizard.md", "Replayparameters.md", "Replaymenu.md"]
last_ingested: "2026-05-05"
---
# Custom replays

## Summary
Custom replays allow users to piece together arbitrary frames from one or more OrcaFlex files, enabling animations of static configurations (like installation procedures) or sequences from multiple simulations with variable timing. They provide complete control over view size, view angles, and view centre to achieve panning, rotating, and zooming effects. Custom replays are built using the custom replay wizard and saved to a replay specification file. They share some standard replay parameters (speed, continuous, all views, show trails).

## Key Content

### What are custom replays?
Custom replays allow you to piece together arbitrary frames from one or more OrcaFlex files. Each frame of the replay can be either the static configuration, or a snapshot of a specified time in a dynamic simulation file.

Using frames of static configurations you can string together a series of *static snapshots* giving, for example, an animation of an installation procedure. Using frames from dynamic simulation files allows you to create replays where the frames are from one or more simulations, and, if you wish, vary the time intervals between frames. Frames of both static and dynamic configurations can be included in the same custom replay. In addition you are able to vary the view size, view angles and view centre to achieve panning, rotating and zooming effects.

### How to use custom replays
To use the custom replay feature you must first set the replay type data item on the replay parameters form to **custom replay**. Next you must build the custom replay which is most easily done using the custom replay wizard, which can be opened by clicking the **custom replay wizard** button.

### Replay specification
This is the file containing the custom replay specification -- that is the file that is saved by the custom replay wizard.

### Custom replay parameters
Custom replays also make use of some of the parameters needed for standard simulation replays. These parameters are **target speed**, **continuous**, **all views** and **show trails**.

## Cross-References
- [[Replays.md|Replays]]
- [Replay parameters form -- replay type](Replaymenu.htm#MenuReplayEditReplayParameters)
- [[Customreplaywizard.md|Custom replay wizard]]
- [[Replayparameters.md|Replay parameters]]
