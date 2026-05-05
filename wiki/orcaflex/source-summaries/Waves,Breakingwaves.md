---
title: "Waves: Breaking waves"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Breakingwaves.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "17508b5629959c397c8544d5e8ec7aa35edab122.html"
topics: [breaking waves, wave height limit, Miche criterion, regular waves]
entities_referenced: []
concepts_referenced: [breaking wave height, Miche criterion, Airy wave theory, wave number, nominal depth]
related_pages: ["Waves,Deanstreamfunctiontheory.md", "Waves,Nonlinearwavetheories.md", "Waves,Rangesofapplicability.md"]
last_ingested: "2026-05-05"
---
# Waves: Breaking waves

## Summary
This short page defines the breaking wave height criterion used by OrcaFlex to issue warnings. All regular wave theories are considered suspect for breaking or near-breaking waves. The page presents Miche's expression for breaking wave height across all depths, and notes the deep-water approximation of $0.14L$. OrcaFlex reports a warning when the specified wave height exceeds the breaking wave height.

## Key Content

All the regular wave theories are suspect for breaking or near breaking waves. In deep water the height of a breaking wave, $H_\mathrm{B}$, is commonly taken to be $0.14 L$, where $L$ is the wave length. An expression which covers all depths, due to Miche, is

\begin{equation} \nonumber
    H_\mathrm{B} = \frac{0.88}{k}\ \tanh(0.89 k d)
\end{equation}

where $k=2\pi/L$ is the local wave number as calculated by Airy wave theory and $d$ is the nominal depth. OrcaFlex reports a warning if the wave height exceeds this breaking wave height.

## Cross-References
- [[Waves,Deanstreamfunctiontheory.md|Dean stream function theory]] -- nearly-breaking waves can cause convergence problems
- [[Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] -- all regular wave theories
- [[Waves,Rangesofapplicability.md|Ranges of applicability]] -- guidance on choosing wave theories

The following pages are referenced from this source but have not yet been ingested:
- Environment,Seabeddata.htm#NominalDepth -- nominal depth
