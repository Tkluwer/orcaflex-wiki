---
title: "Line results: Angles"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Angles.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "8bb55d8f1e1a1f9ab5164970c31aefd9944da705.html"
topics: ["line", "results", "angles", "azimuth", "declination", "gamma", "twist", "VIV", "end force"]
entities_referenced: ["Line"]
concepts_referenced: ["azimuth", "declination", "gamma", "twist", "dynamic rotation", "direction angles", "end axes", "fluid incidence angle", "no-moment direction", "end force direction", "VIV boundary layer", "range jump suppression"]
related_pages: ["Lineresults,Endloads.md", "Linetheory,Lineendorientation.md", "Directionconventions.md", "Lineresults,Fluidloads.md", "Linedata,Endconnections.md", "Results,TimehistoryandXYgraphs.md", "Vortextrackingmodels.md"]
last_ingested: "2026-05-05"
---
# Line results: Angles

## Summary
This page documents the comprehensive set of angle results available for lines using the finite element representation. Results are organised in groups: azimuth/declination/gamma (at mid-segment points, nodes, and line ends), dynamic rotation angles (Rx, Ry, Rz at nodes), direction angles relative to end axes (Ez, Exy, Ezx, Ezy), twist per unit length, fluid incidence angle, no-moment direction angles, end force direction angles (both global and relative to end axes), and VIV boundary layer stagnation/separation point angles. Range jump suppression is noted for azimuth, gamma, and several other angle types that can exceed the -360 to +360 degree range.

## Key Content

### Azimuth, declination, gamma, Node azimuth, node declination, node gamma
Azimuth, declination and gamma are available at mid-segment points and line ends. Node azimuth, node declination and node gamma are available at nodes.

These angles report the local orientation of the line relative to global axes. The gamma angle is defined as for line ends.

Declination is in the range 0 degrees to 180 degrees. Range jump suppression is applied to azimuth and gamma, so it is possible for values outside the range -360 degrees to +360 degrees to be reported.

### Dynamic Rx, dynamic Ry and dynamic Rz
Available at nodes, these angles define the orientation of the node relative to its static orientation. Considered as the components of a vector, $\vec{R} = (Rx, Ry, Rz)$, they define the rotation from the static orientation to the instantaneous orientation. The rotation is about the direction of $\vec{R}$ and has magnitude $|\vec{R}|$.

### Ez angle, Exy angle, Ezx angle, Ezy angle
Available at mid-segment points and line ends. The direction angles of the results point (either an end node or a mid-segment point), relative to the end axes of the nearest line end.

Ez angle is in the range 0 degrees to 180 degrees. Range jump suppression is applied to Exy angle, Ezx angle and Ezy angle, so values outside the range -360 degrees to +360 degrees might be reported.

### Twist
Available at mid-segment points. The twist per unit length experienced by the segment.

### Fluid incidence angle
Available at nodes. The angle between the direction of the principal fluid relative velocity and the line axial direction, in the range 0 degrees to 90 degrees.

### No moment azimuth, no moment declination
Available at line ends. The azimuth and declination angles, relative to global axes, of the no-moment direction $E_\mathrm{z}$ at the end, allowing for any motion of the object to which the line is connected. These results are only available if the end orientation angles are defined.

The no-moment declination is in the range 0 degrees to 180 degrees. Range jump suppression is applied to no-moment azimuth, so values outside the range -360 degrees to +360 degrees might be reported.

### End force azimuth, end force declination
Available at line ends. The azimuth and declination of the end force vector, relative to global axes.

End force declination is in the range 0 degrees to 180 degrees. Range jump suppression is applied to end force azimuth, so values outside the range -360 degrees to +360 degrees might be reported.

### End force Ez angle, end force Exy angle, end force Ezx angle, end force Ezy angle
Available at line ends. The direction angles of the end force vector, with respect to the frame of reference of the line end. These results are only available if the end orientation angles are defined.

End force Ez angle is in the range 0 degrees to 180 degrees. Range jump suppression is applied to the other 3 end force angles, so values outside the range -360 degrees to +360 degrees might be reported.

### VIV stagnation point, VIV neg separation point, VIV pos separation point
Available only at nodes that use one of the vortex tracking VIV models. The values reported are the angular positions of the stagnation and separation points.

## Cross-References
- [[Lineresults,Endloads.md|Line results: End loads]] -- end force vector and its components
- [[Linetheory,Lineendorientation.md|Line theory: Line end orientation]] -- end axes and direction angles
- [[Directionconventions.md|Direction conventions]] -- azimuth and declination conventions
- [[Lineresults,Fluidloads.md|Line results: Fluid loads]] -- principal fluid relative velocity
- [[Linedata,Endconnections.md|Line data: End connections]] -- no-moment direction definition
- [[Results,TimehistoryandXYgraphs.md|Results: Time history and XY graphs]] -- range jump suppression
- [[Vortextrackingmodels.md|Vortex tracking models]] -- VIV boundary layer stagnation/separation points
