---
title: "Turbine results"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Turbineresults.htm"
toc_path: "Modelling, data and results|Turbines"
source_hash: "01ba3821b737f47317b42c230a7f053027bd45dc.html"
topics: [turbines, turbine-results, wind-turbines, time-history, blade-results, aerodynamics, structural-results, induction-factors, BEM]
entities_referenced: [Turbine, Line]
concepts_referenced: [coordinate-systems, direction-conventions, range-jump-suppression, rotation-sense, induction-factors, skewed-wake-correction, unsteady-aerodynamics, tower-disturbance, blade-structural-model, blade-DOFs, structural-twist, aerodynamic-coefficients, Mach-number]
related_pages: ["Turbines.md", "Turbinedata.md", "Turbinetheory,Aerodynamicload.md", "Turbinetheory,Blades.md", "Turbinetheory,Towerdisturbance.md", "Turbinedata,Bladeprofile.md", "Turbinedata,BEMandUA.md", "Turbinedata,Generator.md", "Turbinedata,Blades.md", "Turbinedata,Tower.md", "Results,Producingresults.md"]
last_ingested: "2026-05-05"
---
# Turbine results

## Summary

This page catalogues all available time-history results for the turbine object and its blades in OrcaFlex. It covers turbine-level results (position, orientation, velocity, acceleration, connection forces/moments, generator quantities, aerodynamic coefficients and loads) and blade-level results (blade pitch, root connection forces/moments, node kinematics, structural results such as tension/shear/bend moment/curvature/twist/torque, aerodynamic results such as induction factors, lift/drag coefficients, inflow angles, and clearance results). The page includes a warning about double precision logging for stiff turbine blades.

## Key Content

> **Warning:** Turbines blades are relatively stiff; if blade internal load results are of interest, double precision logging should be enabled.

For general information on selecting and producing results, see the producing results topic.

## Turbine results

### X, Y, Z

The position, relative to global axes, of a user-specified point $\vec{p}$ on the turbine. The point $\vec{p}$ is given in turbine local coordinates; if $\vec{p}=(0,0,0)$ then the position and orientation reported are those of the turbine origin.

### Dynamic x, dynamic y and dynamic z

The position of the user-specified point $\vec{p}$ on the turbine, relative to the static position of $\vec{p}$, and with respect to the static orientation of the turbine. By static position and static orientation we mean the position and orientation in the model's static state. So, if $\vec{p}_\textrm{inst}$ is the instantaneous position, and $\vec{p}_\textrm{static}$ is the static position, then these results report $\vec{p}_\textrm{inst} - \vec{p}_\textrm{static}$ with respect to the turbine's static axis directions.

### Azimuth, declination, gamma

These angles define the orientation of the turbine axes relative to global axes, with gamma defined as for line ends. Declination is in the range 0 to 180 degrees. Range jump suppression is applied to the azimuth and gamma angles, so values outside the range -360 to +360 degrees might be reported.

### Dynamic Rx, dynamic Ry and dynamic Rz

The orientation of the turbine relative to its static orientation. Considered as a vector, $\vec{R} = (Rx, Ry, Rz)$ defines the rotation from the static orientation to the instantaneous orientation. The rotation is about the direction of the vector $\vec{R}$, and has magnitude $\lvert\vec{R}\rvert$.

### Velocity, GX velocity, GY velocity, GZ velocity, Acceleration, GX acceleration, GY acceleration, GZ acceleration

The magnitude and components of the velocity and acceleration of the turbine, relative to earth and with respect to the global axes, at the user-specified point $\vec{p}$ on the turbine.

### x velocity, y velocity, z velocity, x acceleration, y acceleration, z acceleration

The components of the velocity and acceleration of the turbine, relative to earth and with respect to the turbine axes, at the user-specified point $\vec{p}$ on the turbine.

### Angular velocity, x angular velocity, y angular velocity, z angular velocity, Angular acceleration, x angular acceleration, y angular acceleration, z angular acceleration

The magnitude and components of the angular velocity and acceleration of the turbine, relative to earth and with respect to the turbine axes.

### Connection force

The magnitude of the total force applied to the turbine by the object to which it is connected, including structural inertia loads.

### Connection GX force, connection GY force, connection GZ force

The components, in the global axes directions, of the total force applied to the turbine by the object to which it is connected, including structural inertia loads.

### Connection Lx force, connection Ly force, connection Lz force

The components, in the local turbine axes directions, of the total force applied to the turbine by the object to which it is connected, including structural inertia loads.

### Connection moment

The magnitude of the total moment applied to the turbine by the object to which it is connected, including structural inertia loads.

### Connection GX moment, connection GY moment, connection GZ moment

The components, in the global axes directions, of the total moment applied to the turbine by the object to which it is connected, including structural inertia loads.

### Connection Lx moment, connection Ly moment, connection Lz moment

The components, in the local turbine axes directions, of the total moment applied to the turbine by the object to which it is connected, including structural inertia loads.

### Generator angular velocity

The angular velocity, about the turbine's $z$-axis, in the direction of the rotation sense, of the generator shaft relative to the turbine.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Generator torque

The torque, i.e. the moment about the turbine's $z$-axis, in the direction of the rotation sense, applied to the generator shaft by the generator.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Generator power

The power, calculated as $-1 \times \text{generator angular velocity} \times \text{generator torque}$.

### High speed shaft torque

The torque, i.e. the moment about the turbine's $z$-axis, in the direction of the rotation sense, on the high speed shaft. This differs from the generator torque by the generator's inertial load. The torque is defined to be that applied from the generator side to the rotor side.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Main shaft angular velocity

The angular velocity, about the turbine's $z$-axis, in the direction of the rotation sense, of the rotor relative to the turbine.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Main shaft torque

The torque, i.e. the moment about the turbine's $z$-axis, in the direction of the rotation sense, on the main shaft. This differs from the high speed shaft torque due to the generator's gear ratio. The torque is defined to be that applied from the generator side to the rotor side.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Rotor angle

The angle of the blade 1 root $z$-axis, in the direction of the rotation sense, projected onto the turbine $xy$-plane, relative to the turbine $x$-axis and about the turbine $z$-axis. Reported in the range 0 to 360 degrees.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Disc x relative velocity, disc y relative velocity, disc z relative velocity

The components, in the local turbine axes directions, of the mean disturbed wind velocity, evaluated over all blade segments.

### Skew angle

The skew angle, $\chi_0$, calculated as the angle between the mean disturbed wind velocity direction, evaluated over all blade segments, and the turbine's $z$-axis.

### Induction weight

Weighting used to scale the induction factors.

### Rotor aero Lx force, rotor aero Ly force, rotor aero Lz force, Rotor aero Lx moment, rotor aero Ly moment, rotor aero Lz moment

The components, in the local turbine axes directions, of the net aerodynamic load relative to the turbine frame.

> **Note:** To calculate the net load acting at the turbine frame, as a result of the aerodynamic loading distributed over the blade segments, it is necessary to assume the rotor is instantaneously a rigid body.

### Rotor aero power

The aerodynamic power, calculated as $\text{main shaft angular velocity} \times \text{rotor aero Lz moment}$.

### Rotor swept area

The instantaneous swept area, calculated as $\pi \times r\urm{x}^2$, where $r\urm{x}$ is the largest nodal displacement from the turbine origin (when projected onto the turbine $xy$-plane), evaluated over all nodes.

### Rotor aero Ct

The aerodynamic thrust coefficient, calculated as
\begin{equation}
    \frac{\text{rotor aero Lz force}}{\frac{1}{2} \rho \times  \text{rotor swept area} \times (\text{disc z relative velocity})^2}
\end{equation}

### Rotor aero Cp

The aerodynamic power coefficient, calculated as
\begin{equation}
    \frac{\text{rotor aero power}}{\frac{1}{2} \rho \times  \text{rotor swept area} \times (\text{disc z relative velocity})^3}
\end{equation}

### Hub relative velocity

The magnitude of the wind velocity, measured at the hub (i.e. the turbine frame origin), and relative to the hub.

### GX hub relative velocity, GY hub relative velocity, GZ hub relative velocity

The components, in the global axes directions, of the wind velocity, measured at the hub (i.e. the turbine frame origin), and relative to the hub.

### x hub relative velocity, y hub relative velocity, z hub relative velocity

The components, in the local turbine axes directions, of the wind velocity, measured at the hub (i.e. the turbine frame origin), and relative to the hub.

## Blade results

For a blade result you must specify, on the results form, the **blade** number and, for some results, the **position** on the blade at which you want the result reported. The position may be at one end of the blade, either end A (the root) or end B (the tip); or it may be in between and defined by **arc length** along the blade, measured from zero at end A.

> **Note:** The actual arc length at which blade results are reported might not correspond precisely to the specified value. OrcaFlex reports results for the nearest appropriate result position.

### Blade pitch

The angle between the blade's fitting frame, which is fixed relative to the hub, and its root frame, which can be offset by an initial pitch and subject to pitch control in dynamics.

> **Note:** For a conventional turbine, with clockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Root connection force

The magnitude of the total force applied to the blade root by the hub, including structural inertia loads.

### Root connection GX force, root connection GY force, root connection GZ force

The components, in the global axes directions, of the total force applied to the blade root by the hub, including structural inertia loads.

### Root connection Ex force, root connection Ey force, root connection Ez force

The components, in the local blade fitting frame axes directions, of the total force applied to the blade root by the hub, including structural inertia loads.

### Root connection moment

The magnitude of the total moment applied to the blade root by the hub, including structural inertia loads.

### Root connection GX moment, root connection GY moment, root connection GZ moment

The components, in the global axes directions, of the total moment applied to the blade root by the hub, including structural inertia loads.

### Root connection Ex moment, root connection Ey moment, root connection Ez moment

The components, in the local blade fitting frame axes directions, of the total moment applied to the blade root by the hub, including structural inertia loads.

### Node X, node Y and node Z

Available at blade nodes. The global coordinates of the selected node.

### Node azimuth, node declination, node gamma

Available at blade nodes. These angles report the local orientation of the node structural frame relative to global axes. The gamma angle is defined as for line ends. Declination is in the range 0 to 180 degrees. Range jump suppression is applied to azimuth and gamma, so it is possible for values outside the range -360 to +360 degrees to be reported.

### Node velocity, Node GX velocity, Node GY velocity, Node GZ velocity, Node acceleration, Node GX acceleration, Node GY acceleration, Node GZ acceleration

Available at blade nodes. The magnitude and components (in the global axes directions) of the velocity and acceleration of the node, relative to earth.

### Node x velocity, Node y velocity, Node z velocity, Node x acceleration, Node y acceleration, Node z acceleration

Available at blade nodes. The components (in the node structural frame) of the velocity and acceleration of the node, relative to earth.

### Node angular velocity, Node x angular velocity, Node y angular velocity, Node z angular velocity, Node angular acceleration, Node x angular acceleration, Node y angular acceleration, Node z angular acceleration

Available at blade nodes. The magnitude and components of the angular velocity and acceleration of the node, with respect to the node structural frame.

### Tension

Available if the blade DOFs are **free**, at mid-segment points and ends. The structural force along the blade's neutral axis. Positive values denote tension, negative values compression.

### Shear force, x shear force, y shear force

Available if blade DOFs are free, at mid-segment points and ends. The magnitude of the structural force normal to the blade axis and its local components. At end A, components are reported in the root node structural frame axes directions. At end B, i.e. the tip, the shear is always zero. At mid-segment, components are reported in the mid-segment frame axes directions.

### Bend moment, x bend moment, y bend moment

Available if blade DOFs are free, at mid-segment points and ends. The magnitude of bend moment and its local components. At end A, components are reported in the root node structural frame axes directions. At end B, i.e. the tip, the moment is always zero. At mid-segment, components are reported in the mid-segment frame axes directions.

### Curvature, x curvature, y curvature

Available if blade DOFs are free, at mid-segment points and ends. The magnitude of curvature and its local components. At end A, components are reported in the root node structural frame axes directions. At end B, i.e. the tip, the curvature is always zero. At mid-segment, components are reported in the mid-segment frame axes directions.

### Twist

Available if blade DOFs are free, at mid-segment points. The twist per unit length experienced by the *segment*, i.e. the additional twisting, due to the presence of torque, beyond the user-specified structural twist.

### Torque

Available if blade DOFs are free, at mid-segment points and ends. The component of structural moment about the blade axis.

### Axial induction factor, tangential induction factor

Available at mid-segment points. The axial and tangential induction factors. These factors could have been subject to induction scaling.

### Skewed axial induction factor

Available at mid-segment points. The axial induction factor corrected for wake skew. This factor could have been subject to induction scaling.

### Undisturbed x relative velocity, undisturbed y relative velocity

Available at mid-segment points. The components of the undisturbed flow velocity, relative to the aerodynamic centre. Components are reported in the nominal rotor plane frame axes directions.

### Disturbed x relative velocity, disturbed y relative velocity

Available at mid-segment points. The components of the disturbed wind velocity, relative to the aerodynamic centre. Components are reported in the nominal rotor plane frame axes directions.

### Cl, Cd, Cm

Available at mid-segment points. The lift, drag, and moment coefficients respectively. If a UA model is selected, the modified unsteady coefficients are reported.

### Lift per unit length, drag per unit length, pitching moment per unit length

Available at mid-segment points. The lift force, drag force and pitching moment, per unit length, acting at the aerodynamic centre.

### Phi

Available at mid-segment points. The local inflow angle.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Alpha

Available at mid-segment points. The incidence angle or angle of attack.

> **Note:** For a turbine with anticlockwise rotation sense, this does not obey the usual OrcaFlex right-handed convention.

### Tower clearance

Available if the tower influence is not **none**, at mid-segment points. Calculated as the distance between the blade segment's aerodynamic centre and its point of closest approach on the tower's axis, minus the tower's radius at the point of closest approach.

> **Note:** The tower clearance result does **not** account for the cross-sectional extent of the blade itself.

### Line clearance

Available if the model includes lines, at mid-segment points and ends. The shortest distances between the blade segment, or end, and the segments of lines in the model. The distance is the shortest distance between the blade segment's *axis*, or end node, and the outer edges of the line segments. The results selection form lets you choose how to report clearances:

- from the blade to all other lines
- from the blade to a specified line.

> **Note:** The line clearance result does **not** account for the cross-sectional extent of the blade itself.

### In plane deflection and out of plane deflection

Available if blade DOFs are free, at blade nodes. The *deflection* is defined to be the node's position relative to its unstressed position. Its component in the turbine's $z$-axis direction, is reported as the *out of plane deflection*. Its component normal to both the turbine's $z$-axis direction and the blade's pitch axis, is reported as the *in plane deflection*.

### UA weight

Available at mid-segment points. For large angles of attack, or low inflow velocities, the UA models might become invalid. In such cases, the steady and unsteady aerofoil coefficients are blended using this weighting. If the UA weight is 1, the unsteady coefficients are used unblended. If the UA weight is 0, the steady coefficients are used unblended.

### Mach number

Available at mid-segment points. The local Mach number.

## Cross-References

- Producing results: links to `Results,Producingresults.htm`
- Coordinate systems / global axes: links to `Coordinatesystems.htm`
- Direction conventions (azimuth, declination): links to `Directionconventions.htm#DirectionConventionsAzmDec`
- Line end orientation (gamma definition): links to `Linetheory,Lineendorientation.htm`
- Range jump suppression: links to `Results,TimehistoryandXYgraphs.htm#RangeJumpSuppression`
- Rotation sense: links to `Turbinedata.htm#RotationSense`
- Hub reference: links to `Turbines.htm#DefiningATurbine`
- Blade ends: links to `Turbines.htm#TurbineBladeEnds`
- Fitting frame / blade definition: links to `Turbines.htm#DefiningATurbine`
- Blade root frame: links to `Turbinetheory,Blades.htm#TurbineBladeRootFrame`
- Node structural frames: links to `Turbinetheory,Blades.htm#NodeStructuralFrames`
- Mid-segment frame: links to `Turbinetheory,Blades.htm`
- Initial pitch: links to `Turbinedata,Blades.htm#TurbineInitialPitch`
- Blade DOFs: links to `Turbinedata,Blades.htm#TurbineBladeDOFs`
- Structural twist: links to `Turbinedata,Bladeprofile.htm#TurbineBladeProfileStructuralTwist`
- Aerodynamic centre: links to `Turbinedata,Bladeprofile.htm#TurbineBladeProfileAerodynamicCentre`
- Nominal rotor plane: links to `Turbinetheory,Aerodynamicload.htm#NominalRotorPlane`
- Aerodynamic loading: links to `Turbinetheory,Aerodynamicload.htm`
- Induction factors: links to `Turbinetheory,Aerodynamicload.htm#InductionFactors`
- Induction scaling: links to `Turbinetheory,Aerodynamicload.htm#TurbineInductionScaling`
- Skewed wake correction: links to `Turbinetheory,Aerodynamicload.htm#SkewedWakeCorrection`
- UA models: links to `Turbinetheory,Aerodynamicload.htm#UA`
- UA model selection: links to `Turbinedata,BEMandUA.htm#UAModel`
- Inflow direction: links to `Turbinetheory,Aerodynamicload.htm#InflowDirection`
- Local inflow angle: links to `Turbinetheory,Aerodynamicload.htm#CalculatingTheInductionFactors`
- Wing type incidence angle: links to `Turbinetheory,Aerodynamicload.htm#TurbineWingTypeIncidenceAngle`
- Mach number: links to `Turbinetheory,Aerodynamicload.htm#MachNumber`
- Tower disturbance: links to `Turbinetheory,Towerdisturbance.htm#TowerDisturbance`
- Tower data: links to `Turbinedata,Tower.htm`
- Tower influence: links to `Turbinedata,Tower.htm`
- Generator inertia: links to `Turbinedata,Generator.htm#TurbineGeneratorInertia`
- Generator gear ratio: links to `Turbinedata,Generator.htm#TurbineGeneratorGearRatio`
- Double precision logging: links to `Generaldata,Logging.htm`
- Right-handed convention: links to `Coordinatesystems.htm`
