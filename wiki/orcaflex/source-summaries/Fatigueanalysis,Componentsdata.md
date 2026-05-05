---
title: "Fatigue analysis: Components data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Componentsdata.htm"
toc_path: "Fatigue analysis"
source_hash: "0b8370ea8b05d50532470004d8a51fa54c9de697.html"
topics: ["fatigue analysis", "components data", "stress factors", "externally-calculated stress", "S-N curve", "umbilical", "flexible"]
entities_referenced: ["Line"]
concepts_referenced: ["stress factors", "tension stress factor", "curvature stress factor", "externally-calculated stress", "component name", "theta substitution", "wall tension", "effective tension", "curvature", "S-N curves"]
related_pages: ["Fatigueanalysis,Data.md", "Fatigueanalysis,Fatiguepoints.md", "Fatigueanalysis,S-NandT-Ncurves.md", "Fatigueanalysis,Howdamageiscalculated.md", "Fatigueanalysis,Analysisdata.md", "Externalfunctions.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: Components data

## Summary
The components data page is available only when damage is calculated using stress factors or externally-calculated stress. Components represent different layers or elements in a cross-section, such as those of an umbilical or flexible riser. The page defines stress factor parameters for the tension-plus-curvature stress model, or links to externally-computed stress results, with each component assigned its own S-N curve.

## Key Content

The **components data** page is only available when damage is calculated using stress factors or using externally-calculated stress. The components are those for which damage is to be calculated. Components can represent, for instance, different layers of, or elements in, the cross section of an umbilical or a flexible.

### Component name
This is used to identify the component in the results.

In the case of externally-calculated stress, this name is also passed to the external function that calculates stress, in the `ExternalResultText` of the `ObjectExtra` structure, allowing you to pass parameters to the external function. The most important use of this facility is to pass the $\theta$ value to the external function. The convention is that, before the external function is called to derive a stress result, any occurrence of the text **%theta%** is replaced with the actual value of theta, in degrees. So suppose that the component name was specified to be *theta=%theta%*. The actual `ExternalResultText` strings passed to the external function would be of the form *theta=0.0*, *theta=45.0* etc.

### Tension variable (stress factors only)
Specifies which tension variable, wall tension or effective tension, is used to calculate stress.

### Tension and curvature stress factors (stress factors only)
The stresses used to calculate damage are calculated according to the formula

$$
\begin{equation}
    S = \Kt T + \Kc(\Cx \sin \theta - \Cy \cos \theta)
\end{equation}
$$

where

- $S$ is stress,
- $\Kt$ and $\Kc$ are the tension and curvature stress factors, respectively
- $T$ is either wall tension or effective tension, as specified by the **tension variable**
- $\Cx$ and $\Cy$ are the components of curvature in the line's local $x$ and $y$ directions, respectively
- $\theta$ is the circumferential location of the fatigue point

In effect, this formula defines stress to be the sum of contributions due to direct tensile strain and bending strain. The circumferential variation (i.e. the terms which refer to $\theta$) is to account for the fact that bending strain varies with $\theta$. So, for a point in the plane of bending, stress is given by $S = \Kt T \pm \Kc|C|$, where $C$ is the curvature vector $(\Cx,\Cy)$. Similarly, for a point at 90 degrees to the plane of bending, stress is given by $S = \Kt T$.

The stress factors will typically be calculated from experimental data or from detailed analytic models of the umbilical or riser cross section. Suppliers of such products are usually able to provide the necessary stress factors.

### Stress result (externally-calculated stress only)
The name of the externally-calculated result that provides the stress values.

### S-N curve
Specifies which S-N curve is used for damage calculations for this component.

## Cross-References
- [[Fatigueanalysis,Data.md|Fatigue analysis: Data]] -- damage calculation methods (stress factors, externally-calculated stress)
- [[Fatigueanalysis,Fatiguepoints.md|Fatigue points]]
- [[Fatigueanalysis,S-NandT-Ncurves.md|S-N and T-N curves]]
- [[Fatigueanalysis,Howdamageiscalculated.md|How damage is calculated]]
- [[Fatigueanalysis,Analysisdata.md|Analysis data]] -- number of thetas
- [[Externalfunctions.md|External functions]] -- external function examples and ObjectExtra structure
