---
title: "Replay parameters"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Replayparameters.htm"
toc_path: "User interface|Replays"
source_hash: "e7aae8413181064cfe60d9c4eae587f650412326.html"
topics: [user-interface, replays, parameters, replay-period, replay-speed, replay-interval, trails, continuous-replay, all-views, frequency-domain, time-domain]
entities_referenced: []
concepts_referenced: [replay-period, replay-interval, replay-speed, continuous-replay, replay-all-views, show-trails, snapshot-replay, frame-interval, frequency-domain-replay, time-domain-replay]
related_pages: ["Replays.md", "Replaycontrol.md", "3Dviews.md"]
last_ingested: "2026-05-05"
---
# Replay parameters

## Summary
This page documents the replay parameters form, accessed through the edit replay parameters button on the toolbar. Parameters include the replay period (timespan covered), interval between frames, replay speed (as percentage of real time), continuous or non-continuous looping, whether to show the replay in all 3D views or just one, and whether to display grey trails of previous frame positions. Specific notes cover frequency domain replay synthesis and snapshot-based replays.

## Key Content

### Replay period (regular-spaced times only)
The part of the simulation that the replay covers.

For time domain analyses, you can select to replay the whole simulation, just one simulation stage (an asterisk * denotes an incomplete stage), the latest wave period or a user-specified period. If you select user-specified, then you can enter your own start and end times for the replay period. These can be set to ~ which is interpreted as *simulation start time* and *simulation finish time* respectively.

To synthesise a replay following a frequency domain solve, the start and end times must be specified.

### Frequency domain solve type (active simulation replays only)
Following a frequency domain simulation at low frequency, combined linearisation solution frequencies, this option determines whether the synthesised replay shows the wave frequency solve or the low frequency solve.

### Interval (regular-spaced times only)
The simulation time step size between frames of the replay. Using shorter intervals means that you see a smoother animation (though the extra drawing required may slow the animation).

For time domain analyses, the value ~ is interpreted as the actual sample interval, i.e. the smallest possible interval.

For synthesised replays following a frequency domain solve, the value ~ is interpreted as the sample interval for time history synthesis.

**Example:** For a time domain simulation with stages of 8 seconds each, selecting stage 2 and a replay time step of 0.5 seconds causes the replay to show 16 frames, corresponding to times 8.0, 8.5, 9.0, ..., 15.5.

### Frame interval in real time (snapshot times only)
For regular-spaced time replays, there is a well-defined relationship between replay frame rate and real time. For snapshot replays, however, there is no such relationship, so in order to make the replay speed setting meaningful, we introduce an artificial frame interval. For example, if the replay speed is set to 100%, then the replay frame rate is equal to $1/T$ where $T$ is the specified frame interval. If the replay speed is set to 200%, then the frame rate is $2/T$, and so on.

### Speed
Determines how fast the replay is played. It is specified as a percentage of real time, so 100% means at real time, 200% means twice as fast etc.

### Continuous
Continuous means replaying like an endless film loop, automatically cycling back to the first frame after the last frame has been shown; this is suitable for replays of whole cycles of regular cyclic motion. Non-continuous means that there will be a pause at the end of the replay, before it starts again at the beginning; this is more suitable for non-cyclic motion.

### All views
If this is selected, then the replay is shown in all 3D views simultaneously, allowing motion to be viewed from several different viewpoints. Otherwise the replay is played in the currently selected view window only.

### Show trails
If this is selected, then when each frame of the replay is drawn the previous frame is first overdrawn in grey -- this results in grey *trails* showing the path of each object.

## Cross-References
- [[Replays.md|Replays]]
- [Replay menu -- edit replay parameters](Replaymenu.htm#MenuReplayEditReplayParameters)
- [Dynamic analysis -- time domain](Dynamicanalysis.htm#TimeDomainDynamicAnalysis)
- [Dynamic analysis -- frequency domain](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis)
- [Time history synthesis](Dynamicanalysis,Timehistorysynthesis.htm)
- [General data -- frequency domain solution frequencies](Generaldata,Frequencydomain.htm#FrequencyDomainSolutionFrequencies)
- [General data -- logging](Generaldata,Logging.htm)
- [General data -- sample interval for time history synthesis](Generaldata,Results.htm#SampleIntervalForTimeHistorySynthesis)
- [[3Dviews.md|3D views]]
