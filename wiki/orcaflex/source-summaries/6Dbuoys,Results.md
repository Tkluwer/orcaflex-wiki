---
title: "6D buoys: Results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/6Dbuoys,Results.htm"
toc_path: "Modelling, data and results|6D buoys"
source_hash: "606f94ca1114f95ae5cf1df4f199b57694e8654a.html"
topics: [6d-buoy, results, position, orientation, velocity, acceleration, sea-state, forces, moments, connection-loads, applied-loads, morison-elements, supports, slam, wings]
entities_referenced: ["6D Buoy", "Morison Element", "Support", "Wing", "Vessel", "Line"]
concepts_referenced: ["position results", "orientation results", "velocity results", "acceleration results", "sea state results", "connection loads", "applied loads", "solid contact forces", "Morison element results", "support results", "slam loads", "wing results", "range jump suppression", "sea state disturbance", "azimuth and declination", "Coulomb friction"]
related_pages: ["6Dbuoys.md", "6Dbuoys,Commondata.md", "6Dbuoys,Lumpedbuoyproperties.md", "6Dbuoys,Sparbuoyandtowedfishproperties.md", "6Dbuoys,Wings.md", "6Dbuoys,Appliedloads.md", "6Dbuoytheory,Slamforce.md", "6Dbuoytheory,Contactforces.md"]
last_ingested: "2026-05-05"
---
# 6D buoys: Results

## Summary
This page documents all available results for 6D buoy objects in OrcaFlex. Results are organised into eight categories: position and orientation, velocity and acceleration, sea state, force and moment, Morison element, support, slam load, and wing results. Most position-dependent results are reported at a user-specified point $\vec{p}$ on the buoy in local coordinates, with the buoy origin corresponding to $\vec{p}=(0,0,0)$. The page covers dynamic (relative to static state) variants, global vs. local axis reporting, sea state quantities including dry length and wetted volume, connection and applied load reporting, and detailed Morison element, support, slam, and wing output.

## Key Content

### Position and Orientation Results

#### X, Y and Z
The position, relative to global axes, of a user-specified point $\vec{p}$ on the buoy. The point $\vec{p}$ is given in buoy local coordinates; if $\vec{p}=(0,0,0)$ then the position and orientation reported are those of the buoy origin.

#### Dynamic x, Dynamic y and Dynamic z
The position of the user-specified point $\vec{p}$ on the buoy, relative to the static position of $\vec{p}$, and with respect to the static orientation of the buoy. By static position and static orientation we mean the position and orientation in the model's static state. So, if $\vec{p}_\textrm{inst}$ is the instantaneous position, and $\vec{p}_\textrm{static}$ is the static position, then these results report $\vec{p}_\textrm{inst} - \vec{p}_\textrm{static}$ with respect to the buoy's static axis directions.

#### Rotation 1, Rotation 2 and Rotation 3
Define the orientation of the buoy relative to global axes.

Rotation 2 is in the range -90deg to +90deg. Range jump suppression is applied to rotation 1 and rotation 3, so values outside the range -360deg to +360deg might be reported.

#### Dynamic Rx, Dynamic Ry and Dynamic Rz
The orientation of the buoy relative to its static orientation. Considered as a vector, $\vec{R} = (Rx, Ry, Rz)$ defines the rotation from the static orientation to the instantaneous orientation. The rotation is about the direction of the vector $\vec{R}$, and has magnitude $\lvert\vec{R}\rvert$.

#### Azimuth, Declination
The azimuth and declination of the local $z$-axis.

### Velocity and Acceleration Results

#### Velocity, GX Velocity, GY Velocity, GZ Velocity, Acceleration, GX Acceleration, GY Acceleration, GZ Acceleration
The magnitude and components of the velocity and acceleration of the buoy, relative to earth and with respect to global axes, at the user-specified point $\vec{p}$ on the buoy.

#### x Velocity, y Velocity, z Velocity, x Acceleration, y Acceleration, z Acceleration
The components of the velocity and acceleration of the buoy, relative to earth and with respect to buoy axes, at the user-specified point $\vec{p}$ on the buoy.

#### Angular Velocity, x Angular Velocity, y Angular Velocity, z Angular Velocity, Angular Acceleration, x Angular Acceleration, y Angular Acceleration, z Angular Acceleration
The magnitude and components of the angular velocity and acceleration of the buoy, relative to earth and with respect to buoy axes.

#### Acceleration rel. g, x Acceleration rel. g, y Acceleration rel. g, z Acceleration rel. g
The magnitude and components, in buoy axes directions, of the acceleration of the user-specified point $\vec{p}$ on the buoy, relative to the vertically downwards acceleration due to gravity.

This relative acceleration can be thought of as the acceleration of the point $\vec{p}$ relative to the free-falling state, and corresponds to the acceleration which would be reported by an accelerometer attached to the buoy at $\vec{p}$ (since an accelerometer reading of zero corresponds to free-falling), with its measurement directions aligned with the buoy local axes directions.

### Sea State Results

If the buoy experiences sea state disturbance, this will be accounted for in the sea state results.

#### Dry Length
The length of buoy above the instantaneous water surface, calculated as follows:

- For a **lumped buoy**, this is $(1 - \PW)h$ where $\PW$ is the proportion wet and $h$ the buoy height.
- For a **spar buoy** it is the sum of the dry lengths of each of its cylinders, where the dry length of an individual cylinder is calculated as (cylinder length) $\times$ (cylinder volume above surface) / (cylinder total volume).

#### Wetted Volume
The volume of buoy submerged below the instantaneous water surface, calculated as follows:

- For a **lumped buoy**, this is $\PW V$ where $\PW$ is the proportion wet and $V$ the buoy volume.
- For a **spar buoy** it is the sum of the wetted volumes of each of its cylinders.

The remaining sea state results are reported at the user-specified point $\vec{p}$ on the buoy.

#### Sea Surface Z
The global $Z$ coordinate of the instantaneous sea surface directly above or below $\vec{p}$.

#### Sea Surface Clearance
The vertical clearance from $\vec{p}$ to the instantaneous sea surface. Negative values indicate submergence.

#### Sea Velocity, Sea X Velocity, Sea Y Velocity, Sea Z Velocity, Sea Acceleration, Sea X Acceleration, Sea Y Acceleration, Sea Z Acceleration
The magnitude and global $X$, $Y$ and $Z$ components of the water particle velocity (due to current and waves) and acceleration (due to waves) at $\vec{p}$. If $\vec{p}$ is above the water surface then the value at the water surface is reported.

### Force and Moment Results

#### Connection Force, Connection Moment, Connection x Force, Connection y Force, Connection z Force, Connection x Moment, Connection y Moment, Connection z Moment
These connection load results are only available for buoys that are connected to other objects. They report the total force and moment applied to the buoy by the object to which it is connected, *including* structural inertia loads and added inertia loads.

**Connection force** and **connection moment** report the magnitudes of the connection loads. The $x$, $y$ and $z$ results report the components of the connection force and moment in the local buoy axes directions. The moments given are moments about the buoy origin.

Note that these connection force and moment results include the structural and added inertial load on the buoy due to any acceleration of the parent object to which it is connected. This means that these results can be used for sea fastening calculations, by using a 6D buoy to represent the object to be fastened and connecting it to a vessel. The connection force and moment include the weight of the buoy and the inertial loads due to the vessel acceleration. Note that if the vessel motion is given by a time history then the time history interpolation method used is important since it affects the calculation of vessel acceleration and hence the inertial load.

#### Applied Force, Applied Moment, Applied Lx Force, Applied Ly Force, Applied Lz Force, Applied Lx Moment, Applied Ly Moment, Applied Lz Moment
The sum of all the local and global applied loads, reported in the local buoy axes directions.

#### Solid Contact Force, Solid Contact Lx Force, Solid Contact Ly Force, Solid Contact Lz Force
The magnitude and components, in local buoy axes directions, of the force due to contact with elastic solids.

### Morison Element Results

Morison element results are available for the buoy if it has one or more Morison elements. The results (other than the summed results) are specific to an individual element, chosen by its number. Segment results are reported at a user-specified arc length.

#### Morison Elements Force and Moment
The magnitude and components (in buoy axes directions and at the buoy origin) of the sum of the loads on the buoy due to all of its Morison elements.

#### Morison Element Drag Force
The magnitude and components (in buoy axes directions) of the total drag force on an individual Morison element.

#### Morison Element Fluid Inertia Force
The magnitude and components (in buoy axes directions) of the total fluid inertia force on an individual Morison element.

#### Morison Element Segment Proportion Wet
The proportion of a Morison element segment that is submerged in the sea. The value is in the range 0 to 1, a value of 0 meaning no submersion and 1 meaning completely submerged.

#### Morison Element Segment Relative Velocity
The magnitude and components (in element axes directions) of the relative fluid velocity for a Morison element segment.

#### Morison Element Segment Drag Coefficient
The components (in element axes directions) of the drag coefficient for a Morison element segment.

#### Morison Element Segment Drag Force
The magnitude and components (in element axes directions) of the drag force, per unit length, applied to a Morison element segment.

#### Morison Element Segment Fluid Inertia Force
The magnitude and components (in element axes directions) of the fluid inertia force, per unit length, applied to a Morison element segment.

### Support Results

Support results are available for the buoy if it has one or more supports. The results (other than the summed results) are specific to an individual support, chosen by its number. The **support contact clearance**, **support contact arc length**, **support lift out** and **support off end contact distance** results also allow a supported line to be selected, in which case the result is specific to that supported line; alternatively for those results, *(all supported lines)* may be selected to report the result across all lines supported by the buoy.

#### Support Reaction Force
The magnitude and components (in support axes directions) of the reaction load on the support due to contact between the support and the supported line(s).

#### Support Contact Clearance
The minimum distance between the contact surfaces of the support cylinders and the supported line spline. If *(all supported lines)* is chosen, then the minimum contact clearance across all supported lines is reported. If the result is negative it means one or more of the supported lines has penetrated one or more of the support cylinders and the result represents the greatest penetration. If the point of closest approach on the supported line spline(s) falls more than one support cylinder radius beyond either end of the supported line(s), this result is not available: see the **support off end contact distance** result.

#### Support Contact Arc Length
The arc length along the selected supported line at which contact with the support occurs. For a support that has more than one support cylinder, it is the arc length of the point of contact with the smallest **support contact clearance**. A negative value indicates that the support cylinder is beyond the end of the supported line, but by less than the support cylinder radius. If the point(s) of closest approach on the supported line spline are beyond the end of the supported line by more than one support cylinder radius, then there is no contact and this result is not available.

A supported line must be specified to obtain values for this result -- contact arc length for *(all supported lines)* is not available.

#### Support Lift Out
The maximum distance, in the support z direction, from the support position to the point of closest approach on the supported line(s) spline axis. If *(all supported lines)* is selected, the maximum lift out over all supported lines is reported. If the point of closest approach on the supported line spline falls beyond the end of the supported line by more than one support cylinder radius, this result is not available.

Essentially this result gives the distance, in the support $z$ axis direction, by which the supported line axis has lifted away from the support position.

#### Max Support Lift Out
The maximum **support lift out** across all of the buoy's supports.

#### Support Off End Contact Distance
If the supported line is in contact with a support cylinder at a point beyond the support cylinder's ends this result reports the distance from the end of the support cylinder to the point of closest approach on the axis of the support cylinder. If the support has multiple support cylinders, and more than one of them is in contact with the supported line, then the maximum off-end contact distance across all these cylinders is reported. If *(all supported lines)* is specified, then the maximum off-end contact distance over all supported lines is reported. If none of the support cylinders and specified supported line(s) are in contact, or all the points of contact on the support cylinders are within the length of the support cylinders, this result is zero.

This enables you to check for the potential escape of support lines from their supports; the support cylinders are drawn with finite length but for the purpose of contact they are assumed to have infinite axial extent, so it is possible that the supported line is being contained by a non-physical part of the support.

#### Max Support Off End Contact Distance
The maximum **support off end contact distance** across all of the buoy's supports.

#### Supports Force, Supports Moment
The magnitude and components (in buoy axes directions and at the buoy origin) of the sum of *all* the reaction loads and resulting moments on the buoy's supports. These results are the only support results which are *not* specific to an individual support, but are summed over all supports.

### Slam Load Results

These results are only available for 6D lumped buoys that have non-zero slam area and slam coefficient and for spar buoys and towed fish that have a non-zero slam coefficient.

#### Slam Force, Slam GX Force, Slam GY Force, Slam GZ Force
Slam force reports the total instantaneous slamming load experienced as the body enters or exits the water. Slam force acts in the direction normal to the water surface. The $GX$, $GY$ and $GZ$ results give components of the total slam load in the global axes directions.

#### Slam GX Moment, Slam GY Moment, Slam GZ Moment
The components in global axes directions of the moment of the slam force about the body reference origin.

### Wing Results

If the 6D buoy has wings attached then for each wing the following results are available.

#### Wing X, Wing Y, Wing Z
The position of the wing origin, relative to global axes.

#### Wing Azimuth, Declination and Gamma
The orientation angles of the wing, relative to the buoy.

#### Lift, Drag, Moment
The lift force, drag force and drag moment applied to the wing.

The lift force is applied at 90deg to the relative flow direction. Positive values mean a force trying to push the wing towards its positive side, negative values towards its negative side.

The drag force is applied in the relative flow direction and is always positive.

The drag moment is applied about the line that is in the wing plane and at 90deg to the relative flow direction. Positive values are moments trying to turn the wing to bring the wing y-axis $W\urm{y}$ to point along the relative flow direction; negative values are moments trying to turn the wing the opposite way.

For the purposes of reporting these results we use the concept of the *principal fluid* affecting the wing and report only the load on the wing due to the principal fluid, defined as follows:

1. If the proportion dry $1{-}\PW\gt 0.5$ and wind loads on wings are included, then the principal fluid is the air.
2. Otherwise the principal fluid is the sea

#### Incidence Angle
The angle, $\alpha$, that the relative flow vector makes with the plane of the wing, in the range -90deg to +90deg. Positive values mean that the flow is towards the positive side of the wing (i.e. hitting the negative side) and negative values mean that the flow is towards the negative side of the wing (i.e. hitting the positive side).

The value reported is with respect to the *principal fluid* affecting the wing.

#### Beta Angle
The angle $\beta$ of the relative flow direction, measured in the wing plane. More specifically, it is the angle between wing x-axis $W\urm{x}$ and the projection of the relative flow vector onto the wing plane, measured positive towards $W\urm{z}$. Angle $\beta{=}0$ means that this projection is in the $W\urm{x}$ direction, 90deg means it is along $W\urm{z}$ and -90deg means it is in the negative $W\urm{z}$ direction.

The value reported is with respect to the *principal fluid* affecting the wing.

Range jump suppression is applied to the beta angle, so values outside the range -360deg to +360deg might be reported.

## Cross-References

- [[6Dbuoys.md]] -- 6D buoy overview and buoy types
- [[6Dbuoys,Commondata.md]] -- common data including connection and initial position/attitude
- [[6Dbuoys,Lumpedbuoyproperties.md]] -- lumped buoy geometry, volume, height, slam data
- [[6Dbuoys,Sparbuoyandtowedfishproperties.md]] -- spar buoy and towed fish geometry
- [[6Dbuoys,Wings.md]] -- wing modelling, wing axes, proportion wet
- [[6Dbuoys,Appliedloads.md]] -- applied loads data
- [[6Dbuoytheory,Slamforce.md]] -- slam force theory
- [[6Dbuoytheory,Contactforces.md]] -- contact force theory
- [[6Dbuoys,Wingdata.md]] -- wing data including orientation angles
- Results,Producingresults.htm -- general results selection and production (not yet ingested)
- Coordinatesystems.htm -- global and local coordinate systems (not yet ingested)
- Directionconventions.htm -- azimuth and declination conventions (not yet ingested)
- Results,TimehistoryandXYgraphs.htm -- range jump suppression details (not yet ingested)
- Vesseltypes,SeastatedisturbanceRAOs.htm -- sea state disturbance (not yet ingested)
- 6Dbuoytheory,Overview.htm -- buoyancy theory, proportion wet, wetted volumes (not yet ingested)
- Morisonelements.htm -- Morison element modelling and submersion (not yet ingested)
- Supports,Modelling.htm -- support modelling, contact model, support cylinders (not yet ingested)
- Supports,Data.htm -- support data including geometry specification (not yet ingested)
- Supports,Supporttypedata.htm -- support type geometry and multiple cylinders (not yet ingested)
- Objectconnections.htm -- object connection types (not yet ingested)
- Environment,Winddata.htm -- wind loads on wings (not yet ingested)
- Vesseldata,Timehistory.htm -- time history interpolation and acceleration (not yet ingested)
