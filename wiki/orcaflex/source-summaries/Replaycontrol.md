---
title: "Replay control"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Replaycontrol.htm"
toc_path: "User interface|Replays"
source_hash: "7c88939e78658bf2dbe8f457f86fd0d34dcd76c4.html"
topics: [user-interface, replays, toolbar, keyboard-shortcuts, replay-control, slider, time-control]
entities_referenced: []
concepts_referenced: [replay-start-stop, replay-step, replay-speed, replay-slider, replay-time-control, keyboard-shortcuts]
related_pages: ["Replays.md", "Replayparameters.md", "Replaymenu.md", "Toolbar.md"]
last_ingested: "2026-05-05"
---
# Replay control

## Summary
This page documents the toolbar buttons, menu items, and keyboard shortcuts used to control a replay (start, stop, step forward/backward, speed up/slow down) and access replay parameters. It also describes additional time controls: a precise time-entry drop-down button and a slider for direct time positioning. The replay time can be displayed on and controlled from time history graphs.

## Key Content

### Control methods
The replay can be controlled from the replay menu, by using toolbar buttons or with shortcut keys. In addition, some replay settings can only be modified on the replay parameters form.

### Replay toolbar controls

| Button | Menu item | Shortcut | Action |
|--------|-----------|----------|--------|
| (Start icon) | Replay \| Start replay | CTRL+R | Start replay |
| (Stop icon) | Replay \| Stop replay | CTRL+R | Stop replay |
| (Step icon) | Replay \| Step replay forwards | CTRL+A | Step to next frame and pause |
| (Step icon) + SHIFT | Replay \| Step replay backwards | CTRL+B | Step to previous frame and pause |
| | Replay \| Replay faster | CTRL+F | Speed up replay |
| | Replay \| Replay slower | CTRL+SHIFT+F | Slow down replay |
| (Edit params icon) | Replay \| Edit replay parameters | CTRL+D | Edit replay parameters |

### Replay time control
Next to the **step replay** button is a drop-down button which allows you to enter directly a replay time. This can be used for precise control of the replay time. This can be particularly useful for long simulations for which the slider control does not provide sufficient resolution.

### Replay slider control
The final part of the replay toolbar is the replay slider. This allows direct control of the replay time. Drag the slider to the left to move to an earlier part of the replay and to the right to move to a later part. For fine grained adjustment of replay time you can use the Replay | Step replay forwards and Replay | Step replay backwards actions or alternatively their shortcuts, CTRL+A and CTRL+B. The replay time is displayed on and can be controlled from time history graphs.

## Cross-References
- [[Replays.md|Replays]]
- [Replay menu](Replaymenu.htm)
- [[Toolbar.md|Toolbar]]
- [Mouse and keyboard actions](Mouseandkeyboardactions.htm)
- [[Replayparameters.md|Replay parameters]]
- [Graphs -- replay time indicator](Graphs.htm#GraphReplayTimeIndicator)
