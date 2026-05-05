---
title: "Winches: Control"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Winches,Control.htm"
toc_path: "Modelling, data and results|Winches"
source_hash: "85aca3b68ef5be57a12e2af0ebaabaf90c7e544b.html"
topics: [winches, control, length control, tension control, statics, dynamics, stage control]
entities_referenced: [Winch]
concepts_referenced: [winch control modes, length control, tension control, specified length, specified payout, specified payout rate, length at stage end, specified tension, specified tension change, tension rate of change, whole simulation control, by-stage control, statics control]
related_pages: ["Winches,Driveunit.md", "Winches,Wireproperties.md", "Winches,Results.md", "Winches.md", "Winches,Data.md", "Winchtheory.md"]
last_ingested: "2026-05-05"
---
# Winches: Control

## Summary
This page catalogues the winch control modes available in OrcaFlex. Winches can operate under two broad classes: length control and tension control. Within each class there are several specific modes, applicable differently to statics, whole-simulation control, and stage-by-stage control. The page also explains the two control types and their constraints.

## Key Content

### Control Mode
Broadly, two classes: *length* control and *tension* control. For length-controlled winches, knowing the winch wire length allows calculation of tension at any time; for tension-controlled, the corresponding length can be determined.

#### Length Control Modes
1. **Specified length**: the winch drive is locked; associated value is the unstretched length of winch wire out. Only available for statics.
2. **Specified payout**: the unstretched *length* of wire to be paid out (positive) or hauled in (negative), at a constant rate. Zero keeps length constant.
3. **Specified payout rate**: the *rate* at which wire is paid out (positive) or hauled in (negative).
4. **Specified payout rate change**: the *change in the payout rate*. Typically results in smoother responses than specified payout or specified payout rate.
5. **Length at stage end**: the length of the winch *at the end of the given stage*.

#### Tension Control Modes
1. **Specified tension**: the *actual* tension for simple winches; the *target* tension for detailed winches, for which the drive-force algorithm models characteristics of real-world constant-tension winches.
2. **Specified tension change**: the change in tension (target tension for detailed winches) over the stage or simulation. Set to zero to keep constant nominal tension.
3. **Specified tension rate of change**: the rate of change in tension (target tension for detailed winches).

**Note:** Tension-control changes are applied instantly at the start of each stage. This can apply a shock load which may, if it is large, affect the stability of the simulation.

### Control Type
Winch control mode may be set by **whole simulation** or by individual **stage**.

#### Whole Simulation
Only available control modes: **specified payout rate** and **specified tension**. The payout rate or tension can be constant, vary with simulation time (variable data), or be given by an external function.

#### By Stage
For each simulation stage, choose from the winch control modes listed above. This enables switching between different control modes during a simulation (e.g. specify wire length at the end of first stage, then zero tension change thereafter).

**Note:** The control mode remains fixed for the duration of each stage. Because there is a limit on the number of stages in an OrcaFlex simulation this can be restrictive.

#### Statics
A special case: non-zero rates of change of length or tension are not permissible. Only available control modes in statics: **specified length** and **specified tension**.

## Cross-References
- [[Winches,Driveunit.md|Winches: Drive unit]] -- detailed winch drive unit parameters
- [[Winches,Wireproperties.md|Winches: Wire properties]] -- wire stiffness, damping, and inertia
- [[Winches,Results.md|Winches: Results]] -- available winch results
- [[Winches.md|Winches]] -- winch overview
- [[Winches,Data.md|Winch data]]
- [[Winchtheory.md|Winch theory]] -- drive-force algorithm
- Variabledata.htm -- variable data for time-varying payout rate/tension
- Externalfunctions.htm -- external function variable data
- Generaldata,Analysis.htm -- simulation stages
