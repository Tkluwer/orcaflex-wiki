---
title: "VIV analysis"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/VIVanalysis.htm"
toc_path: "VIV analysis"
source_hash: "d57e7c46c6e8a961409ea064696d23ef2ce88a39.html"
topics: ["VIV", "frequency-domain", "time-domain", "wake-oscillator", "vortex-tracking", "SHEAR7", "VIVA"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "VIV-analysis", "frequency-domain-model", "time-domain-model", "wake-oscillator", "vortex-tracking", "SHEAR7", "VIVA", "statics-VIV", "dynamics-VIV"]
related_pages: ["SHEAR7.md", "VIVA.md", "Wakeoscillatormodels.md", "Vortextrackingmodels.md", "Linedata.md", "Milanwakeoscillatormodel.md", "IwanandBlevinswakeoscillatormodel.md", "Vortextracking(1)model.md", "Vortextracking(2)model.md"]
last_ingested: "2026-05-05"
---
# VIV analysis

## Summary
This page is the top-level landing page for VIV (Vortex Induced Vibration) analysis in OrcaFlex. It provides an overview of all available VIV modelling options, dividing them into frequency domain models (SHEAR7 and VIVA, which require separate licensing) and time domain models (two wake oscillator models and two vortex tracking models, which are built into OrcaFlex). The page explains that users choose which VIV model to use on the VIV page of the line data form, with separate choices for static analysis (frequency domain models only) and dynamic analysis (time domain models only). A separate user guide for the time domain VIV models is referenced.

## Key Content

OrcaFlex offers a variety of modelling options for the analysis of vortex induced vibration (VIV) of lines, including both frequency domain and time domain approaches. The VIV modelling features have been developed in co-operation with academics in the UK and USA.

A separate user guide for the time domain VIV models is available (time domain VIV models.pdf).

### Available VIV Models
OrcaFlex provides facilities for using the following different VIV models:

1. **SHEAR7**. OrcaFlex provides facilities for exporting SHEAR7 data and modes files based on an OrcaFlex model. SHEAR7 can be run separately using these files as input, or called directly from OrcaFlex.

2. **VIVA**. OrcaFlex can create VIVA data and modes files based on an OrcaFlex model. Again, VIVA can be run separately with these files as input, or executed directly from OrcaFlex.

3. Two **wake oscillator models**: the Milan model and the Iwan and Blevins model.

4. Two **vortex tracking models**.

Of all these models, SHEAR7 and VIVA are the two main programs in current use in the industry. Neither is an Orcina program: they are completely independent, written and distributed by other companies, so to use them you must purchase and install them on your machine. They are both frequency domain models, so they only analyse steady state conditions.

The other models are built into OrcaFlex so no further software is needed. They are all time domain models, and so are not limited to steady state conditions.

### Using VIV Models
You choose which VIV model to use (if any) on the VIV page on the line data form. There are separate choices for the static and dynamic analyses: the frequency domain models are only applicable to statics, and the time domain models only to dynamics.

## Cross-References
- [[SHEAR7.md|SHEAR7]] -- frequency domain VIV model by MIT/AMOG
- [[VIVA.md|VIVA]] -- frequency domain VIV model by MIT/JD Marine
- [[Wakeoscillatormodels.md|Wake oscillator models]] -- time domain heuristic VIV models
- [[Vortextrackingmodels.md|Vortex tracking models]] -- time domain CFD-based VIV models
- [[Milanwakeoscillatormodel.md|Milan wake oscillator model]] -- one of the two wake oscillator models
- [[IwanandBlevinswakeoscillatormodel.md|Iwan and Blevins wake oscillator model]] -- the other wake oscillator model
- [[Vortextracking(1)model.md|Vortex tracking (1) model]] -- the more detailed vortex tracking model
- [[Vortextracking(2)model.md|Vortex tracking (2) model]] -- the simplified vortex tracking model
- [[Linedata.md|Line data]] -- where VIV model is selected
