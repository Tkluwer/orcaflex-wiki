---
title: "6D buoy theory: Overview"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoytheory,Overview.htm"
toc_path: "Theory|6D buoy theory"
source_hash: "c8f30f214aa1a047b7195fbd9b7e105d6a9880ac.html"
topics: [6d-buoy, theory, overview, rigid-body, equation-of-motion, lumped-buoy, spar-buoy, towed-fish]
entities_referenced: ["6D Buoy", "Lumped Buoy", "Spar Buoy", "Towed Fish"]
concepts_referenced: ["proportion wet", "buoyancy", "weight", "hydrodynamic loads", "Morison's equation", "added mass", "damping", "linear hydrodynamic damping", "RAOs", "wave load RAOs", "Froude-Krylov force", "hydrodynamic moments"]
related_pages:
  - "6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md"
  - "6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md"
  - "6Dbuoytheory,Sparbuoyandtowedfishdrag.md"
  - "6Dbuoytheory,Contactforces.md"
  - "6Dbuoytheory,Slamforce.md"
  - "Morison'sequation.md"
  - "6Dbuoys.md"
  - "6Dbuoys,Lumpedbuoyproperties.md"
  - "6Dbuoys,Sparbuoyandtowedfishproperties.md"
  - "6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md"
  - "6Dbuoys,Commondata.md"
  - "6Dbuoys,Hydrodynamicpropertiesofarectangularbox.md"
  - "Environment,Seadensitydata.md"
  - "Generaldata.md"
  - "Environment,Winddata.md"
last_ingested: "2026-05-05"
---
# 6D buoy theory: Overview

$\newcommand{\wet}{_\textrm{wet}}$

## Summary

This page provides the overarching theoretical framework for 6D buoys in OrcaFlex. 6D buoys are treated as rigid bodies with six degrees of freedom (three translational, three rotational). The page covers the main contributions to their equation of motion: weight, buoyancy (for both lumped and spar/towed fish buoys), and hydrodynamic loads. It serves as the entry point to the 6D buoy theory sub-pages that cover each load component in detail.

## Key Content

6D buoys are treated as rigid bodies with six degrees of freedom: three translational and three rotational. This page describes the various contributions to their equation of motion; there is also more detailed documentation available for spar buoys in particular.

### Weight

The weight force is

\begin{equation}
    \vec{f}_\mathrm{w} = -m\ g\ \vec{u}_\mathrm{Z}
\end{equation}

where:

- $m=$ buoy mass
- $g=$ acceleration due to gravity
- $\vec{u}_\mathrm{Z}$ is a unit vector vertically upwards.

This force is applied (vertically downwards, due to the minus sign) at the buoy centre of mass.

### Buoyancy

#### Lumped buoys

The instantaneous *proportion wet*, $\PW$, is an important property of a surface-piercing lumped buoy and is used in a large part of the theoretical calculations. It is defined as

\begin{equation}
    \PW = h\wet / h
\end{equation}

where:

- $h\wet=$ wetted height $= \frac12 h + (\text{depth of the specified centre of volume below the surface})$, taking depth as negative above the surface, so $0 \leq h\wet \leq h$
- $h=$ buoy height, as given on the buoy data form.

Further notation:

- $\rho=$ water density
- $V\wet=$ wetted volume $= \PW V$
- $V=$ volume, as given on the buoy data form.

With this notation, the buoyancy force on a lumped buoy is given by

\begin{equation}
    \vec{f}_\mathrm{b} = \rho\ g\ V\wet \vec{u}_\mathrm{Z}
\end{equation}

and is applied (vertically upwards) at the centre of wetted volume of the buoy, which is taken to be

\begin{equation}
    (1-\PW) \frac{h}{2}
\end{equation}

below the specified centre of volume.

Under this model the proportion wet $\PW$, buoyancy force and centre of wetted volume all vary linearly with vertical position of the centre of volume relative to the surface. So, for instance,

1. When the centre of volume is $\frac{h}{2}$ or more above the surface, $\PW = h\wet = V\wet = 0$ and the buoyancy force is zero.
2. When the centre of volume is on the surface, $\PW=\frac12$ and the buoyancy force is half the fully-submerged Archimedean buoyancy, and it is applied $\frac{h}{4}$ below the surface, i.e. half way along the assumed $h\wet$.
3. When the centre of volume is $\frac{h}{2}$ or more below the surface, then $\PW=1$, the buoyancy force is the fully-submerged Archimedean buoyancy, and it is applied at the centre of volume.

This model is equivalent to considering the buoy, for buoyancy purposes, as a cylinder of the given volume and height, which pivots about its centre of volume such that its axis is always normal to the instantaneous water surface tangent plane.

| | |
|---|---|
| **Warning:** | This lumped buoy surface-piercing model is not realistic or accurate -- OrcaFlex does not have enough geometry information for lumped buoys to model the surface-piercing accurately. It is just a simple way to give a buoyancy force, wetted volume and centre of wetted volume that vary in the right sort of way as the buoy passes through the surface. The model gives no contribution to roll and pitch stiffness from free surface effects when the buoy pierces the surface, so static stability of a floating lumped buoy is therefore not correctly represented. To model surface-piercing accurately you will need to use a spar buoy or towed fish, or multiple such buoys connected together to represent the actual buoy geometry. |

#### Spar buoys and towed fish

For spar buoys and towed fish, separate buoyancy forces are calculated and applied to each cylinder. The buoyancy force on an individual cylinder is given by

\begin{equation}
    \vec{f}_\mathrm{b} = \rho\ g\ V\wet \vec{u}_\mathrm{Z}
\end{equation}

where in this case $V\wet$ is the volume of that part of the *cylinder* that is below the water surface. This force is applied (vertically upwards) at the centroid of that wetted volume.

| | |
|---|---|
| **Note:** | The precise form of the water surface used to calculate the cylinder $V\wet$ depends on the choice of added mass and damping data. If the data are specified by values for each cylinder, then the instantaneous water surface is used, while if the specification is by RAOs and matrices for buoy, then the (horizontal) mean water surface is used; this latter excludes buoyancy effects due to the waves, which are assumed to be included in the RAOs. |

### Hydrodynamic loads

In general, the hydrodynamic loads are calculated using Morison's equation, with additional components described below. The exception to this is if spar buoy added mass and damping effects are specified by wave load RAOs and added mass and damping matrices.

For a lumped buoy, the hydrodynamic loads are calculated using the fluid kinematics at the buoy centre of wetted volume. These loads are scaled by the buoy proportion wet and applied at the centre of wetted volume.

For a spar buoy the calculation of hydrodynamic loads depends on the form of added mass and damping chosen.

1. If the added mass and damping are specified by values for each cylinder, then all the hydrodynamic loads are calculated and applied separately on each cylinder. The hydrodynamic load on a cylinder is applied at the centroid of wetted volume of the cylinder and is scaled by the proportion wet of the cylinder. The water surface is assumed to be the tangent plane to the instantaneous wave surface directly above the centre of the cylinder, and so allows for the buoyancy variation due to the wave.
2. If the added mass and damping are specified by RAOs and matrices, then the wave loads, added mass and damping are calculated *for the whole buoy*, using the given RAOs and matrices, and they are applied at the specified RAO, added mass and damping origin. The buoyancy and drag loads are calculated and applied *for each cylinder*, as described above, with the buoyancy load calculated using the (horizontal) mean water surface instead of the instantaneous wave surface. This excludes the wave contribution to buoyancy load, which is assumed to be included in the specified wave load RAOs.

For precise details of the calculations, see the added mass and damping and drag pages.

### Linear hydrodynamic damping

You can apply additional damping forces and moments that are directly proportional to the fluid velocity and angular velocity relative to the buoy. See lumped buoy damping and added mass and damping for details of these calculations.

The main use of these terms is to represent wave radiation damping for surface-piercing buoys. Data may be obtained theoretically from a 3D diffraction model of the buoy or, more commonly, from empirical results such as a roll decay test.

### Hydrodynamic moments

Rotation of the body relative to the fluid generates hydrodynamic moments which are analogous to the hydrodynamic forces given by Morison's equation. These fluid moments are calculated based on the angular velocity and acceleration of the buoy, without any contribution due to angular velocity and acceleration of the fluid. This is because the sea is treated as being irrotational, so there is no unique definition of fluid angular velocity and angular acceleration at a point. The sea angular velocity and acceleration are therefore taken to be zero.

If you are in any doubt as to the correctness of the model, then we recommend setting the moment terms to zero. Hydrodynamic moments will then be omitted completely for a lumped buoy. For a spar buoy represented by several cylindrical sections, moments will arise naturally as a result of the distribution of hydrodynamic forces along the buoy axis.

### Estimation of hydrodynamic properties

See the technical note [[6Dbuoys,Hydrodynamicpropertiesofarectangularbox.md|hydrodynamic properties of a rectangular box]] for an example of the way in which hydrodynamic data may be derived.

## Cross-References

- [[6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md|Lumped buoy added mass, damping and drag]] -- detailed calculation of these loads
- [[6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md|Spar buoy and towed fish added mass and damping]] -- detailed calculation for stacked buoys
- [[6Dbuoytheory,Sparbuoyandtowedfishdrag.md|Spar buoy and towed fish drag]] -- drag forces and moments on stacked buoys
- [[6Dbuoytheory,Contactforces.md|Contact forces]] -- seabed and shape interaction
- [[6Dbuoytheory,Slamforce.md|Slam force]] -- slamming loads
- [[Morison'sequation.md|Morison's equation]] -- foundational hydrodynamic load model
- [[6Dbuoys.md|6D buoys]] -- object type overview
- [[6Dbuoys,Lumpedbuoyproperties.md|Lumped buoy properties]] -- data form reference
- [[6Dbuoys,Sparbuoyandtowedfishproperties.md|Spar buoy and towed fish properties]] -- data form reference
- [[6Dbuoys,Sparbuoyandtowedfishaddedmassanddamping.md|Spar buoy added mass and damping data]] -- data form reference
- [[6Dbuoys,Commondata.md|Common data for 6D buoys]] -- shared data fields
- [[6Dbuoys,Hydrodynamicpropertiesofarectangularbox.md|Hydrodynamic properties of a rectangular box]] -- worked example for deriving hydrodynamic data
- [[Environment,Seadensitydata.md|Sea density data]]
- [[Generaldata.md|General data]]
