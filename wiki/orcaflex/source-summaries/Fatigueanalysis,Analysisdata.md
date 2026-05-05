---
title: "Fatigue analysis: Analysis data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Analysisdata.htm"
toc_path: "Fatigue analysis"
source_hash: "2816b8059a69bcd74382f3c3ae3a7b5a8e29b516.html"
topics: ["fatigue analysis", "analysis data", "arc length intervals", "S-N curve", "T-N curve", "histogram", "SHEAR7", "stress concentration factor"]
entities_referenced: ["Line"]
concepts_referenced: ["fatigue points", "arc length intervals", "radial position", "S-N curves", "T-N curves", "histogram collation", "mooring fatigue", "SHEAR7 fatigue", "stress concentration factor", "thickness correction factor", "ZZ stress", "von Mises stress", "homogeneous pipe stress"]
related_pages: ["Fatigueanalysis,Fatiguepoints.md", "Fatigueanalysis,S-NandT-Ncurves.md", "Fatigueanalysis,Howdamageiscalculated.md", "Fatigueanalysis,Data.md", "Fatigueanalysis,Resultsfordamagebasedmethods.md", "Fatigueanalysis,Resultsforhistogramcollation.md", "Lineresults,Stressstrain.md", "Lineresults,Forces.md", "Lineresults,Moments.md", "Lineresults.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Analysis data

## Summary
The analysis data page defines which parts of a line are analysed for fatigue. It covers arc length interval specification, radial positions on the pipe cross-section, circumferential theta discretisation, selection of S-N or T-N curves, stress concentration and thickness correction factors, and histogram-specific settings. This page bridges general fatigue tool setup with the detailed calculation of damage at specific fatigue points.

## Key Content

### Histogram variable (histogram collation only)
As well as the positions on the line to consider, the histograms analysis method must also define the result for which histograms are to be calculated:

1. ZZ stress
2. von Mises stress
3. Direct tensile stress
4. Bending stress
5. Pm
6. Pb
7. ZZ strain
8. Direct tensile strain
9. Effective tension
10. Wall tension
11. Bend moment
12. Curvature
13. Shear force

### Histogram bin size (histogram collation only)
Histograms are presented for equally-spaced bins of the given size. This bin size is interpreted as having the units of the specified **histogram variable**.

### Critical damage
This sets a warning level: if the total damage at any fatigue point exceeds this value, then that damage figure will be highlighted in the results. This facility is not available for histogram collation.

### Number of thetas
The number of points around the pipe circumference, at which fatigue analysis will be performed. There will be $n$ of these fatigue points uniformly distributed at $360\degree/n$ intervals around the pipe circumference; by convention, the symbol $\theta$ (theta) is used to represent their circumferential position, hence the name **number of thetas**. A larger number of thetas gives a more comprehensive analysis, but one which takes a little longer.

This value is not available for mooring and SHEAR7 fatigue, neither of which use $\theta$. For histogram collation, the value is required only if the selected histogram variable depends on the circumferential position within the cross section.

### Line length (SHEAR7 fatigue only)
Defines the length of the line being considered by the SHEAR7 analysis. This value has no bearing on the calculation, it is implemented solely to provide some convenience to results reporting. A value of ~ results in arc lengths being reported as non-dimensional $x/L$ values, the native form for SHEAR7. If a value is given here for the line length, then the reported arc lengths are re-dimensionalised using this value.

### Arc length intervals
You define the parts of the line to be analysed by specifying a number of **arc length intervals** in the form of **from** and **to** arc length values, $z_\textrm{from}$ and $z_\textrm{to}$ respectively. OrcaFlex will analyse cross sections at each line end and mid-segment whose arc length $z$ is in the range $z_\textrm{from} \leq z \leq z_\textrm{to}$.

For simple cases you can use just one arc length interval covering the whole line. However it is often clear which part, or parts, of the line are liable to fatigue problems: if calculation time is important, it can be reduced by analysing only those parts of the line.

**Warning:** The included arc lengths must be the same in each load case, so the line to be analysed should have the same number and distribution of segments in each of the load case simulations.

The arc length intervals may overlap. For example, this would be desirable if you wished to calculate damage for both inner and outer fibres of a homogeneous pipe.

### Radial position
Specifies whether the fatigue analysis is performed at the inner, outer, mid-wall, or a user-specified point of the pipe.

This value is only required for homogeneous pipe stresses, or for histogram variables that depend on the radial position within the cross section.

### SCF and thickness correction factor (homogeneous pipe stresses only)
When stress ranges are used with the S-N curve to calculate damage, the stress ranges are scaled by the stress concentration factor (SCF) and the thickness correction factor before calculating damage.

If no stress correction is required then these factors should both be set to 1.

**Note:** To use different stress correction factors for different parts of the line, you will need to specify separate arc length intervals for those parts.

### S-N curve (homogeneous pipe stresses only)
Specifies which S-N curve is used for damage calculations in the given arc length interval.

### T-N curve (mooring fatigue only)
Specifies which T-N curve is used for damage calculations in the given arc length interval.

## Cross-References
- [[Fatigueanalysis,Fatiguepoints.md|Fatigue points]]
- [[Fatigueanalysis,S-NandT-Ncurves.md|S-N and T-N curves]]
- [[Fatigueanalysis,Howdamageiscalculated.md|How damage is calculated]]
- [[Lineresults,Stressstrain.md|Line results: Stress/Strain]] -- ZZ stress, von Mises stress, direct tensile stress, bending stress, Pm, Pb, ZZ strain, direct tensile strain
- [[Lineresults,Forces.md|Line results: Forces]] -- effective tension, wall tension, shear force
- [[Lineresults,Moments.md|Line results: Moments]] -- bend moment, curvature
- [[Lineresults.md|Line results overview]] -- cross section position (r, theta)
