---
title: "Line types: Stress data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetypes,Stressdata.htm"
toc_path: "Modelling, data and results|Lines|Line types"
source_hash: "pages/c4e9688dfa115a28f19f44258974599f14d5386b.html"
topics: [line types, stress diameters, allowable stress, stress loading factors, wall tension, effective tension, code check, additional bending stiffness]
entities_referenced: [LineType]
concepts_referenced: [stress diameters, load-bearing cylinder, allowable stress, stress loading factors, wall tension, effective tension, code check results, additional bending stiffness, stress results, fatigue analysis]
related_pages: ["Linetypes,Data.md", "Linetypes,Structuredata.md", "Linetypes,Geometry,massexpansiondata.md", "Linetypes,Contactdata.md", "Linetypes,Dragliftdata.md"]
last_ingested: "2026-05-05"
---
# Line types: Stress data

## Summary
This page documents the stress data fields for OrcaFlex line types. It covers stress outer and inner diameters (defining the load-bearing cylinder for wall tension and stress calculations), allowable stress (used solely for drawing limit curves on range graphs), stress loading factors (defining the proportion of each load to use in stress and code check results, and scaling the effective tension used in code checks), and additional bending stiffness (automatically adjusting stress loading factors for homogeneous pipes with coatings or linings).

## Key Content

### Stress outer and inner diameter

The stress diameters are the inside and outside diameters of the load-bearing cylinder. They are used in the wall tension and stress results calculations, which are based on the assumption that the loads in the line are taken by a simple homogeneous cylinder. For simple cases, the stress diameters can be set to '~', in which case they will be taken to be the same as the pipe diameters. For more complex cases, for example where the pipe outside diameter allows for added buoyancy modules that are not load bearing, the stress diameters can be set explicitly.

### Allowable stress

The maximum allowable stress for this type of line. This value is *only* used to draw a limit curve on stress range graphs; it does *not* limit the stress achieved in the line. A value of ~ here tells OrcaFlex to not draw any limit curve.

### Stress loading factors

The stress loading factors define the proportion of each load (wall tension, bend moment, shear and torque) to be used in calculating stress results and code check results. Each of wall tension, bend moment, shear force and torque is multiplied by the corresponding stress loading factor in these results calculations.

The reported wall tension result is scaled by the tensile stress loading factor.

The stress loading factors also influence the effective tension used in calculating the code check results. The value of effective tension used in the code checks is calculated from the total, unscaled, wall tension, $\Tw$, as
\begin{equation}
    \Te = C_1 \Tw - (\peei\ai - \po\ao)
\end{equation}
where $C_1$ is the tensile stress loading factor. See line pressure effects theory for more details.

For many cases, such as a simple homogeneous pipe that carries all the loads, these factors should be set to their default value of 1.

In some cases, values less than 1 may be appropriate. For example, consider a line representing a composite structure consisting of a main carrier pipe and an external piggyback pipe. You might estimate that the main pipe takes all of the tensile and torsional loads, but only carries 70% of the bending loads, the other 30% being taken by the piggyback pipe. To obtain stress estimates for the main pipe you would then set the stress outer and inner diameters to ~ and the bending and shear stress loading factors to 0.7.

> **Note:** The stress loading factors only affect the wall tension results, stress results, fatigue analyses and code check results. These results are derived after the simulation has completed: the stress loading factors do not affect the progress of the simulation. This means that, unlike most data items, OrcaFlex allows you to modify these values after a simulation has been run.

### Additional bending stiffness

If additional bending stiffness is non-zero, OrcaFlex will automatically determine what proportion of each load (wall tension, bend moment, shear and torque) should be considered to contribute to the stress results and code check results, so that the reported loads are those carried only by the original line type structure and exclude the proportion due to the additional stiffness.

## Cross-References
- Wall tension calculation: references `Linetheory,Calculationstage1tensionforces.htm`
- Pipe stress calculation: references `Linetheory,Pipestresscalculation.htm`
- Line pressure effects theory: references `Linetheory,Linepressureeffects.htm`
- Stress and strain results: references `Lineresults,Stressstrain.htm`
- Fatigue analysis: references `Fatigueanalysis,Introduction.htm`
- Code checks: references `Codechecks.htm`
- Range graphs: references `Results,Rangegraphs.htm`
- Additional bending stiffness (homogeneous pipe): references [[Linetypes,Structuredata.md|Linetypes,Structuredata]]
- Line types data form: references [[Linetypes,Data.md]]
- Stress diameters fallback: references [[Linetypes,Geometry,massexpansiondata.md]]
- Contact diameters fallback: references [[Linetypes,Contactdata.md]]
- Drag/lift diameters fallback: references [[Linetypes,Dragliftdata.md]]
