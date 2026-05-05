---
title: "Code checks: API RP 1111"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Codechecks,APIRP1111.htm"
toc_path: "Modelling, data and results|Lines|Code checks"
source_hash: "0c50ac71100b884ebf76191a6413fd0a282455e2.html"
topics: [code checks, API RP 1111, pipeline design, unity check, collapse pressure, burst pressure, combined load]
entities_referenced: [Line, Line Type, Code Check]
concepts_referenced: [API RP 1111, longitudinal load design, combined load design, bending and external pressure, collapse factor, strain amplification, burst pressure, elastic collapse pressure, ovality, SMYS, SMTS, Poisson ratio, stress loading factors, homogeneous pipe, additional bending stiffness]
related_pages: [Codechecks.md, Codechecks,APIRP2RD.md, Codechecks,APISTD2RD.md, Lineresults,Codechecks.md, Lineresults,Stressstrain.md, Linetypes,Structuredata.md, Linetypes,Stressdata.md, Referencesandlinks.md]
last_ingested: "2026-05-05"
---
# Code checks: API RP 1111

## Summary
Implements the API RP 1111 (2009) standard for design, construction, operation, and maintenance of offshore hydrocarbon pipelines using limit state design. OrcaFlex provides code check results for longitudinal load design, combined load design, and bending with external pressure -- all recast as unity checks. The page defines all input data required and presents the complete set of equations used.

## Key Content

### Data

#### Allowable load factor, $\boldsymbol{F_\mathrm{a}}$
Not explicitly defined in the standard, this factor represents the value chosen for the right-hand side of the inequality used in the combined load design, see API RP 1111, section 4.3.1.2, equation 8.

#### Collapse factor, $\boldsymbol{F_\mathrm{c}}$
The collapse factor for use with combined bending and external pressure, see API RP 1111, section 4.3.2.2.

#### Bending safety factor, $\boldsymbol{F_\mathrm{bs}}$
Not uniquely defined in the standard, this is the bending safety factor for use with combined bending and external pressure. API RP 1111, section 4.3.2.2, defines $f_1$ for installation bending and $f_2$ for in-place bending.

#### Strain amplification factor, $\boldsymbol{\SAF}$
For use with combined bending and external pressure, see API RP 1111, section 4.3.2.2.

#### Young's modulus, $\boldsymbol{E}$
The modulus of elasticity, used in calculating the elastic collapse pressure, $P_\mathrm{c}$, see API RP 1111, section 4.3.2.1. Even if you have specified, separately, the line type Young's modulus, you must also supply a (non-zero) value here.

#### SMYS, $\boldsymbol{S}$
The material minimum yield strength, used to determine the burst pressure $P_\mathrm{b}$, yield tension $T_\mathrm{y}$, and elastic collapse pressure $P_\mathrm{c}$. See API RP 1111, section 4.3.

#### SMTS, $\boldsymbol{U}$
The specified minimum ultimate tensile strength of pipe, used in determining the burst pressure, $P_\mathrm{b}$, see API RP 1111, section 4.3.1.

#### Ovality, $\boldsymbol{\delta}$
Used in determining the collapse reduction factor, $g$, see API RP 1111, section 4.3.2.2.

### Results

**Note:** The effective tension, $T_\mathrm{e}$, is influenced by the stress loading factors or by homogeneous pipe additional bending stiffness before being used in the calculations below.

#### API RP 1111 LLD (longitudinal load design)
This result represents equation 6, section 4.3.1.1, API RP 1111, rewritten as a unity check: inequality 6 in API RP 1111 is satisfied if the value reported is no greater than one. The value is
\begin{equation}
    \frac{\max(T_\mathrm{e}, 0)}{0.6\,T_\mathrm{y}}
\end{equation}
where
\begin{eqnarray}
    T_\mathrm{y} & = & SA \\
    A & = & \frac{\pi}{4}\left(\ODs^2 - \IDs^2\right)
\end{eqnarray}

#### API RP 1111 CLD (combined load design)
Equation 8, section 4.3.1.2, API RP 1111, in the form of a unity check. Inequality 8 in API RP 1111 is satisfied if the value reported is no greater than one. It is given by
\begin{equation}
    \frac{\sqrt{\{(p_\mathrm{i} - p_\mathrm{o})/P_\mathrm{b}\}^2 + (T_\mathrm{e}/T_\mathrm{y})^2}}{F_\mathrm{a}}
\end{equation}
where
\begin{equation}
    P_\mathrm{b} = 0.45\,(S + U) \log_e\left(\frac{\ODs}{\IDs}\right)
\end{equation}

#### API RP 1111 BEP (bending and external pressure)
This result combines inequalities 13, 14, and 15, section 4.3.2.2, API RP 1111, and casts them as a unity check. These inequalities in API RP 1111 are satisfied if the reported value is no greater than one. The result is
\begin{equation}
    \frac{F_\mathrm{bs}\SAF\epsilon}{\epsilon_\mathrm{b}g} + \frac{\max(p_\mathrm{o} - p_\mathrm{i}, 0)}{F_\mathrm{c}P_\mathrm{c}g}
\end{equation}
where $\epsilon$ is the max bending strain and
\begin{eqnarray}
    \epsilon_\mathrm{b} & = & \frac{t}{2\,\ODs} \\
    g & = & \frac{1}{1 + 20\delta} \\
    P_\mathrm{c} & = & \frac{P_\mathrm{y}P_\mathrm{e}}{\sqrt{P_\mathrm{y}^2 + P_\mathrm{e}^2}} \\
    P_\mathrm{y} & = & 2S\left(t/\ODs\right) \\
    P_\mathrm{e} & = & 2E\frac{\left(t/\ODs\right)^3}{1-\nu^2} \\
    \nu & = & \text{Poisson ratio} \\
    t & = & \frac{\ODs - \IDs}{2}
\end{eqnarray}

#### API RP 1111 max combined
This combined result is calculated as the maximum value of the API RP 1111 LLD, CLD, and BEP code check results.

## Cross-References
- [[Codechecks.md|Code checks]] -- overview of all code checks
- [[Lineresults,Codechecks.md|Line results: Code checks]] -- where these results are reported
- [[Lineresults,Stressstrain.md|Line results: Stress/Strain]] -- max bending strain result
- [[Linetypes,Stressdata.md|Line types: Stress data]] -- stress loading factors
- [[Linetypes,Structuredata.md|Line types: Structure data]] -- Young's modulus, Poisson ratio, additional bending stiffness
- [[Referencesandlinks.md|References and links]] -- API RP 1111 reference
