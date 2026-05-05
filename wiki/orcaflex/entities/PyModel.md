---
title: "P-y Model"
product: "OrcaFlex"
type: entity
category: "object"
topics: [P-y model, soil resistance, lateral deflection, API RP 2A, soft clay, sand, pile-soil interaction, buried pipeline, load-deflection curves]
source_pages:
  - "P-ymodels,Data.md"
  - "P-ymodels,Modellingdetails.md"
related_entities:
  - "LineType.md"
  - "Line.md"
related_concepts:
  - "buried-lines.md"
---
# P-y Model

## Overview

A P-y model is an OrcaFlex object that defines the nonlinear relationship between the lateral deflection $y$ of a cylindrical pile or pipeline embedded in soil and the corresponding soil resistance $p$ per unit length. It provides a way to model the horizontal soil reaction for near-vertical lines that extend beneath the seabed -- capturing the complex soil-structure interaction that governs lateral capacity for conductors, piles, and buried pipelines.

OrcaFlex offers three model types: two based on the API RP 2A (2000) standard for offshore piles (soft clay and sand formulations), and one fully user-defined tabular format. Different model types, or the same type with different parameters, can be specified at different depth ranges beneath the seabed, allowing depth-varying soil stratigraphy.

## Purpose and Typical Use

Use P-y models when modelling:

- **Conductors and piles** driven into the seabed, where lateral soil resistance is the dominant restraint
- **Near-vertical riser base sections** that penetrate the seabed and are subject to lateral loading
- **Buried pipeline sections** where lateral soil resistance must be captured alongside vertical cover resistance
- **Wellhead conductors** subject to vessel offsets or thermal expansion

P-y models are associated with individual [[Line.md|lines]]. A line using a P-y model does not need to be perfectly vertical -- OrcaFlex applies the model at each sub-surface node based on its nominal depth and lateral displacement.

## Key Properties

### General Data

| Name | Type | Description |
|------|------|-------------|
| **Name** | String | Identifier used to refer to the P-y model |
| **Depth Below Seabed** | Range | The depth interval over which each set of P-y curve data applies. Data are treated as constant over this range, though the API RP 2A formulations produce depth-varying curves from constant input parameters. |
| **Model Type** | Enum | One of: API RP 2A Soft Clay, API RP 2A Sand, or P-y Table |

### API RP 2A Soft Clay Parameters

| Name | Symbol | Description |
|------|--------|-------------|
| Effective Unit Soil Density | $\gamma$ | Saturated soil density minus seawater density |
| Undrained Shear Strength | $c$ | Soil undrained shear strength at the given depth |
| $J$ | $J$ | Dimensionless empirical constant (typically 0.25--0.50) |
| $\epsilon_c$ | $\epsilon_c$ | Strain at 50% of maximum stress, as a percentage |

### API RP 2A Sand Parameters

| Name | Symbol | Description |
|------|--------|-------------|
| Effective Unit Soil Density | $\gamma$ | Saturated soil density minus seawater density |
| $C_1$, $C_2$, $C_3$ | $C_1$, $C_2$, $C_3$ | Empirical coefficients from API RP 2A |
| $k$ | $k$ | Subgrade reaction modulus |

### P-y Table Parameters

| Name | Description |
|------|-------------|
| Deflection | Array of lateral deflection values $y$ (must include zero, in increasing order) |
| Resistance | Array of corresponding soil resistance values $p$ |

## Modelling Details

### Nominal Position and Deflection

Before the statics calculation, each node on a line with an associated P-y model is assigned a **nominal position** $\vec{q}_0$:

1. The bottom-end node's nominal position is its position in the reset state.
2. All other nodes lie on a straight line through the bottom node in the direction of the bottom node's end orientation.
3. Adjacent nominal positions are separated by the corresponding line segment length.

The nominal depth of each node determines which set of P-y curve data applies. The lateral deflection $y$ is the horizontal component of the difference between instantaneous position $\vec{q}$ and nominal position $\vec{q}_0$: if $\vec{q} - \vec{q}_0 = \vec{d} = (d_x, d_y, d_z)$, then $y = (d_x^2 + d_y^2)^{1/2}$.

### Resistance Force

The soil resistance $p$ is looked up from the P-y curve using deflection $y$. The resistive force magnitude applied at the node is $p\,d\,l$, where $d$ is the node's outer contact diameter and $l$ is its associated length. The force acts towards the projection of $\vec{q}_0$ in the horizontal plane.

### Load-Deflection Formulations

**API RP 2A Soft Clay**: The formulation is based on the ultimate unit lateral bearing capacity $\pu$. Two equations from API RP 2A define candidate values:

$$(6.8.2\text{-}1) \qquad \pu = 3c + \gamma X + J\frac{c X}{D}$$

$$(6.8.2\text{-}2) \qquad \pu = 9c$$

where $X$ is depth below soil surface and $D$ is pile diameter. OrcaFlex evaluates both equations at each node and uses the smaller value, switching permanently to equation 6.8.2-2 once a node is reached where 6.8.2-1 gives a larger value. The resistance $p$ is obtained by linear interpolation of the following normalised table:

| $p/\pu$ | $y/y_c$ |
|---------|----------|
| 0.00 | 0.0 |
| 0.23 | 0.1 |
| 0.33 | 0.3 |
| 0.50 | 1.0 |
| 0.72 | 3.0 |
| 1.00 | 8.0 |
| 1.00 | $\infty$ |

where $y_c = 2.5\,\epsilon_c D$. This table is from API RP 2A Supplement 3 (used in OrcaFlex 9.6 and later).

**API RP 2A Sand**: The two candidate equations are:

$$(6.8.6\text{-}1) \qquad \pu = (C_1 H + C_2 D) \gamma H$$

$$(6.8.6\text{-}2) \qquad \pu = C_3 D \gamma H$$

Both are evaluated and $\pu$ is taken as the smaller. The resistance is then:

$$p = \frac{A\pu}{D}\ \tanh\left(\frac{k H}{A \pu} y\right), \quad A = \max\left(0.9,\ 3 - 0.8\frac{H}{D}\right)$$

**P-y Table**: Linear interpolation within the user-defined deflection-resistance table. For deflections exceeding the largest tabulated value, the resistance for that largest deflection is used (constant extrapolation).

### Side Effects of P-y Model Activation

When a P-y model is active on a line, several modifications are applied:

- All normal seabed reaction forces are suppressed for that line (other lines are unaffected).
- At nodes with P-y models attached: drag, lift, added mass, and hydrodynamic inertia effects are **suppressed**.
- Time domain VIV loading is suppressed.
- Wake interference modelling (both creation and reaction) is suppressed.
- Buoyancy and pressure calculations are **not** affected. To vary fluid density beneath the seabed, extend the sea density profile below the seabed.
- P-y models also influence the interfaces to SHEAR7 and VIVA.

## Relationships

- **Assigned to**: [[Line.md]] -- a line's data form references one or more named P-y models
- **Reads from**: [[LineType.md]] -- the line type's outer contact diameter is used to scale the resistive force applied at each node ($p\,d\,l$)
- **Complements**: cover types, which handle vertical soil resistance, while P-y models handle lateral resistance
- **Interacts with**: the seabed model -- P-y models suppress normal seabed reaction for the line they are assigned to

## Common Workflows

1. **Model a conductor with soft clay**: Create a P-y model with type API RP 2A Soft Clay, specify effective density, undrained shear strength, $J$, and $\epsilon_c$. Define depth ranges if soil properties vary. Assign to the conductor line.
2. **Model a pile in sand**: Create a P-y model with type API RP 2A Sand, specify $C_1$, $C_2$, $C_3$, $k$, and effective density for each soil layer.
3. **User-defined soil response**: Use the P-y Table type to input custom load-deflection data from site-specific geotechnical analysis or non-API soil models.
4. **Review P-y results**: Inspect lateral deflection and soil resistance at each node via line results to verify the P-y curve is being followed as expected.

## Gotchas and Notes

- **Effective unit soil density**: In OrcaFlex this is a density (mass per unit volume), whereas the API RP 2A code expresses it as a weight (force per unit volume). Ensure values are converted correctly.
- **OrcaFlex treats the API RP 2A soft clay equations differently from the code's $X_R$ approach** when soil properties vary with depth. OrcaFlex processes nodes sequentially from zero depth and switches to equation 6.8.2-2 permanently once a node is reached where 6.8.2-1 would give a larger $\pu$.
- **The soft clay $p/\pu$ table changed in OrcaFlex 9.6** to use the Supplement 3 values. OrcaFlex 9.5 used the earlier API code version. Results may differ between versions for the same soft clay input.
- **P-y models only apply below the nominal seabed depth.** The P-y curve depth data should start at zero (seabed) and increase downward. Nodes above the initial depth range will not have P-y models attached even if they are below the seabed surface.
- **The line properties report** contains detailed information on how P-y model data are interpreted and applied in the OrcaFlex model -- use this to verify correct assignment.

## See Also

- [[Line.md]] -- Lines, to which P-y models are assigned
- [[LineType.md]] -- Line types providing contact diameters used in the resistance force calculation
- [[CoverType.md]] -- Cover types, which handle vertical soil resistance for buried lines
