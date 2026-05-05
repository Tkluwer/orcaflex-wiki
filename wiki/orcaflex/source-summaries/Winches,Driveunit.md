---
title: "Winches: Drive unit"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Winches,Driveunit.htm"
toc_path: "Modelling, data and results|Winches"
source_hash: "ced9306ef83a7ad48fac02751eeaf2cc9efa6a53.html"
topics: [winches, drive unit, detailed winches, deadband, stiffness, damping, drag, length control, force control]
entities_referenced: [Winch]
concepts_referenced: [winch drive unit, length control, force control, deadband, winch stiffness, winch damping, winch drag, hydraulic accumulators, constant tension winches, constant speed winches]
related_pages: ["Winches,Control.md", "Winches,Wireproperties.md", "Winchtheory.md"]
last_ingested: "2026-05-05"
---
# Winches: Drive unit

## Summary
This page describes the drive unit parameters for **detailed winches only**. It distinguishes length control (for constant-speed winches) from force control (for nominally constant-tension winches). Four tunable parameters are documented for force control mode: deadband, stiffness, damping (linear coefficients $c\urm{i}$, $c\urm{o}$), and drag (quadratic coefficients $d\urm{i}$, $d\urm{o}$). Each models aspects of real-world winch hydraulic drive behaviour.

## Key Content

**Note:** The drive unit data apply to detailed winches only.

### Winch Drive
The winch drive controls the winch wire in one of two control mode classes:

1. **Length control**: appropriate for a *constant speed* winch. Winch tension depends on the unstretched length of wire out and the wire stiffness and damping properties.
2. **Force control**: for modelling a (nominally) *constant tension* winch. Because such winches often deviate from the constant tension ideal, facilities are provided for modelling deadband, stiffness, damping, and drag.

### Deadband
A deadband of +/- this value is applied to the winch drive force between hauling in and paying out the winch.

### Stiffness
This can be used to model, for example, winch hydraulic accumulators. It is the rate at which the zero-velocity winch force (the drive force applied when the winch is neither hauling in nor paying out) varies with the total unstretched length of winch wire paid out.

### Damping
These terms represent damping in a winch's hydraulic drive system. They are linear damping coefficients $c\urm{i}$, $c\urm{o}$, giving rise to a damping force proportional to haul-in or payout velocity respectively.

### Drag
These terms represent drag in a winch's hydraulic drive system. They are quadratic drag coefficients $d\urm{i}$, $d\urm{o}$, giving a drag force proportional to haul-in/payout velocity squared respectively.

## Cross-References
- [[Winches,Control.md|Winches: Control]] -- control modes overview
- [[Winches,Wireproperties.md|Winches: Wire properties]] -- wire stiffness, damping, inertia
- [[Winchtheory.md|Winch theory]] -- drive-force algorithm with tension-controlled winch model
- [[Winches.md|Winches]] -- types of winches (simple vs detailed)
