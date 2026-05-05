---
title: "Vortex tracking (1) model"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vortextracking(1)model.htm"
toc_path: "VIV analysis|Time domain models|Vortex tracking models"
source_hash: "ae70b94a496a99393ffa0c303e9ec4b7bf9f322a.html"
topics: ["VIV", "vortex-tracking", "time-domain", "Sarpkaya-Shoaff", "boundary-layer", "vortex-sheet", "coalescing", "entrainment"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "vortex-tracking", "vortex-tracking-1", "Sarpkaya-Shoaff-model", "boundary-layer", "vortex-sheet", "sheet-detachment", "coalesced-sheet", "wake-line", "entrainment", "variable-time-step", "Strouhal-period"]
related_pages: ["Vortextrackingmodels.md", "Vortextracking(2)model.md", "Vortextrackingmodels,Dataandresults.md", "Timedomainmodels.md", "VIVdrawing.md"]
last_ingested: "2026-05-05"
---
# Vortex tracking (1) model

## Summary
This page describes the vortex tracking (1) model, OrcaFlex's implementation and development of the vortex tracking model originally developed by Sarpkaya and Shoaff. It is the more detailed of the two vortex tracking models, using a variable time step (1/50th of the instantaneous Strouhal period) and featuring sophisticated sheet management: detection of sheet detachment, re-discretisation of sheets at equally spaced arc lengths, and entrainment of vortices into attached sheets of opposite sign. The page explains the sheet detachment and coalescing mechanism in detail, where two attached sheets and the most recently detached sheet are modelled in detail, while older detached sheets are coalesced to single vortex points, with vorticity eventually transferred to a nearby coalesced sheet of opposite sign. The wake line concept and entrainment process are also described, supported by a diagram.

## Key Content

The vortex tracking (1) model is OrcaFlex's implementation and development of the vortex tracking model originally developed by Sarpkaya and Shoaff. It shares many common features with the vortex tracking (2) model, and differs in the following ways:

1. It uses a variable time step, $\Delta t = 0.2\, r/v$ where $r$ is the radius of the line and $v$ the fluid velocity relative to the node. Assuming a Strouhal number of 0.2, this value is 1/50th of the (instantaneous) Strouhal period.
2. Vortices shed from the same side of the disc are grouped to represent the vortex sheets coming off that side. The model tries to detect a suitable point in the cycle at which to break the attached sheet away from the disc and start a new attached sheet.
3. At each time step each sheet is re-discretised in a way that keeps the vortices at equally spaced arc lengths along the sheet.
4. At each time step the model searches for vortices from detached sheets that have moved in between the two attached sheets. Any such vortices are entrained into the attached sheet of opposite sign to its vorticity.

### Sheet Detachment and Coalescing
At any given time there are usually two vortex sheets being fed from the disc -- one from each side. These are called the attached sheets.

As the flow progresses, an attached sheet can become detached and a new attached sheet then starts forming on that side. Typically this happens first on one side of the disc, then on the other, etc., and this alternating behaviour tends to be synchronised with the oscillatory nature of the lift force.

In reality the vortex sheets form, become detached and flow downstream *ad infinitum*, with their effect decreasing as they move further away from the disc. OrcaFlex, of course, has to limit the number of vortices it keeps track of. In model 1 this is done as follows:

1. The two attached sheets and the one most recently detached sheet are modelled in detail, i.e. as linked sequences of discrete vortex points.
2. Older detached sheets (providing they are not still close to the disc) are simplified by 'coalescing' them to single vortex points. In other words whenever a sheet becomes detached the previous detached sheet is usually replaced by a single vortex point whose strength is the total vorticity in the sheet and whose position is the centroid of the vorticity in that sheet. The sheet is then referred to as a coalesced sheet.
3. When a coalesced sheet gets beyond a certain distance from the disc, its effect is assumed to have decayed to the point where it is no longer significant and so it can be removed from the model. OrcaFlex does this by transferring its vorticity to the nearest coalesced sheet of the opposite sign. Doing the removal in this way has the advantage that the total vorticity present is preserved, and so vorticity is only being moved a small distance, rather than being destroyed.

To summarise, the wake is represented by:

1. Detailed modelling of two attached vortex sheets and (usually) one detached vortex sheet, plus single-vortex modelling of a number of coalesced sheets -- illustrated in the source with a diagram, where the two attached (one green, one red) sheets and the most recent detached sheet (red) can be seen as vortex lines.
2. Single-vortex point modelling of the earlier detached sheets, now coalesced -- shown in the drawing (and OrcaFlex 3D view) as circles.

### Wake Line and Entrainment
In practice the tail end of the detached sheet trails into the spiral part of the preceding attached sheet. This can lead to very contorted situations and to modelling problems if vortex points come very close to each other. This is handled in model 1 as follows.

OrcaFlex calculates the tangent line between the two attached sheets. This line, called the *wake line*, is the dashed line in the drawing (referenced in the source).

The region bounded by this wake line, the two attached sheets and the disc itself is called the wake region. Vortex points in the detached sheet that trail into the wake region can then be absorbed into the attached sheet of the opposite sign. This process is referred to as *entrainment*.

## Cross-References
- [[Vortextrackingmodels.md|Vortex tracking models]] -- parent topic; common features of both models
- [[Vortextracking(2)model.md|Vortex tracking (2) model]] -- the simplified variant
- [[Vortextrackingmodels,Dataandresults.md|Vortex tracking models: Data and results]] -- model parameters and decay constants
- [[Timedomainmodels.md|Time domain models]] -- Strouhal period definition
- [[VIVdrawing.md|VIV drawing]] -- how wake elements are drawn on the 3D view
