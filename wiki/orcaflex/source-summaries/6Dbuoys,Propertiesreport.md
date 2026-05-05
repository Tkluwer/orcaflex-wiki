---
title: "6D buoys: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Propertiesreport.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "f8fda83590bef7e9341419ee6b4cf24c456fb4ac.html"
topics: [6d-buoys, properties-report, weight, buoyancy, mass, centre-of-mass, centre-of-volume, radius-of-gyration, contact-area, statics-accuracy]
entities_referenced: ["6D Buoy"]
concepts_referenced: ["weight", "buoyancy", "submerged-weight", "mass", "displaced-mass", "submerged-mass", "centre-of-mass", "centre-of-volume", "volume", "mass-radius-of-gyration", "contact-area", "vertices", "statics-force-accuracy", "statics-moment-accuracy", "static-analysis", "out-of-balance-load", "statics-tolerance", "characteristic-force", "characteristic-moment"]
related_pages: ["6Dbuoys.md", "6Dbuoys,Commondata.md", "Environment,Seadensitydata.md", "6Dbuoytheory,Contactforces.md", "Buoyandvesselstatics.md", "Generaldata,Statics.md", "Allobjectsdataform.md", "Dataforms.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Properties report

## Summary
This page documents the 6D buoy properties report, available from the popup menu on the data form. It reports mass and weight properties (weight, buoyancy, submerged weight, mass, displaced mass, submerged mass, centre of mass, centre of volume, mass radius of gyration), geometric properties (volume, contact area, number of vertices, contact area per vertex), and, if the buoy is included in statics, the statics force and moment accuracy values.

## Key Content

The 6D buoy properties report is available from the popup menu on the data form. It reports the following:

### Weight

The force due to gravity acting on the buoy's mass.

### Buoyancy

The weight of water displaced by the buoy's volume, based on a nominal water density.

### Submerged weight

Weight $-$ buoyancy.

### Mass

The buoy's mass.

### Displaced mass

The mass of water displaced by the buoy's volume, based on a nominal water density.

### Submerged mass

Mass $-$ displaced mass.

### Centre of mass

The position, in local buoy axes, of the centre of mass.

### Volume

The volume of the buoy.

### Centre of volume

Position, in local buoy axes, of the centre of volume.

### Mass radius of gyration

$\sqrt(\text{mass moment of inertia} / \text{mass})$.

### Total contact area

The total contact area data: if a value of ~ is set on the data form, then the value reported here is the default value calculated by OrcaFlex.

### Number of vertices

The number of vertices in the wire frame drawing. Contact is calculated at each of these vertices.

### Contact area per vertex

Total contact area / number of vertices.

### Statics force accuracy, statics moment accuracy

These are only reported if the buoy is included in statics.

The static analysis searches for an equilibrium position for the buoy -- that is, a position for which the resultant force and moment on the buoy is zero. We refer to the resultant force and moment as the out-of-balance load. Because computers have limited numerical precision the static analysis cannot always find a configuration where the out-of-balance load is exactly zero. OrcaFlex accepts a position as a static equilibrium position if the largest out-of-balance load component is less than the statics accuracy.

The statics force accuracy is $\textit{tol} \times |\vec{f}_\textrm{char}|$ and the statics moment accuracy $\textit{tol} \times |\vec{m}_\textrm{char}|$, where $\textit{tol}$ is the whole system statics tolerance and the characteristic force, $\vec{f}_\textrm{char}$, and characteristic moment, $\vec{m}_\textrm{char}$, are calculated internally based on the forces and moments applied by coupled objects.

Reducing the tolerance value will give a more accurate static equilibrium position, but will take more iterations. OrcaFlex may not be able to achieve the tolerance specified if it is too small, since the computer has finite numerical precision.

## Cross-References

- [[6Dbuoys,Commondata.md|Common data]] -- for total contact area data and inclusion in statics
- [[Environment,Seadensitydata.md|Sea density data]] -- nominal water density used for buoyancy/displaced mass
- [[6Dbuoytheory,Contactforces.md|Contact forces theory]] -- default contact area calculation and contact at vertices
- [[Buoyandvesselstatics.md|Buoy and vessel statics]] -- static analysis seeking equilibrium
- [[Generaldata,Statics.md|Statics general data]] -- whole system statics tolerance
- [[Allobjectsdataform.md|All objects data form]] -- characteristic force and moment scales
- [[Dataforms.md|Data forms]] -- data form popup menu
- [[6Dbuoys.md|6D buoys]] -- parent topic
