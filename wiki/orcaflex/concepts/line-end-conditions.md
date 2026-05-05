---
title: "Line End Conditions"
product: "OrcaFlex"
type: concept
topics: ["line theory", "end conditions", "ball-joint", "rotational stiffness", "no-moment direction", "end orientation", "azimuth", "declination", "gamma", "bend stiffeners"]
source_pages:
  - "orcflex/source-summaries/Linetheory,Lineendconditions.md"
  - "orcflex/source-summaries/Linetheory,Lineendorientation.md"
related_entities:
  - "../entities/Line.md"
  - "../entities/FlexJoint.md"
  - "../entities/Stiffener.md"
  - "../entities/BendRestrictor.md"
  - "../entities/StressJoint.md"
related_concepts:
  - "line-structural-model.md"
  - "line-pressure-effects.md"
---
# Line End Conditions

## What It Is
Line end conditions define how each end of a line (end A and end B) is connected mechanically to its surroundings. Besides simple fixed, free, and anchored states, the connection can be modelled as an isotropic ball-joint with a user-specified rotational stiffness and a preferred no-moment direction. The rotational orientation of an end fitting is defined by three angles -- azimuth, declination, and gamma -- that together establish a local frame of reference $Exyz$ at the connection point.

## Why It Matters
End conditions control the bending moment and curvature transmitted into the line at its terminations -- quantities that are critical for designing end fittings like bend stiffeners, stress joints, and flex joints. If the end rotational stiffness is set incorrectly, the predicted curvature and moment at the termination will be wrong, potentially leading to unconservative design of the end fitting. The end force and its direction relative to the end fitting axes (reported as Ez angle) are the primary inputs for bend stiffener sizing. Furthermore, mis-specifying end orientation (azimuth, declination, gamma) means the reported force components and angles will be in the wrong reference frame.

## Where It Applies
End conditions are specified for every [[../entities/Line.md|Line]] object at both end A and end B, on the end connections data form. The connection type options include:
- **Fixed** -- the end node is fixed in space (position and orientation independent of any other object).
- **Anchored** -- similar to fixed but with a specific anchor convention.
- **Free** -- the end is unrestrained both in translation and rotation; no ball-joint model applies.
- **Connected to another object** (vessel, buoy, another line, etc.) -- the end follows the parent object's motion; the ball-joint model governs the rotational connection between line end and parent.
- **Flex joint, stress joint, or bend stiffener** -- specialized end connection types that may override or supplement the basic ball-joint model.

## How It Works

### The Ball-Joint Model
Except for free ends, every line end connection is modelled as an isotropic ball-joint with two defining properties:

1. **Rotational stiffness** -- A value of zero represents a perfectly free (pinned) connection allowing unrestricted rotation; a value of infinity represents a fully clamped connection preventing any relative rotation between the line end and its attachment point. Intermediate values model partial rotational restraint, as in [[../entities/FlexJoint.md|flex joints]].

2. **No-moment direction** -- A preferred direction about which the ball-joint offers zero rotational stiffness. This axis is defined by the end orientation (the $E\urm{z}$ direction). The physical interpretation is that the joint can rotate freely about any axis perpendicular to this no-moment direction, but resists rotation that bends the line axis away from it.

The inclusion of end stiffness allows OrcaFlex to calculate curvature and bending moment at the termination. For accurate results near the end, sufficiently short segments must be used in that region -- the curvature from the end spring-damper represents the bending over a half-segment length, so shorter segments capture higher curvatures more faithfully.

### End Orientation Conventions

The rotational orientation of an end fitting is defined by three angles applied sequentially to establish the $Exyz$ frame:

- $E$ is at the connection point
- $E\urm{z}$ is the axial direction of the fitting, using the "A to B" convention: *into* the line at end A, *out of* the line at end B
- $E\urm{x}$ and $E\urm{y}$ are perpendicular to $E\urm{z}$, completing the right-handed frame

The three rotation angles are applied in this order:

1. Start with $Exyz$ aligned with the local axes $Lxyz$ of the object to which the end is connected (or global axes $GXYZ$ if the end is fixed, anchored, or free).
2. Rotate by **azimuth** degrees about $E\urm{z}$.
3. Rotate by **declination** degrees about the resulting $E\urm{y}$ direction.
4. Rotate by **gamma** degrees about the final $E\urm{z}$ direction.

Positive angles rotate clockwise when looking along the positive direction of the rotation axis. Some examples for a fixed end (replace $GXYZ$ with $Lxyz$ when connected):

| (azimuth, declination, gamma) | Resulting orientation |
|-------------------------------|----------------------|
| (0, 0, 0) | $Exyz$ aligned with $GXYZ$ |
| (0, 30, 0) | $E\urm{z}$ tilted 30 degrees from $G\urm{Z}$ toward $G\urm{X}$; $E\urm{y}$ stays along $G\urm{Y}$ |
| (0, 180, 0) | $E\urm{z}$ along $-G\urm{Z}$ |
| (90, 90, 0) | $E\urm{z}$ along $G\urm{Y}$ |
| (90, 90, 90) | $E\urm{z}$ along $G\urm{Y}$; $E\urm{x}$ and $E\urm{y}$ rotated 90 degrees from previous |

Three-dimensional rotations are notoriously difficult to visualize; the 3D view can display local axes to verify the resulting orientation.

### End Direction Results

Once $Exyz$ is defined, OrcaFlex provides results for any vector $\vec{v}$ resolved in that frame (e.g., end force). The key angle results are:

- **Ez angle** -- angle between $\vec{v}$ and $E\urm{z}$. This is the primary quantity for bend stiffener design: it measures how far the end force vector deviates from the end fitting's axial direction. A large Ez angle indicates significant transverse loading at the termination.
- **Ezx angle** -- angle from $E\urm{z}$ to the projection of $\vec{v}$ onto the $E\urm{zx}$ plane (positive from $E\urm{z}$ toward $E\urm{x}$).
- **Ezy angle** -- angle from $E\urm{z}$ to the projection of $\vec{v}$ onto the $E\urm{zy}$ plane (positive from $E\urm{z}$ toward $E\urm{y}$).
- **Exy angle** -- angle between $E\urm{x}$ and the projection of $\vec{v}$ onto the $E\urm{xy}$ plane (positive from $E\urm{x}$ toward $E\urm{y}$).

These components and angles, particularly the Ez angle and end force magnitude, form the basis for designing end fittings: a [[../entities/Stiffener.md|bend stiffener]], for instance, is sized to accommodate the maximum expected end force and Ez angle over all load cases.

## Key Parameters & Tradeoffs
| Parameter | Effect | Guidance |
|-----------|--------|----------|
| Rotational stiffness | Controls moment transmission at connection | Zero = pinned; infinite = clamped; intermediate = realistic joint |
| No-moment direction | Axis about which stiffness is zero | Typically aligned with the line's preferred bending plane |
| Azimuth | Rotates the end frame about $E\urm{z}$ | Sets the in-plane orientation of declination |
| Declination | Tilts $E\urm{z}$ away from the parent object's local $z$ | Defines the departure angle from the connection |
| Gamma | Twists the end frame about its final $E\urm{z}$ | Sets the bending plane orientation at the termination |
| Segment length near end | Controls curvature resolution at termination | Shorter segments = more accurate end curvature and moment |

## Limitations & Assumptions
- The ball-joint model assumes isotropic rotational stiffness (same stiffness in all directions perpendicular to the no-moment direction). Real end fittings may have direction-dependent stiffness.
- Curvature and bending moment at the termination are calculated from a half-segment's geometry. If segments near the end are too long, the curvature will be under-resolved and the reported moment may be inaccurate.
- The sequential rotation convention (azimuth, then declination, then gamma) is fixed. Alternative rotation sequences would produce different final orientations for the same three angles.
- End force and angle results apply to the instantaneous deformed configuration, not the initial orientation. A line that bends significantly at its end will have its Ez angle and components reported in the deformed frame.

## Related
- [[../entities/Line.md]] -- the Line object whose ends are conditioned
- [[line-structural-model.md]] -- the FE structural model into which end conditions feed
- [[line-pressure-effects.md]] -- how end forces interact with pressure-derived tensions
- [[../entities/FlexJoint.md]] -- a specialized end connection with defined rotational stiffness
- [[../entities/Stiffener.md]] -- bend stiffeners that are sized using end force and Ez angle
- [[../entities/StressJoint.md]] -- stress joints at line terminations
- [[../entities/BendRestrictor.md]] -- bend restrictors that limit curvature at connections
