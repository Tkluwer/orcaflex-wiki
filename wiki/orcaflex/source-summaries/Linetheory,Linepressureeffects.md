---
title: "Line theory: Line pressure effects"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Linepressureeffects.htm"
toc_path: "Theory|Line theory"
source_hash: "d5fa157c9ac460d410fb9091b839bbb58574f6d1.html"
topics: ["line theory", "tension", "pressure", "stress annulus", "pipe buckling"]
entities_referenced: ["Line", "Line Type"]
concepts_referenced: ["effective tension", "wall tension", "internal pressure", "external pressure", "stress annulus", "stress diameters", "Euler strut", "pipe buckling"]
related_pages: ["Linetheory,Overview.md", "Lineresults,Forces.md", "Linedata,Contents.md", "Linetypes,Data.md", "Lineresults,Stressstrain.md"]
last_ingested: "2026-05-05"
---
# Line theory: Line pressure effects

## Summary
This page explains the relationship between effective tension and wall tension in OrcaFlex line models. It presents the fundamental formula linking the two tensions through internal and external pressures multiplied by stress annulus areas. The page also discusses the relevance of both tension types to pipe buckling and includes important warnings about the applicability of the model to bonded buoyancy and structural linings.

## Key Content

OrcaFlex [[Lineresults,Forces.md|reports]] two different types of tension -- the effective tension, $T_\mathrm{e}$, and the wall tension, $T_\mathrm{w}$. These two are related by the formula

\begin{equation} \label{Tw}
    T_\mathrm{w} = T_\mathrm{e} + (p_\mathrm{i}a_\mathrm{i} - p_\mathrm{o}a_\mathrm{o})
\end{equation}

where

$p_\mathrm{i}=$ internal pressure, calculated from the [[Linedata,Contents.md#LineContentsPressure|contents pressure]], allowing for the static pressure head due to the instantaneous height difference between the point and the specified [[Linedata,Contents.md#LineContentsPressureRefZ|reference Z level]].

$p_\mathrm{o}=$ external (i.e. surrounding fluid) pressure. This is assumed to be zero at and above the mean water level; below that level it is calculated allowing for the static pressure head due to the instantaneous height difference between the point and the mean water level.

$a_\mathrm{i}=$ internal cross section area of the stress annulus, given by $a_\mathrm{i} = \frac{\pi}{4} I\!D_\textrm{stress}^2$ where $I\!D_\textrm{stress}$ is the internal stress diameter of the line type.

$a_\mathrm{o}=$ external cross section area of the stress annulus, given by $a_\mathrm{o} = \frac{\pi}{4} O\!D_\textrm{stress}^2$ where $O\!D_\textrm{stress}$ is the external stress diameter of the line type.

> **Note:** OrcaFlex uses the stress diameters, not the line type diameters, to calculate $a_\mathrm{i}$ and $a_\mathrm{o}$. This is equivalent to assuming that the annulus between the stress OD and line type OD carries an axial load which matches the ambient external pressure, and the annulus between the stress ID and the line type ID carries an axial load which matches the ambient internal pressure.

> **Warning:** Before using the wall tension and stress results you should confirm that this model is suitable for the case you are modelling. We believe it is suitable for many cases of attached buoyancy and for non-structural linings, but it may not be suitable for bonded buoyancy or structural linings. If it is not suitable you should do your own separate calculation of wall tension and stresses.

### Explanation of wall tension formula

To understand this formula, and the difference between effective tension and wall tension, consider the axial forces acting at the mid-point of a segment. The nodes on either side represent a length of pipe plus its contents. More importantly, the forces on them are calculated as if the length of pipe represented has end caps which hold in the contents and which are exposed to the internal and external pressure. The diagram (Figure: Tension and pressure forces) illustrates these tension and pressure forces; the equation above is simply the force balance equation for this diagram.

> **Note:** Both effective tension and wall tension are relevant to the question of pipe buckling. For buckling of the pipe as an Euler strut, effective tension is the governing parameter -- when it is negative the strut is in effective compression. On the other hand, local buckling of the pipe wall is determined by wall tension. (Note that OrcaFlex does not model local buckling, which depends critically on details of the pipe construction and is therefore beyond the scope of the program.)

## Cross-References

**Pages existing in the wiki:**
- [[Linetheory,Overview.md|Line theory overview]] -- parent theory section
- [[Lineresults,Forces.md|Line results: Forces]] -- where effective and wall tension are reported
- [[Linedata,Contents.md|Line data: Contents]] -- contents pressure and reference Z level settings
- [[Linetypes,Data.md|Line types: Data]] -- line type data form
- [[Lineresults,Stressstrain.md|Line results: Stress/Strain]] -- stress results that depend on wall tension

**Pages not yet ingested (original URLs noted):**
- `Linetypes,Stressdata.htm` -- stress diameters specification on line types form
- `Linetypes,Geometry,massexpansiondata.htm` -- line type diameters (as distinct from stress diameters)
