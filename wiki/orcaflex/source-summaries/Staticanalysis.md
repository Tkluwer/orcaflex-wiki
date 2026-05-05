---
title: "Static analysis"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Staticanalysis.htm"
toc_path: "Theory|Static analysis"
source_hash: "2fa3f46041c4bdfdd5c7282b16db9f89319ce097.html"
topics: [static analysis, Newton's method, line statics, whole system statics, equilibrium, convergence, unstable equilibrium, starting velocity]
entities_referenced: ["Line", "Vessel", "Constraint", "3D Buoy", "6D Buoy"]
concepts_referenced: ["static analysis", "Newton's method", "line statics", "whole system statics", "degrees of freedom", "equilibrium", "unstable equilibrium", "starting velocity", "steady-state analysis", "statics convergence", "restart analysis"]
related_pages: []
last_ingested: "2026-05-05"
---
# Static analysis

## Summary
This page explains the iterative static analysis process in OrcaFlex, which finds equilibrium positions and orientations for all model elements. The process has three stages: fixing non-line DOFs, calculating line statics (a two-step process), and performing a whole system statics analysis using multi-dimensional Newton's method. The page also discusses unstable equilibria, convergence difficulties, and how starting velocity can turn static analysis into steady-state analysis.

## Key Content

### Overview
The ultimate goal of the statics calculation in OrcaFlex is to find positions and orientations for each element in the model such that all forces and moments are in equilibrium. This may be an end in itself, or it may be done to provide a starting configuration for a dynamic simulation. If the system were linear, then the equilibrium configuration could be calculated directly with a single matrix solve; in practice, however, OrcaFlex models are invariably nonlinear and so calculating statics requires an iterative approach using the multi-dimensional form of Newton's method. The iterative stages OrcaFlex goes through are:

1. fix the degrees of freedom (DOFs) of all objects (e.g. buoys, vessels, constraints etc.) other than lines
2. calculate the **line statics** to determine the equilibrium configuration for all the lines (itself a two-step iterative process)
3. release all DOFs and perform a **whole system statics** analysis for the entire system using Newton's method, with the initial guess for the iteration coming from the previous two stages

For the majority of systems, the static analysis process is quick and reliable. Occasionally, and generally only for very complex systems with multiple free bodies and many inter-connections, convergence may be difficult to achieve. To help overcome this, OrcaFlex provides facilities to suppress some of the DOFs of the system and approach the true equilibrium in a series of easy stages.

In addition, model-wide control of line statics can be exerted through the line statics policies, fine-grained control is available for each line's statics methods, and the whole system statics stage can be disabled.

### Unstable Equilibria
Sometimes statics may converge on an *unstable* equilibrium (think of, for example, a pencil balancing on its tip, or a coin on its edge). Typically, a dynamic run will excite the system enough to 'kick' it out of the unstable equilibrium, but you should not rely on this: statics and dynamics results from such unstable equilibria are invalid, and you will need to modify your statics analysis to obtain a stable equilibrium configuration.

### Starting Velocity
Static analysis can be turned into a steady-state analysis by specifying a non-zero starting velocity on the general data form. This can be useful when modelling towed systems, for instance, or other systems which have a steady velocity.

**Note:** Static analysis is considered to occur immediately before the actual first stage of the simulation; and, if the model is a restart analysis, then also after the final stage of the parent simulation. Having the concept of a stage in the static analysis is useful for defining release at stage data in a chain of restart models. Similarly, the static analysis conceptually occurs at precisely the actual start time specified on the general data form. This time is used to define the behaviour of those aspects of the model that are active in statics but are usually considered to have time-dependence, such as the value of tabular current velocity.

## Cross-References
- https://en.wikipedia.org/wiki/Newton%27s_method -- Newton's method
- Linestatics.htm -- line statics two-step process
- Buoyandvesselstatics.htm -- suppress DOFs
- Generaldata,Statics.htm#LineStaticsStep1Policy -- line statics policies
- Linedata,Statics.htm -- each line's statics methods
- Generaldata,Statics.htm#WholeSystemStaticsEnabled -- whole system statics disabled
- Generaldata,Statics.htm#StaticsDataStartingVelocity -- starting velocity
- Generaldata,Analysis.htm#AnalysisFirstStage -- actual first stage
- Restartanalyses.htm -- restart analysis
- Variationmodels.htm#VariationModelsParentModels -- parent simulation
- Generaldata,Analysis.htm#AnalysisStageRelease -- release at stage
- Generaldata,Analysis.htm#AnalysisStartTime -- actual start time
- Environment,Tabularcurrentdata.htm -- tabular current velocity
