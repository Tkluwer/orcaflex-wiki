---
title: "Dynamic analysis: Quasi-dynamic analysis"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Dynamicanalysis,Quasi-dynamicanalysis.htm"
toc_path: "Theory|Dynamic analysis"
source_hash: "78d763e8597675e809f92521d9059699e703dc3e.html"
topics: ["dynamics", "quasi-dynamic", "mooring", "analytic-catenary", "explicit-solver", "performance"]
entities_referenced: ["Line", "Vessel"]
concepts_referenced: ["quasi-dynamic-analysis", "analytic-catenary", "finite-element", "time-domain", "explicit-integration", "mooring-analysis"]
related_pages: ["Dynamicanalysis,Timedomainsolution.md", "Lines,Analyticcatenary.md", "Linetheory,Analyticcatenary.md", "Linetheory,Overview.md", "Vesseltypes,Otherdamping.md"]
last_ingested: "2026-05-05"
---
# Dynamic analysis: Quasi-dynamic analysis

## Summary
This page describes quasi-dynamic analysis, a simplified dynamic analysis method for mooring applications where full finite element line modelling is unnecessary. By using OrcaFlex's analytic catenary representation for lines, the method reduces the calculated degrees of freedom to only those of the vessel, achieving significant reductions in computation time. The analytic catenary approach omits inertia, bend stiffness, and damping from lines, but additional damping can be added through vessel other damping data.

## Key Content

### Concept
For many applications, such as modelling mooring lines attached to a vessel, the accuracy of the full finite element representation of the line -- discretised into individual nodes each carrying degrees of freedom -- is not required. Often, the interest lies only in the vessel and the finer details of forces within mooring lines are irrelevant: all that matters is a realistic approximation of the forces applied by mooring lines to the vessel.

This is known as **quasi-dynamic analysis**, a long-established method for mooring analysis described in Bureau Veritas NR 493 and implemented by codes including ARIANE and MIMOSA.

### Method
In a typical quasi-dynamic analysis, the only calculated degrees of freedom in the system are those of the vessel. This reduction in calculation amount leads to significant reductions in analysis time compared to a full finite element solution.

Additionally, it is often possible to use the **explicit time domain solver** with a relatively large time step while retaining sufficient accuracy, leading to further performance gains.

### Implementation in OrcaFlex
Quasi-dynamic analysis in OrcaFlex uses the **analytic catenary representation** for lines to avoid the full finite element calculation. Mooring line loads are calculated from classical analytic catenary equations.

The simplification required is that the analytic catenary does not account for:
- Inertia
- Bend stiffness

For mooring lines, this may be a reasonable approximation.

Also, analytic catenary lines do not allow for any damping. If this is **not** a reasonable assumption, an additional source of damping can be introduced through **vessel other damping** data.

## Cross-References
- [[Dynamicanalysis,Timedomainsolution.md|Time domain solution]] -- explicit time domain solver
- [[Lines,Analyticcatenary.md|Analytic catenary]] -- analytic catenary representation for lines
- [[Linetheory,Analyticcatenary.md|Analytic catenary theory]] -- classical analytic catenary equations
- [[Linetheory,Overview.md|Line theory overview]] -- full finite element representation
- [[Vesseltypes,Otherdamping.md|Vessel other damping]] -- additional damping for quasi-dynamic analysis
- [[Generaldata,Explicitintegration.md]] -- time step settings for explicit integration
