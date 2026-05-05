---
title: "Code checks: DNV ST F101"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Codechecks,DNVSTF101.htm"
toc_path: "Modelling, data and results|Lines|Code checks"
source_hash: "64cee2644bac7c06a053516d5002f102377ca3d6.html"
topics: [code checks, DNV ST F101, submarine pipelines, load controlled, displacement controlled, collapse pressure, burst pressure, local buckling, strain limit, simplified strain, unity check]
entities_referenced: [Line, Line Type, Code Check]
concepts_referenced: [DNV ST F101, load controlled condition, displacement controlled condition, local buckling, collapse pressure, burst pressure, CRA liner/clad, Luder factor, fabrication factor, safety class resistance, plastic moment reduction, girth weld factor, strain capacity, stress loading factors, homogeneous pipe, additional bending stiffness]
related_pages: [Codechecks.md, Codechecks,DNVOSF201.md, Codechecks,DNVfunctionalload.md, Lineresults,Codechecks.md, Lineresults,Stressstrain.md, Linetypes,Stressdata.md, Linetypes,Structuredata.md, Referencesandlinks.md]
last_ingested: "2026-05-05"
---
# Code checks: DNV ST F101

## Summary
Implements the DNV ST F101 (December 2021) standard for submarine pipeline systems. This is the most comprehensive code check in OrcaFlex, providing results for load-controlled and displacement-controlled local buckling criteria, tension utilisation, simplified strain (overbend), and simplified stress (sagbend). Legacy support is maintained for DNV OS F101 (2012). The code check accounts for CRA (corrosion resistant alloy) liner/clad materials. All results require load separation using the DNV functional load specification.

## Key Content

### Data

#### Functional load specified by
To allow the environmental load to be separated from the function load, you must nominate a functional load case on the [[Codechecks,DNVfunctionalload.md|DNV functional load]] page.

The following data are specified on the DNV ST F101 **properties**, **factors** and **CRA properties** pages.

### Properties

| Data | Symbol | Reference |
|------|--------|-----------|
| $P_\mathrm{min}$ | $P_\mathrm{min}$ | Minimum internal pressure; default ~ uses actual $p_\mathrm{i}$ |
| $t_\mathrm{2}$ | $t_\mathrm{2}$ | DNV ST F101, section 5, table 5-5; default ~ calculated as $(\ODs - \IDs)/2$ |
| $f_\mathrm{y}$ | $f_\mathrm{y}$ | DNV ST F101, section 5.3.3.3 |
| $f_\mathrm{u}$ | $f_\mathrm{u}$ | DNV ST F101, section 5.3.3.3 |
| Young's modulus | $E$ | Must supply non-zero value even if line type Young's modulus already specified |
| $\alpha_\mathrm{h}$ | $\alpha_\mathrm{h}$ | DNV ST F101, section 5.4.6.11, and section 7, tables 7-5 and 7-11 |
| Out of roundness | $O_\mathrm{0}$ | DNV ST F101, section 5.4.4.2 |
| Simplified strain limit | $\epsilon_\mathrm{lim}$ | DNV ST F101, section 13, table 13-5 |

### Load factors

| Factor | Symbol | Reference |
|--------|--------|-----------|
| Functional | $\gamma_\mathrm{F}$ | DNV ST F101, section 4, table 4-4 |
| Environmental | $\gamma_\mathrm{E}$ | DNV ST F101, section 4, table 4-4 |
| Condition | $\gamma_\mathrm{c}$ | DNV ST F101, section 4, table 4-5 |
| Reduced functional | $\gamma_\mathrm{RF}$ | Alternative smaller functional load factor (DNV ST F101, section 4, table 4-4) |

### Line type factors

| Factor | Symbol | Reference |
|--------|--------|-----------|
| Safety class resistance, load controlled | $\gamma_\mathrm{SC,LB}$ | DNV ST F101, section 5, table 5-2 |
| Safety class resistance, displacement controlled | $\gamma_\mathrm{SC,DC}$ | DNV ST F101, section 5, table 5-2 |
| Material resistance | $\gamma_\mathrm{m}$ | DNV ST F101, section 5, table 5-1 |
| Fabrication | $\alpha_\mathrm{fab}$ | DNV ST F101, section 5, table 5-4 |
| Girth weld | $\alpha_\mathrm{gw}$ | DNV ST F101, section 13.4.9 |
| Plastic moment reduction | $\alpha_\mathrm{pm}$ | DNV ST F101, section 5.4.6.8 |
| Strain capacity reduction | $\alpha_\mathrm{\epsilon c}$ | DNV ST F101, section 5.4.6.13 (not named in the standard) |
| Luder | $\alpha_\mathrm{mat}$ | DNV ST F101, section 5.4.6.11; default ~ means auto-calculated |

### CRA properties

| Data | Symbol | Reference |
|------|--------|-----------|
| $t_\mathrm{CRA}$ | $t_\mathrm{CRA}$ | DNV ST F101, section 5, table 5-5 |
| $f_\mathrm{y,CRA}$ | $f_\mathrm{y,CRA}$ | DNV ST F101, section 5.3.3.4 |
| $f_\mathrm{u,CRA}$ | $f_\mathrm{u,CRA}$ | DNV ST F101, section 5.3.3.4 |

### Results

**Note:** The effective tension, $T_\mathrm{e}$, and bend moment, $M$, are influenced by the stress loading factors or by homogeneous pipe additional bending stiffness before being used in the calculations below.

#### Load Separation
The environmental load is separated from the functional load. For the load-controlled case, the load is the effective tension $T_\mathrm{e}$ and the $x$ and $y$ bend moments $M_\mathrm{x}, M_\mathrm{y}$. For the displacement-controlled case, the load is the compressive strain $\epsilon$, given by max bending strain - direct tensile strain.

The loads are separated:
\begin{align}
    M_\mathrm{x,E}(t) &= M_\mathrm{x}(t) - M_\mathrm{x,F} \\
    M_\mathrm{y,E}(t) &= M_\mathrm{y}(t) - M_\mathrm{y,F} \\
    T_\mathrm{e,E}(t) &= T_\mathrm{e}(t) - T_\mathrm{e,F} \\
    \epsilon_\mathrm{E}(t) &= \epsilon(t) - \epsilon_\mathrm{F}
\end{align}

Design load effects with reduced factor combinations:
\begin{align}
    T_\mathrm{e,Sd} &=
        \max(|\gamma_\mathrm{F}\gamma_\mathrm{c}T_\mathrm{e,F} + \gamma_\mathrm{E}T_\mathrm{e,E}|,
             |\gamma_\mathrm{RF}\gamma_\mathrm{c}T_\mathrm{e,F} + \gamma_\mathrm{E}T_\mathrm{e,E}|) \\
    M_\mathrm{Sd} &=
        \max(|\gamma_\mathrm{F}\gamma_\mathrm{c}M_\mathrm{F} + \gamma_\mathrm{E}M_\mathrm{E}|,
             |\gamma_\mathrm{RF}\gamma_\mathrm{c}M_\mathrm{F} + \gamma_\mathrm{E}M_\mathrm{E}|) \\
    \epsilon_\mathrm{Sd} &=
        \max(\gamma_\mathrm{F}\gamma_\mathrm{c}\epsilon_\mathrm{F} + \gamma_\mathrm{E}\epsilon_\mathrm{E},
             \gamma_\mathrm{RF}\gamma_\mathrm{c}\epsilon_\mathrm{F} + \gamma_\mathrm{E}\epsilon_\mathrm{E})
\end{align}

#### Pressure Containment (Burst Pressure)
\begin{equation}
    p_\mathrm{b} = \frac{2}{\sqrt{3}} \frac{2 t_\mathrm{2}}{\ODs-t_\mathrm{2}} f_\mathrm{cb}
\end{equation}
Or accounting for liner/clad material:
\begin{equation}
    p_\mathrm{b,com} = \frac{2}{\sqrt{3}} \frac{2 \left(t_\mathrm{2} f_\mathrm{cb} + t_\mathrm{CRA} f_\mathrm{y,CRA} \right)}{\ODs-t_\mathrm{2}-t_\mathrm{CRA}}
\end{equation}
where
\begin{equation}
    f_\mathrm{cb} = \min\left(f_\mathrm{y}, \frac{f_\mathrm{u}}{1.15}\right)
\end{equation}

#### Collapse Pressure
The characteristic resistance for external pressure (collapse pressure), $p_\mathrm{c}$, requires the solution of the third degree polynomial:
\begin{equation} \label{p_cPoly}
    \left(p_\mathrm{c}-p_\mathrm{el}\right) \left(p_\mathrm{c}^2 - p_\mathrm{p}^2\right) = p_\mathrm{c}p_\mathrm{el}p_\mathrm{p}O_\mathrm{0}\frac{\ODs}{t_\mathrm{2}}
\end{equation}
where
\begin{align}
    p_\mathrm{p} &= 2f_\mathrm{y}\alpha_\textrm{fab}(t_\mathrm{2}/\ODs) \\
    p_\mathrm{el} &= 2E\frac{(t_\mathrm{2}/\ODs)^3}{1-\nu^2} \\
    \nu &= \text{Poisson ratio}
\end{align}

**Analytical solution** (from DNV ST F101, section 13.4.7):
\begin{equation}
    p_\mathrm{c} = y - \frac{b}{3}
\end{equation}
where
\begin{align}
    b &= -p_\mathrm{el} \\
    c &= -\left(p_\mathrm{p}^2 + p_\mathrm{p}p_\mathrm{el}O_\mathrm{0}\frac{\ODs}{t_\mathrm{2}}\right) \\
    d &= p_\mathrm{el}p_\mathrm{p}^2 \\
    u &= \frac{1}{3}\left(\frac{-b^2}{3} + c\right) \\
    v &= \frac{1}{2}\left(\frac{2b^3}{27} - \frac{bc}{3} + d\right) \\
    \Phi &= \cos^{-1}\left(\frac{-v}{\sqrt{-u^3}}\right) \\
    y &= -2\sqrt{-u} \cos\left(\frac{\Phi}{3} + \frac{60\pi}{180}\right)
\end{align}

To calculate the collapse pressure $p_\mathrm{c,com}$ accounting for liner/clad material, $t_\mathrm{2}$, $p_\mathrm{p}$, and $p_\mathrm{el}$ are replaced by $t_\mathrm{2} + t_\mathrm{CRA}$, $p_\mathrm{p,com}$, and $p_\mathrm{el,com}$ respectively, where:
\begin{align}
    p_\mathrm{p,com} &= f_\mathrm{y}\alpha_\textrm{fab}\frac{2t_\mathrm{2}}{\ODs} + f_\mathrm{y,CRA} \frac{2t_\mathrm{CRA}}{\ODs - 2t_\mathrm{2}} \\
    p_\mathrm{el,com} &= 2E\left(\frac{t_\mathrm{2} + t_\mathrm{CRA}}{\ODs}\right)^3\frac{\alpha_\mathrm{el}}{1-\nu^2} \\
    \alpha_\mathrm{el} &= 1 - 1.85 \frac{t_\mathrm{CRA}}{t_\mathrm{2}} + 1.7 \left(\frac{t_\mathrm{CRA}}{t_\mathrm{2}}\right)^2
\end{align}

### DNV ST F101 Load Controlled
\begin{equation}
    \begin{cases}
        \left[\gamma_\mathrm{m}\gamma_\mathrm{SC,LB}\cfrac{|M_\mathrm{Sd}|}{\alpha_\mathrm{pm} \left( \alpha_\mathrm{c,BS} M_\mathrm{p} + \alpha_\mathrm{c,CRA}M_\mathrm{p,CRA} \right)}
        + \left(\cfrac{\gamma_\mathrm{m}\gamma_\mathrm{SC,LB}T_\mathrm{e,Sd}}{\alpha_\mathrm{c,BS}S_\mathrm{p} + \alpha_\mathrm{c,CRA}S_\mathrm{p,CRA}}\right)^2\right]^2
        + \left(\gamma_\mathrm{p,com}\cfrac{p_\mathrm{i} - p_\mathrm{o}}{\alpha_\mathrm{c,com}p_\mathrm{b,com}}\right)^2
        & \text{if $p_\mathrm{i} \gt p_\mathrm{o}$} \\
        \left[\gamma_\mathrm{m}\gamma_\mathrm{SC,LB}\cfrac{|M_\mathrm{Sd}|}{\alpha_\mathrm{pm} \left(\alpha_\mathrm{c,BS}M_\mathrm{p} + \alpha_\mathrm{c,CRA}M_\mathrm{p,CRA} \right)}
        + \left(\cfrac{\gamma_\mathrm{m}\gamma_\mathrm{SC,LB}T_\mathrm{e,Sd}}{\alpha_\mathrm{c,BS}S_\mathrm{p} + \alpha_\mathrm{c,CRA}S_\mathrm{p,CRA}}\right)^2\right]^2
        + \left(\gamma_\mathrm{m}\gamma_\mathrm{SC,LB}\cfrac{p_\mathrm{o} - P_\textrm{min}}{p_\mathrm{c,com}}\right)^2
        & \text{otherwise}
    \end{cases}
\end{equation}
where
\begin{align}
    S_\mathrm{p} &= f_\mathrm{y}\pi(\ODs - t_\mathrm{2})t_\mathrm{2} \\
    M_\mathrm{p} &= f_\mathrm{y}(\ODs - t_\mathrm{2})^2t_\mathrm{2} \\
    S_\mathrm{p,CRA} &= f_\mathrm{y,CRA}\pi(\ODs - 2t_\mathrm{2} - t_\mathrm{CRA})t_\mathrm{CRA} \\
    M_\mathrm{p,CRA} &= f_\mathrm{y,CRA}(\ODs - 2t_\mathrm{2} - t_\mathrm{CRA})^2t_\mathrm{CRA} \\
    \alpha_\mathrm{c,BS} &= 1 + \beta_\mathrm{com}\left( \frac{f_\mathrm{u}}{f_\mathrm{y}} - 1 \right) \\
    \alpha_\mathrm{c,CRA} &= 1 + \beta_\mathrm{com}\left( \frac{f_\mathrm{u,CRA}}{f_\mathrm{y,CRA}} - 1 \right) \\
    \gamma_\mathrm{p,com} &=
        \begin{cases}
            1 - \beta_\mathrm{com} & \text{if $\cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b,com}} \lt \cfrac{2}{3}$} \\
            1 - 3\beta_\mathrm{com}\left(1 - \cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b,com}}\right) & \textrm{otherwise}
        \end{cases} \\
    \beta_\mathrm{com} &= \frac{1}{90} \left(60 - \frac{\ODs}{t_\mathrm{2} + t_\mathrm{CRA}}\right) \\
    \alpha_\mathrm{c,com} &= 1 + \frac{\beta_\mathrm{com}}{t_\mathrm{2} + t_\mathrm{CRA}}\left( t_\mathrm{2} \frac{f_\mathrm{u}}{f_\mathrm{y}} + t_\mathrm{CRA} \frac{f_\mathrm{u,CRA}}{f_\mathrm{y,CRA}} \right) - \beta_\mathrm{com}
\end{align}

### DNV OS F101 Load Controlled (Legacy)
Legacy support for the DNV OS F101 2012 load-controlled code check result is also available. See the source for full equations.

### DNV ST F101 Tension Utilisation
\begin{equation}
    \frac{T_\mathrm{e,Sd}}{S_\mathrm{p}}
\end{equation}
The valid range for the load-controlled criteria is $T_\mathrm{e,Sd}/S_\mathrm{p} \lt 0.4$ (DNV ST F101, section 5.4.6.6 and 5.4.6.10).

### DNV ST F101 Displacement Controlled
\begin{equation}
    \begin{cases}
        \gamma_\mathrm{SC,DC}\cfrac{\epsilon_\mathrm{Sd}}{\epsilon_\mathrm{c}(t_\mathrm{2} + t_\mathrm{CRA}, P_\textrm{min} - p_\mathrm{o})}
        & \text{if $\epsilon_\mathrm{Sd} \geq 0$ and $p_\mathrm{i} \geq p_\mathrm{o}$} \\
        \left[\gamma_\mathrm{SC,DC}\cfrac{\epsilon_\mathrm{Sd}}{\epsilon_\mathrm{c}(t_\mathrm{2}, 0)}\right]^{0.8}
        + \gamma_\mathrm{m}\gamma_\mathrm{SC,LB}\cfrac{p_\mathrm{o} - P_\textrm{min}}{p_\mathrm{c}}
        & \text{if $\epsilon_\mathrm{Sd} \geq 0$ and $p_\mathrm{i} \lt p_\mathrm{o}$} \\
        0
        & \text{otherwise ($\epsilon_\mathrm{Sd} \lt 0$)}
    \end{cases}
\end{equation}
where
\begin{align}
    \epsilon_\mathrm{c}(t, p_\textrm{net}) &=\alpha_\mathrm{\epsilon c} \alpha_\mathrm{p} \alpha_\mathrm{mat} \tilde{\epsilon}(t) \\
    \tilde{\epsilon}(t) &= \left(\frac{t}{\ODs} - 0.01\right)\left(\frac{0.85}{\alpha_\mathrm{h}}\right)^{1.5}\alpha_\mathrm{gw} \\
    \alpha_\mathrm{p} &= 1 + \frac{20}{3} \left(\frac{p_\textrm{net}}{p_\mathrm{b,com}}\right)^2
\end{align}
The Luder factor, $\alpha_\mathrm{mat}$, can be user specified. If a value of ~ is given, it will be calculated as:
\begin{equation}
    \begin{cases}
        1 & \text{if $\tilde{\epsilon} \alpha_\mathrm{p} \gt 0.025$} \\
        0.6 & \text{if $\tilde{\epsilon} \alpha_\mathrm{p} \lt 0.015$} \\
        0.6 + 40(\tilde{\epsilon} \alpha_\mathrm{p} - 0.015) & \text{otherwise}
    \end{cases}
\end{equation}

**Note:** This result is not available at arc lengths where the line type uses hysteretic, externally calculated, or static-dynamic axial stiffness. These axial stiffness data sources do not permit derivation of the direct tensile strain result.

### DNV OS F101 Displacement Controlled (Legacy)
Legacy support for the DNV OS F101 2012 displacement-controlled code check. See source for equation.

**Note:** Same limitation as ST F101 displacement controlled -- not available for hysteretic/externally calculated/static-dynamic axial stiffness.

### DNV ST F101 Simplified Strain
Represents the simplified laying criteria for the *overbend*, given in section 13, DNV ST F101:
\begin{equation}
    \frac{|\epsilon_\mathrm{zz}|}{\epsilon_\textrm{lim}}
\end{equation}
where $\epsilon_\mathrm{zz}$ is the worst zz strain and $\epsilon_\textrm{lim}$ is given the appropriate value from table 13-5, DNV ST F101, using criterion I or II for static or dynamic analysis respectively.

**Note:** Not available at arc lengths where the line type uses hysteretic, externally calculated, or static-dynamic axial stiffness.

### DNV OS F101 Simplified Stress
Represents the simplified laying criteria for the *sagbend*, section 13, DNV ST F101:
\begin{equation}
    \frac{\sigma_\mathrm{vm}}{0.87f_\mathrm{y}}
\end{equation}
where $\sigma_\mathrm{vm}$ is the max von Mises stress.

## Cross-References
- [[Codechecks.md|Code checks]] -- overview of all code checks
- [[Codechecks,DNVOSF201.md|Code checks: DNV OS F201]] -- related DNV standard (dynamic risers)
- [[Codechecks,DNVfunctionalload.md|Code checks: DNV functional load]] -- shared functional load specification
- [[Lineresults,Codechecks.md|Line results: Code checks]] -- where these results are reported
- [[Lineresults,Stressstrain.md|Line results: Stress/Strain]] -- max bending strain, direct tensile strain, worst zz strain, max von Mises stress
- [[Linetypes,Stressdata.md|Line types: Stress data]] -- stress loading factors
- [[Linetypes,Structuredata.md|Line types: Structure data]] -- Young's modulus, Poisson ratio, axial stiffness types, additional bending stiffness
- [[Referencesandlinks.md|References and links]] -- DNV ST F101 and DNV OS F101 references
