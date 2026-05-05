---
title: "Vessel Frames of Reference"
product: "OrcaFlex"
type: concept
topics: [vessel theory, frames of reference, vessel axes, primary frame, diffraction frame, heading frames, filtered frames, low frequency, load frame, calculation mode]
source_pages:
  - "../source-summaries/Vesseltheory,Framesofreference.md"
  - "../source-summaries/Vesseltheory,Wavedriftandsumfrequencyloads.md"
related_entities:
  - "../entities/Vessel.md"
  - "../entities/VesselType.md"
related_concepts:
  - "vessel-RAOs.md"
  - "vessel-impulse-response.md"
  - "wave-drift-sum-frequency.md"
---
# Vessel Frames of Reference

## What It Is

OrcaFlex uses multiple coordinate frames to define and apply vessel loads. Each frame serves a distinct purpose: some are fixed to the vessel geometry, some track its instantaneous motion, some are filtered to isolate low-frequency content, and some remain aligned with the still-water surface. Because vessels support more loading models than any other OrcaFlex object, they require more frames than any other object type. Understanding which frame applies to which data is essential for diagnosing unexpected vessel behaviour.

The six key frames are:

| Frame | Purpose |
|-------|---------|
| **Vessel frame** | Fixed to vessel geometry; defines connection points |
| **Primary frame** | Tracks vessel instantaneous position and orientation using primary motion only |
| **Diffraction frame** | The frame in which diffraction data (RAOs, stiffness, added mass, damping) are applied |
| **Heading frames** | Like primary frame but kept horizontal (aligned to still water surface) |
| **Primary low frequency (PLF) frame** | Tracks only the low-frequency component of primary motion |
| **Primary low frequency heading (PLFH) frame** | Like PLF frame but with roll and pitch suppressed; always vertical $z$-axis |

## Why It Matters

The choice of frame for applying a load is not merely a bookkeeping detail -- it can introduce nonlinear effects in time-domain simulations or additional linear dynamic contributions from mean loads in frequency-domain analysis. A buoyancy force expressed in a horizontal frame is simply a vertical vector; the same force expressed in a frame that tilts with the vessel couples roll and pitch motion into horizontal force components. Similarly, diffraction analysis data (RAOs, QTFs) are derived from potential theory solved in a frame aligned to the still-water surface. Applying those data in a frame that rotates away from horizontal generates spurious second-order contributions that must be accounted for (via QTF modification) or avoided (via filtering).

The OrcaFlex **calculation mode** data item controls which frames are used and therefore whether the analysis relies on QTF modification or filtering to handle these effects.

## Where It Applies

All vessels use some subset of these frames regardless of analysis type. The frames are particularly important when:

- Diffraction-based loading is used (RAOs, QTFs, stiffness, added mass, damping).
- Wave drift and sum frequency loads are included.
- The vessel undergoes large roll/pitch motions where the distinction between tilted and horizontal frames matters.
- Low-frequency and wave-frequency motions must be separated for correct load application.

Vessels using only current/wind drag loads and constant added mass are less sensitive to frame choice but still use the primary frame and vessel frame for position and connection geometry.

## How It Works

### Vessel Frame $(V\mathbf{x}, V\mathbf{y}, V\mathbf{z})$

The vessel frame is fixed to the vessel geometry. $V$ is the **vessel origin**, an arbitrary point chosen when the vessel type is defined. All vessel type data (or their reference origins) refer to this origin. $V\mathbf{x}$, $V\mathbf{y}$, and $V\mathbf{z}$ are the surge, sway, and heave axes respectively. Connection points for lines, risers, or other objects are defined relative to these axes and move with them as the vessel translates and rotates. If the vessel type has symmetry, the vessel origin must lie on the plane(s) of symmetry.

### Primary Frame

The primary frame tracks the vessel's instantaneous motion using **only vessel primary motion** -- superimposed motion is excluded. It is the starting point from which all other frames are derived. The primary frame can contain both wave-frequency and low-frequency content depending on the primary motion specification.

### Diffraction Frame

Diffraction analysis solves the potential-flow problem with the vessel hull positioned relative to the still-water surface. In OrcaFlex, the **diffraction frame** has a constant rotational offset from the primary frame such that the diffraction frame $z$-axis is perpendicular to the still-water surface when the vessel primary frame is in its datum orientation. This constant rotation corresponds to the vessel datum heel and trim angles. When datum heel and trim are both zero, the diffraction and primary frames coincide.

Stiffness, added mass, and damping loads are applied in the diffraction frame. The hydrostatic stiffness load arises when the diffraction frame reference origin displaces from its datum position, generating buoyancy forces proportional to the stiffness matrix.

### Heading Frames

A heading frame is any vessel frame aligned to the still-water surface -- i.e. its $x$-$y$ plane is horizontal. Heading frames can still change heading (yaw) by rotating about the global vertical axis. They are used when loads are most naturally expressed in a horizontal frame, or when the filtering calculation mode avoids QTF modification.

### Primary Low Frequency (PLF) Frame

The PLF frame tracks only the **low frequency part** of the filtered primary motion. It is affected by the "primary motion is treated as" data item. This frame is used for applying loads that should respond only to slow vessel drift, not to wave-frequency oscillation.

### Primary Low Frequency Heading (PLFH) Frame

The PLFH frame extends the PLF concept: it inherits the low-frequency translation and yaw, but **roll and pitch are suppressed**. Its $z$-axis is always vertically upward. This frame is used where a heading frame is needed but only the low-frequency vessel position is relevant -- for example, in certain configurations of the wave drift load calculation.

### Load Frame and Calculation Mode

The **calculation mode** data item governs which frames are used for diffraction loads:

1. **Filtering**: Diffraction loads (stiffness, added mass, damping, RAO-based loads) are applied using heading frames, and filtered heading frames when appropriate. Hydrostatic stiffness always uses a heading frame. This avoids generating common second order loads, so QTFs require no modification.

2. **QTF modification**: Diffraction loads are generally applied using unfiltered frames that may rotate away from horizontal. A heading frame is still used for hydrostatic stiffness. The tilting-frame application of first-order loads generates spurious second-order contributions, which are removed by modifying the input QTF data before simulation (see the common second order loads discussion in the wave drift concept page).

## Key Parameters & Tradeoffs

**Calculation mode**: Filtering is simpler (no QTF modification needed) but applies diffraction loads in a more linearised manner. QTF modification preserves the full nonlinearity of first-order load application in the time domain but requires displacement RAOs and careful QTF preprocessing.

**Datum heel and trim**: Non-zero datum angles create an offset between the primary and diffraction frames. The roll/pitch angles fed to hydrostatic stiffness can be computed by either the **orientation** method (decompose the orientation matrix between diffraction and primary frames) or the **subtraction** method (subtract datum angles from primary frame Euler angles). For significant non-zero datum trim, Orcina recommends the orientation method as more rigorous.

**Primary motion filtering**: The separation of low-frequency and wave-frequency motion (which feeds the PLF and PLFH frames) depends on the time-domain filtering settings and the "primary motion is treated as" specification.

## Limitations & Assumptions

- The vessel origin is arbitrary. If chosen inconsistently with the vessel type symmetry, or if the RAO origin/phase origin are not correctly related to it, all load calculations are affected.
- The diffraction frame assumes small angular offsets from the datum orientation, consistent with the linearised stiffness formulation.
- The PLF and PLFH frames depend on the quality of the time-domain filtering. Aggressive filtering can distort the low-frequency signal.
- In QTF modification mode, the subtraction of common second order loads requires displacement RAO data. Without it, no correction is applied, and second-order contributions are double-counted.
- The heading frame approximation (treating the $x$-$y$ plane as always horizontal) is only valid for vessels with moderate roll and pitch angles. At large angles the distinction between a tilted frame and a truly horizontal frame becomes significant.

## Related

- [[../entities/Vessel.md]] -- the vessel object, which carries all the reference frames defined above
- [[../entities/VesselType.md]] -- the vessel type that defines the vessel origin, axes directions, and datum heel/trim
- [[vessel-RAOs.md]] -- RAO data are referenced to the diffraction frame and RAO origin
- [[vessel-impulse-response.md]] -- added mass and damping loads are applied at their reference origin in the diffraction frame
- [[wave-drift-sum-frequency.md]] -- QTF loads depend on the choice between heading and unfiltered frames (filtering vs. QTF modification)
