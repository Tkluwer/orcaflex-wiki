---
title: "Time domain models"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Timedomainmodels.htm"
toc_path: "VIV analysis|Time domain models"
source_hash: "36c0ccda64e4171b46c28233e5dee9d7ee88bca3.html"
topics: ["VIV", "time-domain", "wake-oscillator", "vortex-tracking", "time-step", "filtering", "drag-amplification", "vortex-force"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "wake-oscillator", "vortex-tracking", "Strouhal-period", "outer-time-step", "filter-period", "VIV-directions", "vortex-force", "inline-drag-amplification", "Morison-drag"]
related_pages: ["Wakeoscillatormodels.md", "Vortextrackingmodels.md", "Vortextracking(1)model.md", "Vortextracking(2)model.md", "Milanwakeoscillatormodel.md", "Dynamicanalysis,Ramping.md", "Timedomainfiltering.md", "Morison'sequation.md"]
last_ingested: "2026-05-05"
---
# Time domain models

## Summary
This page provides common documentation for OrcaFlex's four time domain VIV models (two wake oscillator, two vortex tracking). It covers the critical outer time step guidance relative to the Strouhal period (different for each model type), the filter period used to separate mean motion from VIV motion, and per-section data including VIV diameter, enable/disable control, inline drag amplification factor, and vortex force factors. It also describes the sea surface/seabed handling (reset on emersion/contact) and the VIV direction conventions (axial, transverse, inline).

## Key Content

### VIV model types
There are four time domain VIV models:
- Two **wake oscillator models**
- Two **vortex tracking models**

In all time domain models, the vortex force applied in the static analysis is the standard **Morison drag force**. Then, during the build-up period of the simulation, the ramping function is used to smoothly change to the vortex force given by the VIV model.

> **Note:** This ramping is only applied for the components of vortex force which are calculated by the VIV model. For example, the wake oscillator models only provide transverse vortex force. So, for the wake oscillators, the ramping is done for the transverse component of force, but the inline component is calculated using the standard Morison drag formulation.

### Outer time step
For all time domain VIV models, it is important that the model-wide **outer time step** is small compared with the **Strouhal period**. The Strouhal period $T_s$ is defined as $T_s = d_n/(St\,v_n)$, where $d_n$ is line diameter, $St$ is Strouhal number, and $v_n$ is the normal component of relative flow velocity.

With a Strouhal number of 0.2, the Strouhal period is $5\,d_n/v_n$.

#### Wake oscillator models
Wake oscillator calculations are done every outer time step. Experience suggests integration loses accuracy if this time step is greater than about **1/200th** of the Strouhal period. At simulation start, OrcaFlex checks and warns if the outer time step exceeds this limit at any node on lines using a wake oscillator. This check is against the Strouhal period for the flow velocity in the static analysis, so it does not account for changes during simulation.

#### Vortex tracking (1) model
The outer time step determines how often fluid forces on the line are updated. The vortex tracking (1) model performs its calculations using its own **variable time step**. Since these calculations are typically much more time-consuming than all other model calculations, the outer time step does not usually affect simulation speed much. It is recommended to set the outer time step to a very small value, preferably a lot less than the vortex tracking time step, giving the line a chance to react quickly to changes in fluid force.

#### Vortex tracking (2) model
The time step used by the vortex tracking (2) model is the same as the outer time step. It should be small enough to discretise the VIV sufficiently finely, but too small means many vortices must be tracked, significantly slowing the model. Based on experience, the recommendation is an outer time step of around **1/100th to 1/200th** of the Strouhal period.

> **Note:** The automated recommended time step feature implements the above recommendation for wake oscillator models but **not** for vortex tracking models.

### Filter period
OrcaFlex uses a digital filter, with this filter cut-off period, to **separate the mean motion of the node from the VIV motion**. This is required by the wake oscillator models to avoid VIV motion feeding back into the velocity used in the wake oscillator model: the filter selects only the non-VIV motion of the node to contribute to VIV.

In detail, the node velocity vector is filtered:

1. For wake oscillator models: the normal component of the non-VIV relative velocity is the velocity input to the wake oscillator model.
2. For all time domain models: the **inline** and **transverse** directions are based on the non-VIV relative velocity vector.
3. The node position vector is also filtered; the resulting non-VIV position is used in calculating the **transverse VIV offset**.
4. For the Milan wake oscillator only: this non-VIV position is used for the **node mean position**.

In VIV analysis, the filter **attenuates motion whose period is below the filter period**:
- A filter period of **zero** gives an all-pass filter -- undesirable, as it allows VIV motion to feed back.
- A filter period of **infinity** gives a no-pass filter, filtering out all oscillatory motion, leaving only non-zero starting velocity.

The filter cutoff is not very sharp, so the filter period should be set to be:
- Significantly **above** the period of any expected VIV (preferably by a factor of 10 or more).
- Significantly **below** the period of any line motion you want to contribute to VIV (again by a factor of 10 or more).

For simple cases (VIV excited only by fluid flow), the filter period can be set to a large value at least 10 times the expected VIV period. For cases with line motion contributing to VIV, it may be harder to achieve these factors; compromise by setting the filter period about half way between the two periods.

> **Warning:** With the **Milan wake oscillator**, if you set the filter period to infinity or a very high value, then the node mean position used by the wake oscillator will remain at the node's starting position found by the static analysis. In that case it is important that the line uses **full statics**, since otherwise that starting position might not be a sensible mean position for the Milan wake oscillator model to use.

### Data for each section

#### VIV Diameter
Specifies the diameter used by the VIV model, with separate values for each section. Used for all nodes in a section; at section intersections, the following section's value is used. Can be set to '~' meaning *same as the section normal drag diameter*.

#### VIV enabled
Controls which sections the VIV model is applied to. A time domain VIV model analyses a single point on the line, so OrcaFlex creates one instance for each node in each enabled section.

Use this to disable VIV modelling in regions where VIV excitation is not significant, for instance:
1. If the normal component of flow velocity is not significant, or the incidence angle is near tangential.
2. If there are VIV suppression devices (e.g. strakes, fairings) and you believe they will be effective.

The vortex tracking model is computationally intensive, so disabling VIV where possible can significantly speed up simulation.

#### Inline drag amplification factor
Only available for **wake oscillator models**. The inline component of drag is multiplied by this value. The data can be specified as a **variable data item** which varies with **transverse A/D** (amplitude of transverse oscillation divided by VIV diameter).

Not available for vortex tracking models since they already include the effect of inline drag amplification.

#### Vortex force factors
Allow scaling of the **inline and transverse** components of the vortex force. Set both to 1 to use the force predicted by the VIV model without adjustment.

If VIV suppression devices (e.g. strakes, fairings, shrouds) are fitted, you could allow for their VIV-reduction effect by setting the transverse force factor to less than 1. The device is also likely to affect inline drag force, so adjust the inline force factor accordingly. See Barltrop and Adams (1991) page 372.

The **inline force factor is not available for wake oscillator models** -- use the inline drag amplification factor instead.

> **Note:** The transverse force generated by the **Milan wake oscillator** model is not the whole transverse force; the Milan model requires the transverse component of standard drag force to be added to give the total transverse force. The transverse vortex force factor is only applied to the force generated by the model, not to the transverse component of the standard drag force.

### Sea surface and seabed
The time domain VIV models make no allowance for surface-piercing or seabed contact effects. OrcaFlex handles these as follows:

1. If a node comes completely out of the water, or comes into contact with the seabed, the time domain wake model is **reset**. For wake oscillator models, the wake degree of freedom is reset to zero; for vortex tracking, all existing vortices are removed. If the node later comes back into the water or breaks seabed contact, the model starts again from reset.
2. If the node is **partially submerged** (the line length represented by the node is surface-piercing), the time domain wake model continues to run but the forces it applies are scaled by the node's **proportion wet**.

### VIV directions
For the time domain VIV models, OrcaFlex calculates the following directions:

1. **Axial**: the local tangential direction, given by the node's local z-direction.
2. **Transverse**: normal to the axial direction and normal to the non-VIV relative velocity vector.
3. **Inline**: normal to the axial and transverse directions, therefore normal to the line axis and in the plane defined by that axis and the relative flow direction. It is the direction of the normal component of the drag force (assuming $C_{Dx} = C_{Dy}$).

These directions are used for three purposes:
1. The velocity input to wake oscillator models is the inline component of the non-VIV relative velocity.
2. The transverse displacement input into the Milan wake oscillator model is the transverse component of the node position relative to its non-VIV node position.
3. The inline and transverse components of the **vortex force** are available as results.

## Cross-References
- [[Wakeoscillatormodels.md|Wake oscillator models]] -- the two wake oscillator VIV models
- [[Vortextrackingmodels.md|Vortex tracking models]] -- the two vortex tracking VIV models
- [[Vortextracking(1)model.md|Vortex tracking (1) model]] -- variable time step details
- [[Vortextracking(2)model.md|Vortex tracking (2) model]] -- shared outer time step
- [[Milanwakeoscillatormodel.md|Milan wake oscillator model]] -- node mean position, transverse force handling
- [[Dynamicanalysis,Ramping.md|Ramping]] -- build-up ramping function used for VIV handover
- [[Timedomainfiltering.md|Time domain filtering]] -- digital filter details
- [[Morison'sequation.md|Morison's equation]] -- standard Morison drag force
- [[Dynamicanalysis.md|Dynamic analysis]] -- build-up period context
- [[Generaldata,Explicitintegration.md|General data: Explicit integration]] -- outer time step, recommended time step
- [[Linetypes,Dragliftdata.md|Line types: Drag/Lift data]] -- normal drag diameter
- [[Linedata,Statics.md|Line data: Statics]] -- full statics recommendation
- [[Variabledata.md|Variable data]] -- for inline drag amplification factor as variable
- [[Lineresults,Positions.md|Line results: Positions]] -- transverse VIV offset, transverse A/D
- [[Lineresults,Forces.md|Line results: Forces]] -- VIV vortex force results
- [[Linetheory,Linelocalorientation.md|Line theory: Local orientation]] -- node local z-direction
- [[Linetheory,Interactionwiththeseasurface.md|Line theory: Sea surface interaction]] -- proportion wet
- [[Generaldata,Statics.md|General data: Statics]] -- starting velocity
