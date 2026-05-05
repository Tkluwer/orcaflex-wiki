---
title: "3D buoys: Results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/3Dbuoys,Results.htm"
toc_path: "Modelling, data and results|3D buoys"
source_hash: "d6d7696f3f5a27dbdefa30cd86c03d51270c982f.html"
topics: [3D buoys, results, position, velocity, acceleration, dry length, wetted volume, sea surface, connection force]
entities_referenced: [3D Buoy]
concepts_referenced: [3D buoy results, sea state disturbance, buoy position, buoy velocity, buoy acceleration, dry length, wetted volume, proportion wet, sea surface Z, sea surface clearance, sea velocity, sea acceleration, connection force]
related_pages: ["3Dbuoys,Propertiesreport.md", "3Dbuoys,Data.md"]
last_ingested: "2026-05-05"
---
# 3D buoys: Results

## Summary
This page lists all available results for 3D buoy objects. Results include global position, velocity and acceleration (magnitude and global components), dry length, wetted volume, sea surface elevation and clearance, sea velocity and acceleration (water particle kinematics at the buoy position), and connection force (if the buoy is connected to other objects). Sea state disturbance effects from nearby vessels are accounted for in kinematic-dependent results.

## Key Content

If the buoy experiences sea state disturbance this will be accounted for in any results that depend on wave elevation and kinematics.

### X, Y, Z
Positions of the buoy origin, relative to global axes.

### Velocity and Acceleration
Magnitude and components (with respect to global axes) of the velocity and acceleration of the buoy.
- Velocity, GX velocity, GY velocity, GZ velocity
- Acceleration, GX acceleration, GY acceleration, GZ acceleration

### Dry Length
Length of buoy above the water surface, measured along the buoy $z$-axis. For this purpose, the $z$-extent of a 3D buoy is taken to be height/2 either side of its volume centre.

### Wetted Volume
The volume of buoy submerged below the instantaneous water surface, calculated as $\PW V$ where $\PW$ is the proportion wet and $V$ the buoy volume.

### Sea Surface Z
The global $Z$-coordinate of the sea surface directly above or below the instantaneous position of the buoy origin.

### Sea Surface Clearance
The vertical clearance from the buoy origin to the instantaneous sea surface. Negative values indicate submergence.

### Sea Velocity and Acceleration
The magnitude and components (with respect to global axes) of the water particle velocity (due to current and waves) and acceleration (due to waves) at the position of the buoy. If the buoy is above the water surface then the value at the water surface is reported.

### Connection Force
These results are only available for buoys that are connected to other objects. They report the total force applied to the buoy by the object to which it is connected, *including* structural inertia loads and added inertia loads.

- **Connection force**: magnitude.
- **Connection GX/GY/GZ force**: components in global axes directions.

## Cross-References
- [[3Dbuoys,Propertiesreport.md|3D buoys: Properties report]] -- buoy properties including statics accuracy
- [[3Dbuoys,Data.md|3D buoy data]] -- buoy data definitions
- Results,Producingresults.htm -- general results information
- Vesseltypes,SeastatedisturbanceRAOs.htm -- sea state disturbance
- 3Dbuoytheory.htm -- proportion wet calculation
