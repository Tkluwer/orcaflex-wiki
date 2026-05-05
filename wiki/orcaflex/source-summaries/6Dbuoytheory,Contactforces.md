---
title: "6D buoy theory: Contact forces"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoytheory,Contactforces.htm"
toc_path: "Theory|6D buoy theory"
source_hash: "d6ddfe8461fa75d6a0e2a2cc430f90892928bcb7.html"
topics: [6d-buoy, theory, contact-forces, seabed-interaction, shape-interaction, friction]
entities_referenced: ["6D Buoy", "Lumped Buoy", "Spar Buoy", "Towed Fish", "Elastic Solid"]
concepts_referenced: ["contact forces", "seabed reaction", "shape reaction", "contact area", "friction", "penetration", "explicit integration", "damping force", "Munk moment"]
related_pages:
  - "6Dbuoytheory,Overview.md"
  - "Seabedtheory.md"
  - "Shapetheory.md"
  - "Frictiontheory.md"
  - "6Dbuoys,Commondata.md"
  - "6Dbuoys,Lumpedbuoydrawing.md"
  - "6Dbuoys,Sparbuoyandtowedfishdrawing.md"
  - "6Dbuoys,Lumpedbuoyproperties.md"
  - "Environment,Seabeddata.md"
  - "Shapes.md"
  - "Generaldata,Dynamics.md"
  - "Frictioncoefficientsdata.md"
last_ingested: "2026-05-05"
---
# 6D buoy theory: Contact forces

## Summary

This page describes how 6D buoys interact with the seabed and elastic solid shapes through contact forces. Interactions are calculated as if the buoy consists of a series of lumps, one at each vertex. When a vertex penetrates the seabed or a shape, a reaction force proportional to penetration depth and contact area is applied. Frictional forces are also modelled. Because vertices are offset from the buoy origin, these reaction forces also generate reaction moments.

## Key Content

### Contact forces from interaction with seabed and shapes

Interactions with shapes and the seabed are calculated as if the buoy consists of a series of lumps, one at each vertex.

| | |
|---|---|
| **Notes:** | For a lumped buoy you can specify the number and location of the vertices. If you specify no vertices then the 6D buoy will not react to contact with the seabed or with any solids. |
| | If wire frame symmetry is specified then the additional vertices implied by the symmetry are used for contact interactions. |
| | For a spar buoy or towed fish, the vertices used are the vertices which are automatically created for the draw square cylinders drawing option. These vertices are used even if the draw circular cylinders option is selected. |

If any buoy vertex penetrates the seabed or an elastic solid then it is subject to a reaction force $\vec{f}_\mathrm{R}$ of the form

\begin{equation}
    \vec{f}_\mathrm{R} = r(d)\ a\ \vec{n}
\end{equation}

where
\begin{align*}
    d&=\text{depth of penetration of the vertex}\\
    r(d)&=\text{reaction force per unit contact area at penetration $d$}\\
    a&=\text{contact area, as defined below}\\
    \vec{n}&=\text{unit vector in the reaction force direction for seabed or shapes}
\end{align*}

If explicit integration is used in the dynamic analysis, the vertex may also experience a damping force. For details of both the reaction force and the damping force, see seabed theory and shape theory.

Frictional forces are also modelled when contact occurs, using the seabed friction coefficient and friction coefficient data, and following the model described in friction theory.

Because the vertices are (in general) offset from the buoy origin, these seabed or shape reaction forces give rise to reaction *moments* about the buoy origin.

### Contact area

The reaction force at a vertex depends on the contact area of the vertex, $a$. This vertex contact area is taken to equal the specified total contact area of the buoy, $a_\mathrm{t}$, divided equally amongst all the buoy vertices

\begin{equation}
    a = a_\mathrm{t} / \textrm{number of vertices}
\end{equation}

If total contact area is set to zero, then the buoy experiences no contact forces.

### Default total contact area

If total contact area is set to ~ then OrcaFlex calculates and uses a default value of $a_\mathrm{t}$ that is based on the buoy geometry as follows.

For a lumped buoy, the default total contact area is given by

\begin{equation}
    a_\mathrm{t} = \textrm{volume} / \textrm{height}
\end{equation}

where volume and height are as given on the buoy data form.

For spar buoys and towed fish the default total contact area is given by

\begin{equation}
    a_\mathrm{t} = \max\{ a_\textrm{axial}, a_\textrm{lateral} \}
\end{equation}

where
\begin{align*}
    a_\textrm{axial}&=\text{maximum cylinder cross sectional area}\\
    a_\textrm{lateral}&=\text{sum over all cylinders of the projected lateral area}\\
    &= \displaystyle \sum(\textrm{cylinder diameter}\times\textrm{cylinder length})
\end{align*}

## Cross-References

- [[6Dbuoytheory,Overview.md|6D buoy theory: Overview]] -- parent theory page
- [[Seabedtheory.md|Seabed theory]] -- details of seabed reaction and damping forces
- [[Shapetheory.md|Shape theory]] -- details of shape reaction and damping forces
- [[Frictiontheory.md|Friction theory]] -- frictional force model
- [[6Dbuoys,Commondata.md|Common data for 6D buoys]] -- seabed friction coefficient, contact area, and total contact area data fields
- [[6Dbuoys,Lumpedbuoydrawing.md|Lumped buoy drawing]] -- vertex specification and wire frame symmetry
- [[6Dbuoys,Sparbuoyandtowedfishdrawing.md|Spar buoy and towed fish drawing]] -- vertex generation for stacked buoys
- [[6Dbuoys,Lumpedbuoyproperties.md|Lumped buoy properties]] -- volume and height data fields
- [[Environment,Seabeddata.md|Seabed data]]
- [[Shapes.md|Shapes]]
- [[Generaldata,Dynamics.md|Dynamics data]] -- explicit integration option
- [[Frictioncoefficientsdata.md|Friction coefficients data]]
