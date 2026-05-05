---
title: "Current theory"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Currenttheory.htm"
toc_path: "Theory|Environment theory"
source_hash: "6205a4d22bea2edff6e434d96b7dec3bd449a0e5.html"
topics: ["current", "environment", "theory", "vertical stretching", "power law", "extrapolation"]
entities_referenced: ["Environment"]
concepts_referenced: ["vertical stretching", "current profile", "power law current", "current extrapolation", "interpolated current"]
related_pages: ["Environment,Currentdata.md"]
last_ingested: "2026-05-05"
---
# Current theory

## Summary
This page describes the theory behind how OrcaFlex models ocean current, covering vertical stretching of current profiles to match varying seabed bathymetry, and two methods for specifying vertical current variation (interpolated and power law). It also explains the extrapolation behaviour applied when current data do not cover the full water depth range. The theory supports the current modelling options available on the Environment current data form.

## Key Content

### Vertical stretching

When vertical stretching is applied, the current at position $(X,Y,Z)$ is calculated by replacing $Z$ with a stretched coordinate, $Z_\mathrm{s}$, given by

\begin{equation}
    Z_\mathrm{s} = Z_\mathrm{f} + \lambda (Z - Z_\mathrm{f})
\end{equation}

where

$Z_\mathrm{f}$ is the Z coordinate of the still water level

$\lambda = D_\mathrm{n}/D_\mathrm{b}$

$D_\mathrm{n}$ is the nominal depth

$D_\mathrm{b}$ is the seabed depth at $(X,Y)$, measured from the still water level.

Vertical stretching is primarily intended to provide horizontal variation of current, based on water depth, in cases where the underlying current data has no explicit dependence on $X$ and $Y$. If this is the case, then it means that the current data determine the profile at the nominal depth, and this profile is then stretched linearly to match the instantaneous seabed depth as defined by the seabed shape; whereas, when vertical stretching is *not* applied, the vertical variation would be the same everywhere and have no dependence on $(X,Y)$ position.

> **Note:** It is permissible to have vertical stretching apply in conjunction with explicit $(X,Y)$ dependence in the data when using the tabular current method. This might be useful for a model with varying water depth where the current field was originally calculated on the assumption of a flat seabed.

### Vertical current variation

The vertical current variation may be specified by one of two methods when using the variation scheme current model. The two methods are interpolated and power law.

#### Interpolated method

Horizontal current is specified as a full 3D profile, variable in magnitude and direction, at discrete depths. The values for intermediate depths are obtained by linear interpolation. The profile should be specified from the still water surface to the seabed; if the data do not cover the full depth, then extrapolation will be applied.

#### Power law method

Current direction is fixed and does not vary with depth. Speed $S$ varies with position $(X,Y,Z)$ according to the formula

\begin{equation}
    S = S_\mathrm{b} +
    (S_\mathrm{f}-S_\mathrm{b}) \left[\frac{Z-Z_\mathrm{b}}{Z_\mathrm{f}-Z_\mathrm{b}}\right]^{1/p}
\end{equation}

where

$S_\mathrm{f}$ and $S_\mathrm{b}$ are the current speeds at the surface and seabed, respectively

$p$ is the power law exponent

$Z_\mathrm{f}$ is the Z coordinate of the still water level

$Z_\mathrm{b}$ is the Z coordinate of the seabed directly below $(X,Y)$.

In the presence of waves, the current must be extrapolated vertically above the still water level (or above the smallest depth given, for the interpolated method); in OrcaFlex, we adopt the convention that the surface current applies everywhere above this level.

The current at the greatest depth for which it is specified is applied to all greater depths -- including those below the seabed. If a non-horizontal seabed is specified, the boundary is inconsistent with a horizontal current: this effect is not usually important, and is not corrected for in OrcaFlex.

#### Extrapolation

For both of these methods, *extrapolation* beyond the ends of the data may be required.

## Cross-References

- [[Environment,Currentdata.md|Environment: Current data]] -- data form where vertical stretching and current model are specified

The following pages are referenced from this source but have not yet been ingested:
- Environment,Seadata.htm (still water level Z coordinate)
- Environment,Seabeddata.htm (nominal depth, seabed shape)
- Environment,Tabularcurrentdata.htm (tabular current method)
- Environment,Variationschemecurrentdata.htm (variation scheme current model)
