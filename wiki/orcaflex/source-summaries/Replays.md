---
title: "Replays"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Replays.htm"
toc_path: "User interface|Replays"
source_hash: "acc676a53d1f173869a9910ab06c5f52402f79be.html"
topics: [user-interface, replays, animation, 3d-views, time-domain, frequency-domain, video-export, custom-replays, restarts]
entities_referenced: []
concepts_referenced: [replay-animation, active-simulation-replay, custom-replay, restarts-replay, regular-spaced-times, snapshot-times, video-export, avi-format, pdf-export]
related_pages: ["3Dviews.md", "Replaycontrol.md", "Replayparameters.md", "Customreplays.md", "Preferences.md"]
last_ingested: "2026-05-05"
---
# Replays

## Summary
A replay is a sequence of 3D views shown one after another to give an animation, like a short film where each frame is a snapshot of a model at a given time. There are three replay types: active simulation replays (from the currently active simulation), custom replays (user-controlled frames, possibly from different files), and restarts replays (from a chain of restart models). Replays are a natural result of time domain simulation, but can also be synthesised following frequency domain simulation. Videos can be exported as AVI or PDF files.

## Key Content

### What is a replay?
A **replay** is a sequence of 3D views shown one after another to give an animation. A replay is therefore like a short length of film, with each frame of the film being a snapshot of a model as it was at a given time. There are various controls and parameters that allow you to control a replay. Replays are a natural result of time domain simulation, but it is also possible to synthesise replays following frequency domain simulation.

### Replay type

1. **Active simulation replays** show the currently active simulation over a specified continuous time period at regularly spaced intervals. For time domain analyses, this type of replay can only cover the period that has already been simulated. If you have a time history graph window open when the replay is run, and the simulation was conducted in the time domain, then the replay time is indicated on the graph.

2. **Custom replays** are those where you have complete control over frames which make up the replay. This means that, for example, you are not restricted to regularly spaced times; you can have frames from different simulation files in the same replay; you can include frames showing the static configuration of a model; you may vary the view size, view angles and view centre to achieve panning, rotating and zooming effects. Custom replays were originally introduced to help visualise series of static snapshots, for example during a lowering operation. However, the facility is very powerful and you are certainly not restricted to this application.

3. **Restarts replays** show frames from the current model's chain of restarts. You must select which restart parent models you wish to include. Only models further up the chain can be selected, so typically you would load the simulation file of the final child model. Each selected parent model is considered in turn, and frames are shown for simulation times that fall within the specified period.

### Active simulation replay times
There are two options for specifying the times used for an active simulation replay:

1. **Regularly spaced**, where the times used for the replay are at regular spaced intervals and cover a range determined by the period specified on the replay form.

2. **Snapshots**, where the times are specified explicitly in a list.

### Export video
Replays can be exported as either AVI files or as PDF files, using the export video button on the replay parameters form. The generated file uses the view parameters of the most recently selected 3D view window. For PDF output you can specify how many replay frames are output on each page of the exported PDF document.

When you export a video clip you will be asked to select a file name for the video using the standard *save file* dialog. If the add program/file details to output preference is enabled, then each frame in the video has details of that frame (e.g. simulation time) written in the top left-hand corner of the frame.

AVI is a standard video format, so the file can then be imported into other applications, for example to be shown in a presentation. Note however, that AVI is what is known as a *container* format. So whilst the AVI container format is well known and understood, the video stream inside the container is compressed using a codec. Different AVI files can use different codecs and so it is possible for a machine to be able to play some AVI files and not others, depending on which codecs are installed on the machine. In order to play the AVI file you will need to ensure that the codec used to generate the video file has been installed on the target playback machine. The codec used for generating the video file can be set on the preferences form.

**Note:** AVI files can be very large if the window size is large or there are a lot of frames in the replay. Also, resizing video clips (after pasting into your presentation) will introduce aliasing (digitisation errors), so it is often best to set the 3D view window size to the required size **before** you export the video.

## Cross-References
- [[3Dviews.md|3D views]]
- [[Replaycontrol.md|Replay control]]
- [[Replayparameters.md|Replay parameters]]
- [Dynamic analysis -- time domain](Dynamicanalysis.htm#TimeDomainDynamicAnalysis)
- [Time history synthesis](Dynamicanalysis,Timehistorysynthesis.htm)
- [Frequency domain solution](Dynamicanalysis.htm#FrequencyDomainDynamicAnalysis)
- [[Customreplays.md|Custom replays]]
- [Restart analyses](Restartanalyses.htm)
- [[Preferences.md|Preferences]] -- video codec and output preferences
- [Presenting OrcaFlex results](Results,PresentingOrcaFlexresults.htm)
