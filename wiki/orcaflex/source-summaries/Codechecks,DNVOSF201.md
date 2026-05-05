---
title: "Code checks: DNV OS F201"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Codechecks,DNVOSF201.htm"
toc_path: "Modelling, data and results|Lines|Code checks"
source_hash: "b6a27d8afc7e6ddc359994122fecd215dd688f92.html"
topics: [code checks, DNV OS F201, dynamic risers, LRFD, WSD, collapse pressure, burst pressure, load factors, unity check]
entities_referenced: [Line, Line Type, Code Check]
concepts_referenced: [DNV OS F201, LRFD, WSD, load and resistance factor design, working stress design, burst resistance pressure, collapse pressure, load separation, environmental load, functional load, safety class factor, material resistance, fabrication factor, stress loading factors, homogeneous pipe, additional bending stiffness]
related_pages: [Codechecks.md, Codechecks,DNVSTF101.md, Codechecks,DNVfunctionalload.md, Lineresults,Codechecks.md, Linetypes,Stressdata.md, Linetypes,Structuredata.md, Referencesandlinks.md]
last_ingested: "2026-05-05"
---
# Code checks: DNV OS F201

## Summary
Implements the DNV OS F201 (October 2010) standard for dynamic risers. Provides two design formats: Load and Resistance Factor Design (LRFD) and Working Stress Design (WSD). Both require separation of environmental and functional loads using the DNV functional load specification. Results include derived burst resistance pressure and collapse pressure calculations, with all code checks presented as unity checks.

## Key Content

### Data

#### Functional load specified by
To allow the environmental load to be separated from the function load, you must nominate a functional load case on the [[Codechecks,DNVfunctionalload.md|DNV functional load]] page.

The following data are specified on the DNV OS F201 **properties** and **factors** pages.

### Properties

#### $\boldsymbol{P_\mathrm{min}}$
The minimum internal pressure that can be sustained. The default value ~ tells OrcaFlex to use the actual internal pressure, $p_\mathrm{i}$, of the line at the arc length for which we are calculating results. A value other than the default will be applied at all arc lengths which use this line type.

#### $\boldsymbol{t_\mathrm{2}}$
See DNV OS F201, section 5, C 203. The default value ~ means that $t_\mathrm{2}$ will be calculated as $(\ODs - \IDs)/2$.

#### $\boldsymbol{f_\mathrm{y}}$
See DNV OS F201, table 5-5.

#### $\boldsymbol{f_\mathrm{u}}$
See DNV OS F201, table 5-5.

#### Young's modulus, $\boldsymbol{E}$
The modulus of elasticity. Even if you have specified, separately, the line type Young's modulus, you must also supply a (non-zero) value here.

#### Out of roundness, $\boldsymbol{f_\mathrm{0}}$
See DNV OS F201, section 5, G 201.

### Load factors

| Factor | Symbol | Reference |
|--------|--------|-----------|
| Functional | $\gamma_\mathrm{F}$ | DNV OS F201, table 5-2 |
| Environmental | $\gamma_\mathrm{E}$ | DNV OS F201, table 5-2 |
| Condition | $\gamma_\mathrm{c}$ | DNV OS F201, table 5-11 |
| Moment condition | $\gamma_\mathrm{cm}$ | DNV OS F201, section 5, D 707 |
| Reduced functional | $\gamma_\mathrm{RF}$ | DNV OS F201, table 5-2 |
| Reduced environmental | $\gamma_\mathrm{RE}$ | DNV OS F201, table 5-2 |

The moment condition factor $\gamma_\mathrm{cm}$: DNV OS F201, section 5, D 707 states that, if the bending moment can be assumed secondary, the bending moment used in the code checks may be multiplied by a condition factor. It is not, however, included explicitly in the DNV equations. OrcaFlex implements this by applying $\gamma_\mathrm{cm}$ to the bend moment contributions in the LRFD and WSD results.

The reduced functional $\gamma_\mathrm{RF}$ and reduced environmental $\gamma_\mathrm{RE}$ factors define alternative, smaller load factors to satisfy the requirement (DNV OS F201, table 5-2) that, if the functional/environmental load effect reduces the combined load effect, a smaller factor shall be used.

### Line type factors

| Factor | Symbol | Reference |
|--------|--------|-----------|
| Safety class factor | $\gamma_\mathrm{SC}$ | DNV OS F201, table 5-3 |
| Material resistance | $\gamma_\mathrm{m}$ | DNV OS F201, table 5-4 |
| Fabrication factor | $\alpha_\mathrm{fab}$ | DNV OS F201, table 5-7 |
| WSD usage | $\eta$ | DNV OS F201, table 5-8 |

### Results

**Note:** The effective tension, $T_\mathrm{e}$, and bend moment, $M$, are influenced by the stress loading factors or by homogeneous pipe additional bending stiffness before being used in the calculations below.

#### Derived Values
The burst resistance pressure, $p_\mathrm{b}$, is used when the internal pressure is greater than the external pressure:
\begin{equation}
    p_\mathrm{b} = \frac{2}{\sqrt{3}} \frac{2t_\mathrm{2}}{\ODs-t_\mathrm{2}} \min\left(f_\mathrm{y}, \frac{f_\mathrm{u}}{1.15}\right)
\end{equation}

The collapse pressure, $p_\mathrm{c}$, is used when the external pressure is greater than the internal pressure, and requires the solution of the third degree polynomial:
\begin{equation}
    \left(p_\mathrm{c}-p_\mathrm{el}\right) \left(p_\mathrm{c}^2 - p_\mathrm{p}^2\right) = p_\mathrm{c}p_\mathrm{el}p_\mathrm{p}f_\mathrm{0}\frac{\ODs}{t_\mathrm{2}}
\end{equation}
where
\begin{align}
    p_\mathrm{p} &= 2f_\mathrm{y}\alpha_\textrm{fab}(t_\mathrm{2}/\ODs) \\
    p_\mathrm{el} &= 2E\frac{(t_\mathrm{2}/\ODs)^3}{1-\nu^2} \\
    \nu &= \text{Poisson ratio}
\end{align}
The analytical solution to this polynomial is given in section 13, D 700, DNV OS F101 and is reproduced in [[Codechecks,DNVSTF101.md|code checks: DNV ST F101]].

### Load Separation
The environmental load is separated from the functional load obtained from the functional load case. The load at time $t$ in the currently active model is taken to be the combined load, $L(t)$, which can be treated (see appendix C in DNV OS F201) as a linear superposition of the environmental load, $L_\mathrm{E}(t)$, and the functional load, $L_\mathrm{F}$:
\begin{align}
    M_\mathrm{x,E}(t) &= M_\mathrm{x}(t) - M_\mathrm{x,F} \\
    M_\mathrm{y,E}(t) &= M_\mathrm{y}(t) - M_\mathrm{y,F} \\
    T_\mathrm{e,E}(t) &= T_\mathrm{e}(t) - T_\mathrm{e,F}
\end{align}
Note that the DNV OS F201 LRFD result, when the model is in the static state and the functional load is specified by the current model, will therefore have no environmental load contribution.

The required design load effects $T_\mathrm{e,d}$ and $|M_\mathrm{d}|$ are given by:
\begin{align}
    T_\mathrm{e,d} &= \gamma_\mathrm{F}T_\mathrm{e,F} + \gamma_\mathrm{E}T_\mathrm{e,E} \\
    M_\mathrm{x,d} &= \gamma_\mathrm{F}M_\mathrm{x,F} + \gamma_\mathrm{E}M_\mathrm{x,E} \\
    M_\mathrm{y,d} &= \gamma_\mathrm{F}M_\mathrm{y,F} + \gamma_\mathrm{E}M_\mathrm{y,E} \\
    |M_\mathrm{d}| &= \sqrt{M_\mathrm{x,d}^2 + M_\mathrm{y,d}^2}
\end{align}
To account for the reduced environmental and functional load factors, each load effect is evaluated four times, using all the different permutations of the load factors ($\gamma_\mathrm{F}$ and $\gamma_\mathrm{E}, \gamma_\mathrm{RF}$ and $\gamma_\mathrm{RE}, \gamma_\mathrm{RF}$ and $\gamma_\mathrm{E}$, and $\gamma_\mathrm{F}$ and $\gamma_\mathrm{RE}$), and the combination yielding the largest magnitude is used in each case. This means that a different combination of factors might be used for the tension and the moment.

### DNV OS F201 LRFD format
\begin{equation} \label{LRFD}
    \begin{cases}
        \gamma_\mathrm{c}\gamma_\mathrm{m}\gamma_\mathrm{SC}\left[\gamma_\mathrm{cm}\cfrac{|M_\mathrm{d}|}{M_\mathrm{k}}\sqrt{1-\left(\cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b}}\right)^2} + \left(\cfrac{T_\mathrm{e,d}}{T_\mathrm{k}}\right)^2\right] + \left(\cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b}}\right)^2
        & \text{if $p_\mathrm{i} \gt p_\mathrm{o}$ and $p_\mathrm{i}-p_\mathrm{o} \lt p_\mathrm{b}$} \\
        \gamma_\mathrm{c}\gamma_\mathrm{m}\gamma_\mathrm{SC}\left(\cfrac{T_\mathrm{e,d}}{T_\mathrm{k}}\right)^2 + \left(\cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b}}\right)^2
        & \text{if $p_\mathrm{i} \gt p_\mathrm{o}$ and $p_\mathrm{i}-p_\mathrm{o} \geq p_\mathrm{b}$} \\
        (\gamma_\mathrm{c}\gamma_\mathrm{m}\gamma_\mathrm{SC})^2\left[\gamma_\mathrm{cm}\cfrac{|M_\mathrm{d}|}{M_\mathrm{k}} + \left(\cfrac{T_\mathrm{e,d}}{T_\mathrm{k}}\right)^2\right]^2 + (\gamma_\mathrm{c}\gamma_\mathrm{m}\gamma_\mathrm{SC})^2\left(\cfrac{p_\mathrm{o} - P_\textrm{min}}{p_\mathrm{c}}\right)^2
        & \text{otherwise ($p_\mathrm{i} \leq p_\mathrm{o}$)}
    \end{cases}
\end{equation}
where
\begin{align}
    M_\mathrm{k} &= f_\mathrm{y}\alpha_\mathrm{c}(\ODs - t_\mathrm{2})^2t_\mathrm{2} \\
    T_\mathrm{k} &= f_\mathrm{y}\alpha_\mathrm{c}\pi(\ODs - t_\mathrm{2})t_\mathrm{2} \\
    \alpha_\mathrm{c} &= \min\left\{1.2, (1 - \beta) + \beta\frac{f_\mathrm{u}}{f_\mathrm{y}}\right\} \\
    \beta &=
        \begin{cases}
            0.4 + q_\mathrm{h} & \text{if $\ODs/t_\mathrm{2} \lt 15$} \\
            (0.4 + q_\mathrm{h})(60 - \ODs/t_\mathrm{2})/45 & \text{if $15 \leq \ODs/t_\mathrm{2} \lt 60$} \\
            0 & \text{otherwise ($\ODs/t_\mathrm{2} \geq 60$)}
        \end{cases} \\
    q_\mathrm{h} &= \frac{2}{\sqrt{3}} \frac{\max(p_\mathrm{i} - p_\mathrm{o}, 0)}{p_\mathrm{b}}
\end{align}

**Note:** This analysis excludes the terms associated with accidental loads. Under DNV OS F201, accidental loads are not usually considered simultaneously with functional and environmental loads in global analyses. However, when conducting an SLS or ALS assessment, as per DNV OS F201, the environmental load effect factor, $\gamma_\mathrm{E}$, and the accidental load effect factor, $\gamma_\mathrm{A}$, both take the value 1.0, so the accidental loading could in principle be included in the OrcaFlex model alongside the environmental loading.

### DNV OS F201 WSD format
\begin{equation} \label{WSD}
    \begin{cases}
        \cfrac{\gamma_\mathrm{cm}\cfrac{|M|}{M_\mathrm{k}}\sqrt{1-\left(\cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b}}\right)^2} + \left(\cfrac{T_\mathrm{e}}{T_\mathrm{k}}\right)^2 + \left(\cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b}}\right)^2}{\eta^2}
        & \text{if $p_\mathrm{i} \gt p_\mathrm{o}$ and $p_\mathrm{i}-p_\mathrm{o} \lt p_\mathrm{b}$} \\
        \cfrac{\left(\cfrac{T_\mathrm{e}}{T_\mathrm{k}}\right)^2 + \left(\cfrac{p_\mathrm{i} - p_\mathrm{o}}{p_\mathrm{b}}\right)^2}{\eta^2}
        & \text{if $p_\mathrm{i} \gt p_\mathrm{o}$ and $p_\mathrm{i}-p_\mathrm{o} \geq p_\mathrm{b}$} \\
        \cfrac{\left[\gamma_\mathrm{cm}\cfrac{|M|}{M_\mathrm{k}} + \left(\cfrac{T_\mathrm{e}}{T_\mathrm{k}}\right)^2\right]^2 + \left(\cfrac{p_\mathrm{o} - P_\textrm{min}}{p_\mathrm{c}}\right)^2}{\eta^4}
        & \text{otherwise ($p_\mathrm{i} \leq p_\mathrm{o}$)}
    \end{cases}
\end{equation}

## Cross-References
- [[Codechecks.md|Code checks]] -- overview of all code checks
- [[Codechecks,DNVSTF101.md|Code checks: DNV ST F101]] -- related DNV standard (subsea pipelines)
- [[Codechecks,DNVfunctionalload.md|Code checks: DNV functional load]] -- shared functional load specification
- [[Lineresults,Codechecks.md|Line results: Code checks]] -- where these results are reported
- [[Linetypes,Stressdata.md|Line types: Stress data]] -- stress loading factors
- [[Linetypes,Structuredata.md|Line types: Structure data]] -- Young's modulus, Poisson ratio, additional bending stiffness
- [[Referencesandlinks.md|References and links]] -- DNV OS F201 reference
