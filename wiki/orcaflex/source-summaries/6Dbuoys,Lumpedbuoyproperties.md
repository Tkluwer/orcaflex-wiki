---
title: "6D buoys: Lumped buoy properties"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Lumpedbuoyproperties.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "2c2bd4e4d41332304ae91882d765ef0f7426a689.html"
topics: [6d-buoys, lumped-buoy, geometry, damping, drag, added-mass, fluid-inertia, slam-force, water-exit]
entities_referenced: ["6D Buoy", "Lumped Buoy"]
concepts_referenced: ["lumped-buoy-geometry", "volume", "centre-of-volume", "height", "contact-area", "proportion-wet", "damping", "drag", "drag-coefficient", "drag-area", "added-mass", "fluid-inertia", "Ca", "Cm", "hydrodynamic-mass", "hydrodynamic-inertia", "slam-force", "water-exit-force", "wind-loads"]
related_pages: ["6Dbuoys.md", "6Dbuoys,Commondata.md", "6Dbuoytheory,Contactforces.md", "6Dbuoytheory,Overview.md", "6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md", "6Dbuoytheory,Slamforce.md", "6Dbuoys,Results.md", "Environment,Winddata.md", "Generaldata.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Lumped buoy properties

## Summary
This page describes the properties of the lumped buoy type, which is specified relative to the buoy local frame of reference $\Bxyz$. A lumped buoy is defined by its total volume, centre of volume, and height, rather than by a detailed stack of cylinders. The page covers geometry, damping, drag, fluid inertia (added mass and fluid acceleration loads), and slam/water exit forces.

## Key Content

### Geometry

**Volume** is the total volume of the buoy, with its centre at the **centre of volume** defined relative to local axes.

**Height** is the buoy vertical extent and is assumed to be equally spaced about the centre of volume. Height is taken to be independent of buoy rotation.

The lumped buoy height is used for two main purposes:

1. To determine the contact area used to calculate forces of contact with shapes and the seabed.
2. To calculate the proportion wet (used to scale the hydrostatic and hydrodynamic forces) and the centre of *wetted* volume (the point at which they are applied).

### Damping

Hydrodynamic damping forces and moments may be applied to the buoy. These are directly proportional to the velocity or angular velocity of the buoy; this velocity may be relative to the fluid or to earth. For each of the buoy axes directions, you define the magnitude of the **unit force** to be applied when the relative velocity is 1 length unit/second. OrcaFlex then scales these magnitudes by the instantaneous relative velocity and applies the resulting force at the buoy origin. Similarly you can specify **unit moments**, applied about each axis, when the relative angular velocity is 1 radian/second. Full details of these calculations are given under the theory for lumped buoy damping.

### Drag

Hydrodynamic and aerodynamic drag forces and moments may be applied to the buoy. These are proportional to the square of the relative velocity, or angular velocity, of the sea or wind past the buoy.

> **Note:** Aerodynamic drag is only included if the include wind loads on 6D buoys option is enabled in the environment data.

The drag forces are specified by giving, for each of the local buoy axes directions, the **drag area** that is subject to drag loading in that direction and the corresponding **drag coefficient**.

Drag moment properties are specified in a similar way, except that instead of a drag area you give a **moment of area**. See the theory for lumped buoy drag for more details.

> **Note:** Drag area moment is the third absolute moment of drag area about the axis.

### Fluid inertia

Fluid inertia properties are those that are proportional to the acceleration of the sea and the buoy. These accelerations have two main effects. Firstly, they result in forces and moments being applied to the buoy -- these are referred to as the fluid acceleration loads. Secondly, the buoy experiences an increase in inertia -- this is known as the added mass. More details are presented in the lumped buoy added mass and inertia topic.

The fluid inertia properties can be specified by providing either only the **diagonal values** or the **full matrices**.

#### Fluid inertia specified by diagonal values

These properties are specified separately for translational and rotational motions, and also separately for each local axis direction.

The translational fluid inertia properties of the buoy are specified, for each of the local buoy axis directions, by giving a reference **hydrodynamic mass** together with the two inertia coefficients, $\Ca$ and $\Cm$. The translational $\Cm$ values may take the value '~', meaning $1{+}\Ca$. The translational hydrodynamic mass values may also use '~', meaning in this case that the value used is the fully-submerged displaced mass (= volume $\times$ water density). This is often a convenient hydrodynamic reference mass to use.

The rotational fluid inertia properties of the buoy are given, for each buoy axis direction, by a reference **hydrodynamic inertia** together with a rotational added inertia coefficient $\Ca$.

> **Note:** Rotational $\Cm$ values are not required. The sea motion is treated as irrotational, so its angular acceleration is zero.

#### Fluid inertia specified by full matrices

In this case, the added mass and fluid inertia properties are given as full $6{\times}6$ symmetric matrices. These matrices should be defined at the **centre of volume** and be for the fully submerged geometry that the buoy represents; when the buoy is not fully submerged they will be scaled by the proportion wet. The added mass matrix is simply added in to the buoy's virtual mass matrix. The fluid inertia matrix is multiplied by the instantaneous fluid acceleration vector to produce the fluid acceleration loads.

The units of the $3{\times}3$ blocks of the added mass and fluid inertia matrices are
\begin{equation} \nonumber
    \left[
        \begin{matrix}
            M & ML \\\
            ML & ML^2
        \end{matrix}
    \right]
\end{equation}
where $M$ and $L$ denote the units of mass and length, respectively.

### Slam/water exit force

The slam force, as the buoy enters or exits the water, can be modelled by setting the **slam force data** and (if constant slam coefficient data are specified) the **slam area**. Separate slam data are specified for water entry and water exit, and each can be either a constant coefficient or variable with submergence.

If variable slam data are in use for water entry/exit then the slam area is not used for that direction of motion. If constant slam coefficients are in use for entry/exit then no slam/water exit force will be applied for that direction of motion if the value for slam area is zero, and the slam force results will not be available.

## Cross-References

- [[6Dbuoytheory,Contactforces.md|Contact forces theory]] -- for contact with shapes and the seabed
- [[6Dbuoytheory,Overview.md|6D buoy theory overview]] -- proportion wet and other foundational concepts
- [[6Dbuoytheory,Lumpedbuoyaddedmass,dampinganddrag.md|Lumped buoy added mass, damping and drag theory]] -- detailed theory for damping, drag, and fluid inertia
- [[6Dbuoytheory,Slamforce.md|Slam force theory]] -- variable slam data and modelling details
- [[6Dbuoys,Commondata.md|Common data]] -- damping relative to fluid or earth
- [[6Dbuoys,Results.md|Results]] -- slam force results
- [[Environment,Winddata.md|Wind data]] -- include wind loads on 6D buoys option
- [[Generaldata.md|General data]] -- units reference
- [[6Dbuoys.md|6D buoys]] -- parent topic
