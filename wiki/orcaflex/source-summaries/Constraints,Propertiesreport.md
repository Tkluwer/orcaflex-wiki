---
title: "Constraints: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Constraints,Propertiesreport.htm"
toc_path: "Modelling, data and results|Constraints"
source_hash: "0d1266b705390dcacf3c4a2053fbd728c22c6bea.html"
topics: [constraints, properties-report, statics-accuracy, convergence, out-of-balance-load, characteristic-force, characteristic-moment]
entities_referenced: [Constraint]
concepts_referenced: [statics-accuracy, out-of-balance-load, characteristic-force, characteristic-moment, whole-system-statics-tolerance, convergence-criteria]
related_pages: ["Constraints.md", "Staticanalysis.md", "Allobjectsdataform.md", "Generaldata,Statics.md"]
last_ingested: "2026-05-05"
---
# Constraints: Properties report

## Summary

The constraints properties report provides statics accuracy information for constraint objects with free degrees of freedom. It reports the statics force accuracy and statics moment accuracy, which are derived from the whole system statics tolerance and the internally calculated characteristic force and moment. These accuracies represent the acceptable out-of-balance load for static equilibrium convergence, determined by the tolerance and the loads from coupled objects.

## Key Content

### Overview

The constraints properties report is available from the popup menu on the data form. It reports the following:

### Statics force accuracy, statics moment accuracy

These are only reported if the constraint has free degrees of freedom.

The static analysis searches for an equilibrium position of the constraint out-frame. The resultant force and moment is known as the out-of-balance load. The static analysis cannot always find a configuration where the out-of-balance load is exactly zero because computers have limited numerical precision. OrcaFlex accepts a position as a static equilibrium position if the largest out-of-balance load component is less than the statics accuracy.

The statics force accuracy is $\textit{tol} \times |\vec{f}_\textrm{char}|$ and the statics moment accuracy $\textit{tol} \times |\vec{m}_\textrm{char}|$, where $\textit{tol}$ is the whole system statics tolerance and the characteristic force, $\vec{f}_\textrm{char}$, and characteristic moment, $\vec{m}_\textrm{char}$, are calculated internally based on the forces and moments applied by coupled objects.

The value of $\textit{tol}$ is the whole system statics tolerance. Reducing this tolerance value will give a more accurate static equilibrium position, but will take more iterations. OrcaFlex may not be able to achieve the required tolerance if it is too small, since the computer has limited numerical precision.

## Cross-References

- [[Constraints.md|Constraints]] -- parent constraint topic
- [[Staticanalysis.md|Static analysis]] -- static analysis and out-of-balance load
- [[Allobjectsdataform.md|All objects data form]] -- characteristic force and moment
- [[Generaldata,Statics.md|General data: Statics]] -- whole system statics tolerance
- Dataforms.htm -- data form reference
