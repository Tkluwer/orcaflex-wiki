---
title: "Code checks: API RP 2RD"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Codechecks,APIRP2RD.htm"
toc_path: "Modelling, data and results|Lines|Code checks"
source_hash: "f67d2e3e1cfc0b94dbcf4313e88425f6a3a1fb65.html"
topics: [code checks, API RP 2RD, riser design, von Mises stress, unity check, utilisation, design case factor, corrosion thickness, SMYS]
entities_referenced: [Line, Line Type, Code Check]
concepts_referenced: [API RP 2RD, von Mises stress, stress loading factors, homogeneous pipe, additional bending stiffness, corrosion thickness, design case factor, wall tension]
related_pages: [Codechecks.md, Codechecks,APISTD2RD.md, Codechecks,APIRP1111.md, Lineresults,Codechecks.md, Linetypes,Stressdata.md, Linetypes,Structuredata.md, Referencesandlinks.md]
last_ingested: "2026-05-05"
---
# Code checks: API RP 2RD

## Summary
Implements the API RP 2RD (First Edition, 1998) standard for design of risers for floating production systems and tension-leg platforms. The code check calculates a von Mises type stress and a utilisation factor. Input data includes a design case factor, corrosion thickness, and SMYS. Results are the API RP 2RD stress and API RP 2RD utilisation.

## Key Content

### Data

#### Design case factor, $\boldsymbol{C_\mathrm{f}}$
See API RP 2RD, section 4.4, table 2 and section 5.2.3.1.

#### Corrosion thickness, $\boldsymbol{t_\mathrm{corr}}$
Used to determine the minimum thickness, $t_\textrm{min}$, using the equation
\begin{equation}
    t_\textrm{min} = t_\textrm{nom} - t_\textrm{corr}
\end{equation}
where $t_\textrm{nom}$ is the nominal thickness
\begin{equation}
    t_\textrm{nom} = \frac{\ODs - \IDs}{2}
\end{equation}

#### SMYS, $\boldsymbol{\sigma_\mathrm{y}}$
The material minimum yield strength (SMYS), denoted $\sigma_\mathrm{y}$ in API RP 2RD, section 5.2.3.1.

### Results

**Note:** The wall tension, $T_\mathrm{w}$, and bend moment magnitude, $M$, are influenced by the stress loading factors or by homogeneous pipe additional bending stiffness before being used in the calculations below.

#### API RP 2RD stress
API RP 2RD stress, $\sigma_\textrm{API}$, is a von Mises type stress defined in section 5.2 of API RP 2RD as
\begin{equation} \label{sigma_API}
    \sigma_\textrm{API} = \max \sqrt{\frac{\left(\sigma_\mathrm{pr}-\sigma_\mathrm{p\theta}\right)^2 + \left(\sigma_\mathrm{p\theta}-\sigma_\mathrm{pz}\right)^2 + \left(\sigma_\mathrm{pz}-\sigma_\mathrm{pr}\right)^2}{2}}
\end{equation}
where
\begin{align}
    \sigma_\mathrm{pr} &= - \frac{p_\mathrm{o}\ODs + p_\mathrm{i}\IDs}{\ODs + \IDs} \\
    \sigma_\mathrm{p\theta} &= \frac{(p_\mathrm{i} - p_\mathrm{o})\ODs}{2t_\textrm{min}} - p_\mathrm{i} \\
    \sigma_\mathrm{pz} &= \frac{T_\mathrm{w}}{A} \pm \frac{M}{2I}\left(\ODs - t_\textrm{nom}\right) \label{sigma_pz} \\
    A &= \frac{\pi}{4} \left(\ODs^2 - \IDs^2\right) \\
    I &= \frac{\pi}{64}\left(\ODs^4 - \IDs^4\right)
\end{align}
The max in equation (\ref{sigma_API}) for $\sigma_\textrm{API}$ is to account for the fact that $\sigma_\mathrm{pz}$ is double-valued, due to the $\pm$ sign in (\ref{sigma_pz}).

#### API RP 2RD utilisation
API RP 2RD utilisation, $U_\textrm{API}$, is defined as
\begin{equation}
    U_\textrm{API} = \frac{\sigma_\textrm{API}}{C_\mathrm{f}C_\mathrm{a}\sigma_\mathrm{y}}
\end{equation}
where $C_\mathrm{a} = 2/3$. The strength check for API RP 2RD then corresponds to the test $U_\textrm{API} \leq 1$.

## Cross-References
- [[Codechecks.md|Code checks]] -- overview of all code checks
- [[Codechecks,APISTD2RD.md|Code checks: API STD 2RD]] -- newer edition of this standard
- [[Lineresults,Codechecks.md|Line results: Code checks]] -- where these results are reported
- [[Linetypes,Stressdata.md|Line types: Stress data]] -- stress loading factors
- [[Linetypes,Structuredata.md|Line types: Structure data]] -- additional bending stiffness
- [[Referencesandlinks.md|References and links]] -- API RP 2RD reference
