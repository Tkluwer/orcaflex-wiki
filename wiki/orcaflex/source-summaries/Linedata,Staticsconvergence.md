---
title: "Line data: Statics convergence"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Staticsconvergence.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "bcce5a072d07c60412c3944d0905a08c08962019.html"
topics: ["line", "statics", "convergence", "tolerance", "damping", "line search", "line data"]
entities_referenced: ["Line"]
concepts_referenced: ["statics convergence", "line search", "damping", "tolerance", "non-torsion solve", "out-of-balance force", "characteristic force", "numerical precision"]
related_pages: ["Linedata,Propertiesreport.md", "Linedata,Pre-bend.md", "Linedata.md", "Generaldata,Statics.md"]
last_ingested: "2026-05-05"
---
# Line data: Statics convergence

## Summary
This page documents the statics convergence parameters on the line data form that control the iterative process by which static equilibrium is found. It covers the convergence control method (line search vs. mag. of std. error/change), the optional intermediate non-torsion full statics solve for lines with torsion, max iterations, tolerance (defined relative to total weight), min/max damping factors for convergence control, and the mag. of std. error/change parameters for the alternative method. Guidance is provided for troubleshooting convergence difficulties.

## Key Content

The static position is obtained by an iterative process, in which OrcaFlex tries to converge on the solution in a series of steps. This process is controlled by the **statics convergence** data, found on the lines data form.

### Convergence control method
Either **line search** or **mag. of std. error / change**. We recommend using the default value, line search, but if this fails then the alternative mag. of std. error / change may succeed.

### Do intermediate non-torsion full statics solve
This option is only available when torsion is included.

1. When the option is **checked**, the full statics analysis is performed in two stages: line statics is first solved with torsion not modelled, and then solved again with torsion modelled. The result of the first stage is used as the starting point for the second.
2. When the option is **not checked**, full statics is solved in a single stage with torsion modelled.

The static analysis is usually quicker and more robust if the intermediate non-torsion solve is performed. However, some lines, typically those involving significant amounts of twist or pre-bend, may converge more robustly if the intermediate non-torsion solve is not performed.

### Max iterations
The calculation is abandoned if convergence has not been achieved after this number of steps. For some difficult cases, simply increasing this limit may be enough to obtain a solution.

### Tolerance
This controls the accuracy of the solution. OrcaFlex accepts the line position as a static equilibrium position if the largest out-of-balance force component on any node is less than tolerance $\times$ total weight.

When torsion is included the static equilibrium position must also satisfy the condition that the largest component of out-of-balance moment on any node is less than tolerance $\times$ total weight $\times\ O\!D_{\mathrm{max}}$ where $O\!D_{\mathrm{max}}$ is the maximum diameter, outer contact diameter, stress diameter or normal drag diameter over the entire line.

Reducing the tolerance value will give a more accurate static equilibrium position, but it will take more iterations to get there. OrcaFlex may not be able to achieve the tolerance specified if it is too small, since computers have only limited numerical precision.

### Min damping, max damping
For some cases it is necessary to control the convergence process by damping down (i.e. reducing) the step taken at each stage. OrcaFlex includes an automatic damping system that chooses a suitable damping factor for each iteration, but you can define the minimum damping and maximum damping factors to be used.

Normally the default values will suffice but for difficult cases the default values can be altered. For cases that appear to make the convergence unstable, try increasing the **min damping** factor to a value greater than 1, say in the range 1 to 10. You can also try increasing the **max damping** factor, say to a value in the range 10 to 100.

> **Note:** Convergence will be slower with larger damping values, so you should use the smallest values that still result in statics converging.

### Mag. of std. error, mag. of std. Change
These parameters are only available when the mag of std. error / change convergence control method is selected.

For some cases it may be necessary to reduce one or both of these values from their defaults. Doing so is likely to slow down the convergence, but it may be necessary in order to achieve convergence.

## Cross-References
- [[Linedata,Propertiesreport.md|Line data: Properties report]] -- statics force/moment accuracy
- [[Linedata,Pre-bend.md|Line data: Pre-bend]] -- pre-bend affecting torsion convergence
- [[Linedata.md|Line data]] -- torsion inclusion
- [[Generaldata,Statics.md|General data: Statics]] -- whole system statics tolerance
