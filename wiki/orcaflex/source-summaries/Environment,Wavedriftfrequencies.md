---
title: "Environment: Wave drift frequencies"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Environment,Wavedriftfrequencies.htm"
toc_path: "Modelling, data and results|Environment"
source_hash: "8bbb3a9927df57bb8ebc1fe9c0fcabb104627aab.html"
topics: [environment, wave drift frequencies, frequency domain analysis, frequency discretisation, arithmetic progression, geometric progression]
entities_referenced: ["Environment"]
concepts_referenced: ["wave drift frequencies", "frequency domain analysis", "frequency discretisation method", "arithmetic progression", "geometric progression", "solution frequencies", "low frequency analysis"]
related_pages: ["Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Environment: Wave drift frequencies

## Summary
This page documents the wave drift frequency data used in OrcaFlex for frequency domain analysis at low frequency solution frequencies. It covers the two frequency discretisation methods (arithmetic and geometric progression), the controlling parameters (number, min, max, and interval or ratio), and practical guidance on sensitivity studies to ensure sufficient frequency resolution to capture system resonance peaks.

## Key Content

These data define the wave drift frequencies at which OrcaFlex will solve, when conducting frequency domain analysis at low frequency solution frequencies.

The **frequency discretisation method** determines the way in which the wave drift frequencies are chosen. The options are:

1. **Arithmetic progression**: the wave drift frequencies are *equally-spaced* in frequency, with a constant interval.
2. **Geometric progression**: the *ratio* of successive wave drift frequencies is constant.

The wave drift frequencies are then fully-determined by the **number** required, the **min** and **max** frequencies which limit them, and the frequency **interval** or **ratio** as appropriate.

> **Note:** Increasing the number of wave drift frequencies can have a significant impact on the calculation time. However it is important to have a sufficient number and range of wave drift frequencies to capture and resolve system resonance peaks; we recommend that you perform sensitivity studies to confirm the accuracy of your results.

The **view frequencies** button gives details of the chosen wave drift frequencies.

## Cross-References
- [[Wavetheory.md|Wave theory]] -- frequency spectrum discretisation

The following pages are referenced from this source but have not yet been ingested:
- Generaldata,Frequencydomain.htm (frequency domain solution frequencies)
