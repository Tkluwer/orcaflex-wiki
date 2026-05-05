---
title: "Winches: Wire properties"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Winches,Wireproperties.htm"
toc_path: "Modelling, data and results|Winches"
source_hash: "24fc0ddab4c131eb2827d1d5324c2195e710e0b8.html"
topics: [winches, wire properties, stiffness, damping, inertia, detailed winches]
entities_referenced: [Winch]
concepts_referenced: [winch wire stiffness, wire damping, winch inertia, force control, length control, drum rotational inertia, low inertia time step issues]
related_pages: ["Winches,Control.md", "Winches,Driveunit.md", "Winchtheory.md"]
last_ingested: "2026-05-05"
---
# Winches: Wire properties

## Summary
This page defines the physical properties of the winch wire: elastic stiffness, material damping, and (for detailed winches in force control mode) wire inertia. It provides the constitutive equations for wire tension from stiffness and damping, explains how to convert drum rotational inertia to equivalent linear inertia, and warns about the numerical consequences of setting inertia too low.

## Key Content

### Wire Stiffness
The elastic stiffness $k$ of the winch wire. The winch tension contribution from wire stiffness is:
$$t = k \epsilon$$
where $\epsilon =$ wire strain.

### Wire Damping
A dimensional stiffness-proportional material damping factor, $c$, for the winch wire. The winch tension contribution from wire material damping is:
$$t = c\, k \ODt{\epsilon}$$
where $\ODt{\epsilon} =$ wire strain rate.

**Note:** The mass of the winch wire is not modelled.

### Winch Inertia (Detailed Winches Only)
The inertia of the winch drive resists changes in the rate of pay out or haul in of the winch wire, if the winch is in **force control** mode. The winch inertia has no effect if the winch is in **length control** mode.

This is a linear, rather than rotational, inertia. To represent the rotational inertia of a winch drum, set the value for winch inertia to:
$$m = \frac{I}{r^2}$$
where $I =$ drum rotational inertia and $r =$ radius at which the wire is fed.

**Notes:**
- The winch inertia does **not** contribute to the mass of any objects to which the winch is connected and so does not **directly** resist acceleration of the connection points. (Such accelerations are resisted indirectly, through changes they cause to the winch wire path length and hence tension.) To include the true translational inertia of the winch drive, drum and wire, suitably increase the masses of the connected objects.
- Setting winch inertia to a small value (to model a low-inertia winch) can lead to very short natural periods for the winch system, requiring very short time steps and extending calculation time. To avoid this, the winch inertia can be set to zero, rather than a small value; the winch system inertia is then not modelled and the short natural periods are avoided.

## Cross-References
- [[Winches,Control.md|Winches: Control]] -- control modes
- [[Winches,Driveunit.md|Winches: Drive unit]] -- detailed winch drive unit parameters
- [[Winchtheory.md|Winch theory]] -- winch tension and inertia theory
