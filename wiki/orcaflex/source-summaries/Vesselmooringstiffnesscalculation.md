---
title: "Vessel mooring stiffness calculation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesselmooringstiffnesscalculation.htm"
toc_path: "Modelling, data and results|Vessels"
source_hash: "4c9a36f64f8564fed2e0b480a2c0e21fab551abf.html"
topics: [vessel, mooring stiffness, stiffness matrix, statics, Guyan reduction, diffraction analysis]
entities_referenced: [Vessel]
concepts_referenced: [mooring stiffness, stiffness matrix, Guyan reduction, hydrostatic stiffness, statics complete state, diffraction analysis, displacement RAOs]
related_pages: [Modelstates.md, Modelbrowser.md, Spreadsheets.md, Generaldata.md, Constraints,Solutionmethod.md, Constraints,CalculatedDOFs.md, Vesseltheory,Stiffness,addedmassanddamping.md]
last_ingested: "2026-05-05"
---
# Vessel mooring stiffness calculation

## Summary
This page describes the mooring stiffness report functionality, which computes the stiffness matrix contributed by mooring lines and all connected objects (excluding hydrostatic stiffness of vessels). It is available in the statics complete state. The page covers the units, the exclusion of hydrostatic stiffness (with rationale for external diffraction analysis use), and technical limitations where mooring stiffness cannot be computed.

## Key Content

Mooring stiffness reports are available when the model is in statics complete state.

To show the mooring stiffness report, select one or more vessels in the model browser and click *report mooring stiffness* from the popup menu. The mooring stiffness is reported in a spreadsheet window.

### Output
If a single vessel is selected, then the $6{\times}6$ stiffness matrix is reported with respect to both global and vessel axes.

The units of the $3{\times}3$ blocks of the stiffness matrix are:
$$
\left[
    \begin{matrix}
        \dfrac{F}{L}  &  \dfrac{F}{\rad}  \\
        \dfrac{FL}{L} & \dfrac{FL}{\rad}
    \end{matrix}
\right]
$$
where $F$ and $L$ denote the force and length units respectively.

If $N$ vessels are selected, then the $6N{\times}6N$ stiffness matrix is reported with respect to global axes. The units of each $6{\times}6$ block are given by the expressions above.

### What is included and excluded
The mooring stiffness includes all stiffness effects from all objects connected to a vessel, but it excludes the hydrostatic stiffness of vessels. Specifically, it excludes the hydrostatic stiffness of the selected vessel *and* that of any connected vessels. The full system stiffness matrix is calculated on this basis and then reduced to $6N{\times}6N$ by the method of Guyan reduction.

### Technical limitations
Owing to technical considerations, it is not possible to compute the mooring stiffness matrix for vessels connected together via indirect constraints or constraints with free internal degrees of freedom. It is also not possible to compute the mooring stiffness matrix when a double-sided constraint has been connected to one of the selected vessels.

### Use for diffraction analysis
This functionality can be used to produce mooring stiffness matrices for input to external diffraction analyses: build an OrcaFlex model which includes the full mooring system and run the statics calculation, report the mooring stiffness, and export the resultant mooring stiffness matrix. This matrix may now be used as input to the diffraction analysis step that generates displacement RAOs. This explains why OrcaFlex excludes vessel hydrostatic stiffness from its mooring stiffness calculation: the hydrostatic contribution is calculated separately in a diffraction analysis and should *not* be included in the mooring stiffness matrix passed to the diffraction analysis program.

## Cross-References
- [[Modelstates.md]] -- statics complete state
- [[Modelbrowser.md]] -- selecting vessels in the model browser
- [[Spreadsheets.md]] -- spreadsheet window output
- [[Generaldata.md]] -- force and length units
- [[Constraints,Solutionmethod.md]] -- indirect constraints and double-sided connections
- [[Constraints,CalculatedDOFs.md]] -- internal degrees of freedom
- Guyan reduction (external reference)
