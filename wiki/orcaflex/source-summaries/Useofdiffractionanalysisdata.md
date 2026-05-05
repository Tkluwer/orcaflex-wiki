---
title: "Use of diffraction analysis data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Useofdiffractionanalysisdata.htm"
toc_path: "Modelling, data and results|Vessels"
source_hash: "da662237a604e116ee29a51dfd377b44473eb71f.html"
topics: ["dynamics", "diffraction", "vessel", "QTF", "double-counting", "filtering", "nonlinear", "frequency-domain", "time-domain"]
entities_referenced: ["Vessel"]
concepts_referenced: ["diffraction-analysis", "QTF", "double-counting", "load-RAO", "filtering", "heading-frames", "common-second-order-loads", "nonlinear-interaction", "time-domain", "frequency-domain"]
related_pages: ["Vesseltypes,RAOs.md", "Vesseltypes,WavedriftandsumfrequencyQTFs.md", "Timedomainfiltering.md", "Vesseltheory,Framesofreference.md", "Vesseldata,Calculationdata.md", "Vesseltheory,Wavedriftandsumfrequencyloads.md"]
last_ingested: "2026-05-05"
---
# Use of diffraction analysis data

## Summary
This page explains how diffraction analysis data is used within OrcaFlex and the fundamental tension between the linear, frequency-domain nature of diffraction analysis and OrcaFlex's fully nonlinear time domain approach. It describes the risk of "double-counting" quadratic loading when QTF data is used alongside time-domain application of diffraction loads, and presents two prevention strategies: filtering of vessel motion in the time domain, and QTF modification by subtracting common second order loads. It also covers how frequency domain analysis avoids these issues and the handling of other non-diffraction load sources that require filtering.

## Key Content

### Nature of diffraction analysis
Diffraction analysis deliberately limits interaction between how vessel loads are generated (e.g. motion of vessel or surrounding fluid) and the loads themselves. For example, waves are applied to calculate load RAO data, but the vessel hull is considered **fixed** during the calculation -- its displacement and rotation in response to applied waves is ignored. For diffraction calculation purposes, the wave height is effectively assumed to be vanishingly small.

Diffraction analysis is conducted in the **frequency domain**; inputs and outputs vary harmonically at specific frequencies. Limiting input/output interaction means vessel response to a complex input signal can be obtained using **linear** combinations of diffraction analysis results.

If further interaction effects are important, diffraction analysis can determine **QTF data**, which represent the **quadratic** part of the total nonlinear interaction between vessel loading and vessel response.

### Conflict with time domain approach
OrcaFlex typically permits **all possible interaction** between loads and response, basing calculations on the instantaneous state of the simulation. This is easier to accommodate in time domain analysis. Fully nonlinear behaviour can be modelled, including linear, quadratic, cubic, and higher order terms.

A frequently-asked question: why does vessel motion have higher-order components when only first order load RAOs are applied? The answer: motion is only strictly linear for infinitesimally-small waves. For waves of finite height, the vessel may respond to the loads: if it translates perpendicular to the wavefront, wave phasing is affected; if it yaws, the RAOs themselves (obtained by interpolation) may change. Either can give rise to second order and higher effects.

### Double-counting
When diffraction analysis data are used in OrcaFlex, two approaches conflict:
- Diffraction analysis says wave height is so small that loads are tiny and the vessel does not move.
- Time domain method, using full wave height, continually updates loads as the vessel moves in response to those same loads.

The greatest risk is that **quadratic loading on a vessel is applied twice**: once by use of QTF data, and once by applying linear diffraction analysis loads using the instantaneous state of the system. This is referred to as **double-counting** part of the loading defined by QTF data.

### Prevention using filtering
OrcaFlex can follow diffraction analysis's example and limit interaction between vessel loading and response:

1. Rotation of applied load components out of the horizontal plane is ignored by using **heading frames** when appropriate.
2. The vessel motion is **filtered** to remove the instantaneous wave frequency response, and that filtered motion is used as input when updating diffraction analysis loads.

When OrcaFlex applies diffraction loads using these filtered responses, only the provided QTF data contributes any nonlinear load from diffraction effects. Filtering frequency content of instantaneous response is difficult in the time domain, and perfect separation of loading and response is not possible. Review the filter performance graphs for more detail.

### Prevention using QTF modification
OrcaFlex can instead prevent double-counting by filtering the diffraction analysis results, instead of the time domain behaviour. **Perfect filtering can be achieved** in diffraction analysis because it is conducted in the frequency domain. The filtering is implemented by simply **subtracting common second order loads** from the input QTF data.

Common second order loads are those which arise from more than one source ("common" meaning shared): they appear as part of the time domain analysis when linear diffraction analysis loads are applied using the instantaneous state of the system, and also contribute to the QTF data calculated in diffraction analysis.

With this subtraction of common terms from the original QTF data, OrcaFlex can apply diffraction data using the instantaneous state of the system **without incorrectly duplicating the higher-order effects**. Common nonlinear effects that were previously truncated to the quadratic term in the QTF data are now fully represented during a simulation.

### Frequency domain considerations
Frequency domain analysis does **not** generate nonlinear interaction between loading and response, so there is no danger of double-counting quadratic loading from diffraction effects. Filtering of response is also unnecessary in frequency domain analysis. However, there is still a choice of whether diffraction loads should be applied using heading frames or frames which may rotate out of the horizontal plane.

If heading frames are not used, vessel loads will initially be rotated away from the horizontal plane by vessel static heel and trim. Mean loads will then make a further dynamic contribution because they will follow vessel roll and pitch. Because vessel rotations out of the water plane are typically small, the choice of frames will usually make little difference to frequency domain analysis.

### Other load sources
Not all vessel loads are based on diffraction analysis. For these additional loads, a corresponding frequency domain model is not available, so OrcaFlex must **filter** the vessel response in the time domain to provide appropriate input for:

1. **Other damping**: uses vessel primary velocity (wave frequency, low frequency, or total, as specified) relative to earth as input. Loads applied using either primary low frequency heading or diffraction axes, as specified.
2. **Current and wind loads**: use the low frequency part of vessel velocity relative to current as input.
3. **Manoeuvring load**: uses the low frequency part of vessel velocity relative to current as input.
4. **Wave drift damping**: uses the low frequency part of vessel velocity relative to current as input.

## Cross-References
- [[Vesseltypes,RAOs.md|Vessel types: RAOs]] -- load RAO data and interpolation
- [[Vesseltypes,WavedriftandsumfrequencyQTFs.md|Vessel types: QTF data]] -- QTF data for wave drift and sum frequency
- [[Timedomainfiltering.md|Time domain filtering]] -- filter performance graphs and filtering details
- [[Vesseltheory,Framesofreference.md|Vessel theory: Frames of reference]] -- heading frames, primary low frequency heading, diffraction axes
- [[Vesseldata,Calculationdata.md|Vessel data: Calculation data]] -- primary motion filtering
- [[Vesseltheory,Wavedriftandsumfrequencyloads.md|Vessel theory: Wave drift and sum frequency loads]] -- common second order loads, QTF modification, wave drift damping
- [[Vesseltypes,Otherdamping.md|Vessel types: Other damping]] -- other damping specification
- [[Vesseltypes,Currentandwindloads.md|Vessel types: Current and wind loads]] -- current and wind load specification
- [[Vesseltheory,Manoeuvringload.md|Vessel theory: Manoeuvring load]] -- manoeuvring load theory
