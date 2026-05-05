---
title: "Morison's equation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Morison'sequation.htm"
toc_path: "Theory|Environment theory"
source_hash: "50bcb04b329368efa2bf47031e171ddb2d84bf48.html"
topics: ["theory", "morison", "hydrodynamics", "drag", "inertia", "added-mass", "Froude-Krylov"]
entities_referenced: ["Line", "3DBuoy", "6DBuoy"]
concepts_referenced: ["morison-equation", "inertia-force", "drag-force", "Froude-Krylov", "added-mass", "trapped-water"]
related_pages: ["orcflex/source-summaries/Linetheory,Hydrodynamicandaerodynamicloads.md", "orcflex/source-summaries/Lines.md", "orcflex/source-summaries/3Dbuoys.md", "orcflex/source-summaries/6Dbuoys.md"]
last_ingested: "2026-05-05"
---
# Morison's equation

## Summary
The foundational hydrodynamic load equation used by OrcaFlex for lines, 3D buoys, and 6D buoys. The extended form includes both a stationary-body component and terms for body motion. Describes the decomposition into Froude-Krylov, added mass, and drag forces, explains the physical meaning of added mass, and clarifies the distinction from trapped water.

## Key Content

### Original form (Morison et al, 1950)
For fixed vertical cylinders, two force components:

\begin{equation}
\vec{f} = {\underbrace{\vphantom{\frac12}C_\mathrm{m} \Delta\ \vec{a}_\mathrm{f}}_{inertia}}
+ {\underbrace{\frac12\ \rho\ C_\mathrm{d} A\ \vert\vec{v}_\mathrm{f}\vert \vec{v}_\mathrm{f}}_{drag}}
\end{equation}

Where:
- $\vec{f}$ = fluid force per unit length
- $C_\mathrm{m}$ = inertia coefficient
- $\Delta$ = mass of fluid displaced by the body
- $\vec{a}_\mathrm{f}$ = fluid acceleration relative to earth
- $\rho$ = density of water
- $C_\mathrm{d}$ = drag coefficient
- $A$ = drag area
- $\vec{v}_\mathrm{f}$ = fluid velocity relative to earth

### Extended form (moving body — used in OrcaFlex)

\begin{equation}
\vec{f} = \left( C_\mathrm{m} \Delta\ \vec{a}_\mathrm{f} - C_\mathrm{a} \Delta\ \vec{a}_\mathrm{b} \right)
+ \frac12\ \rho\ C_\mathrm{d} A\ \vert\vec{v}_\mathrm{r}\vert \vec{v}_\mathrm{r}
\end{equation}

Where additionally:
- $C_\mathrm{a}$ = added mass coefficient
- $\vec{a}_\mathrm{b}$ = body acceleration relative to earth
- $\vec{v}_\mathrm{r}$ = fluid velocity relative to the body

### Simplified form (when $C_\mathrm{m}{=}1{+}C_\mathrm{a}$, denoted '~' in OrcaFlex)

\begin{equation}
\vec{f} = \left( \Delta\ \vec{a}_\mathrm{f} + C_\mathrm{a} \Delta\ \vec{a}_\mathrm{r} \right)
+ \frac12\ \rho\ C_\mathrm{d} A\ \vert\vec{v}_\mathrm{r}\vert \vec{v}_\mathrm{r}
\end{equation}

Where $\vec{a}_\mathrm{r} = \vec{a}_\mathrm{f}{-}\vec{a}_\mathrm{b}$ is fluid acceleration relative to body.

### Force components explained

**Froude-Krylov component** ($\Delta\vec{a}_\mathrm{f}$): The force that would act on an equivalent volume of water replacing the body. Equal to the integral of incident wave pressure over the body surface, undisturbed by the body's presence. Analogous to Archimedes' principle extended to acceleration.

**Added mass component** ($C_\mathrm{a}\Delta\vec{a}_\mathrm{r}$): Force due to distortion of fluid flow by the body. For a body accelerating in stationary fluid, the total force is $\vec{f}_\mathrm{b} = (m + C_\mathrm{a}\Delta)\ \vec{a}_\mathrm{b}$.

**Drag component**: Familiar quadratic drag using relative velocity.

### Trapped water
The term "added mass" ($C_\mathrm{a}\Delta$) has caused confusion. It is **not** a body of fluid trapped by the body.
- **Trapped water** = fluid in closed flooded spaces or closely surrounded spaces, should be treated as part of the body mass and volume
- **Added mass** = kinetic energy of the disturbed flow field around the body

## Cross-References
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Line hydrodynamic loads]] — application to lines
- [[Lines.md|Lines]] — line objects using Morison's equation
- [[3Dbuoys.md|3D Buoys]] — 3D buoy objects using Morison's equation
- [[6Dbuoys.md|6D Buoys]] — 6D buoy objects using Morison's equation
- [[Shapes.md|Shapes]] — trapped water in shapes
