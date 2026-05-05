---
title: "Links: Data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Links,Data.htm"
toc_path: "Modelling, data and results|Links"
source_hash: "10215afe644b9b87bb370d238134e6f0b850124b.html"
topics: [links, data-form, modelling, tethers, spring-dampers, stiffness, damping, tension, compression, release, connection]
entities_referenced: [Link, Tether, Spring/damper]
concepts_referenced: [linear-stiffness, piecewise-linear, tension, compression, unstretched-length, damping, release-at-stage, connection-coordinates, linear-interpolation, linear-extrapolation]
related_pages: []
last_ingested: "2026-05-05"
---
# Links: Data

## Summary
This page documents the data form for Links in OrcaFlex, covering common properties (name, type, connections, position, release at stage) and type-specific data for tethers and spring/dampers. Tethers require only unstretched length and stiffness, with tension governed by a linear formula that goes slack for compression. Spring/dampers have independent spring and damper components, each configurable as linear or piecewise-linear. The page includes precise equations for both tether and spring/damper tension, and notes that the stiffness units differ between the two link types.

## Key Content

### Name
Used to refer to the link.

### Type
May be one of:

1. **Tether:** a simple elastic tie having linear stiffness and no damping.
2. **Spring/damper:** a combined spring and independent damper, each of which can be either linear or piecewise-linear.

### Connect to object
Each end of the link can be **fixed**, **anchored** or [connected to another object](Objectconnections.htm).

### Position
$x$, $y$ and $z$ [connection coordinates](Objectconnections.htm#ConnectionCoordinates) that determine the initial position of each end of the link.

### Release at start of stage
The link can be [released](Generaldata,Analysis.htm#AnalysisStageRelease) at the start of a given stage of the simulation, by setting this number to the stage number required. Once released a link no longer applies any forces to the objects it connects. If no release is required, then set this item to '~'.

## Tethers
Tethers are simple ties. They do not support compression, or damping, and under tension display a simple linear length-force stiffness relation. Consequently, their data requirements in addition to the above are minimal:

### Unstretched length
The unstretched length $l_0$ of the tether.

### Stiffness
The stiffness $k$ of the tether.

The unstretched length and stiffness govern the tension $T$ in the tether as
\begin{equation} \label{TensionTether}
    T =
    \begin{cases}
        \dfrac{k(l-l_0)}{l_0} &\text{for } l \gt l_0 \\
        0                    &\text{for } l \leq l_0
    \end{cases}
\end{equation}
where $l$ is the stretched length between the two ends. If $l$ is less than the unstretched length $l_0$, the tether falls slack.

## Spring/dampers
A spring/damper allows both compression and damping. The spring and damper are considered independent components, and the force relationship for each may, in each case, be a simple linear one or an arbitrary piecewise-linear form representing a more complex relation. Their data are therefore more extensive than those of a tether, as follows.

### Stiffness
For a **linear** spring in a spring/damper the tension $T$ is given by
\begin{equation}
    T = k(l-l_0)
\end{equation}
where $k$ is the linear stiffness and $l_0$ the unstretched length. This spring does *not* go slack if $l$ is less than the unstretched length $l_0$ but instead goes into compression, indicated by a negative value of $T$.

| | |
|---|---|
| **Warning:** | This is **not** the same formula as (\ref{TensionTether}) for tethers: note that the units of $k$ differ between the two. |

For a **nonlinear** spring, the force characteristic is specified as a table of tension against length, negative tension indicating compression. For lengths between those specified in the table OrcaFlex will obtain the tension by linear interpolation. For values outside the range of the table, linear extrapolation will be used to estimate the tension.

### Damping
A **linear** damper exerts an additional tension of
\begin{equation}
    c\, \ODt{l}
\end{equation}
where

$c$ is the specified damping value

$\ODt{l}$ is the rate of change of stretched length $l$.

A **nonlinear** damper is represented by a table of tension against velocity. For a passive damper, the tension will normally have the same sign as the velocity for each row of the table (otherwise negative damping will be applied). For velocities between those given in the table, OrcaFlex will obtain the tension by linear interpolation. For values outside the range of the table, linear extrapolation will be used.

## Cross-References
- [Objectconnections.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Objectconnections.htm) -- Connection options and coordinates
- [Generaldata,Analysis.htm](https://www.orcina.com/webhelp/OrcaFlex/Content/html/Generaldata,Analysis.htm) -- Release at start of stage
