---
title: "Fatigue analysis: How damage is calculated"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Fatigueanalysis,Howdamageiscalculated.htm"
toc_path: "Fatigue analysis"
source_hash: "17700504ae7b21432d3e45b607df7f393a867025.html"
topics: ["fatigue analysis", "damage calculation", "S-N curve", "T-N curve", "mean stress effects", "regular analysis", "rainflow analysis", "spectral analysis", "SHEAR7", "Goodman", "Soderberg", "Gerber", "Smith-Watson-Topper"]
entities_referenced: ["Line"]
concepts_referenced: ["S-N curves", "T-N curves", "endurance limit", "Palmgren-Miner rule", "rainflow cycle counting", "mean stress effects", "Goodman model", "Soderberg model", "Gerber model", "Smith-Watson-Topper model", "Dirlik's formula", "Rayleigh distribution", "spectral fatigue", "stress concentration factor", "thickness correction factor", "effective stress", "residual stress", "mooring fatigue damage", "SHEAR7 fatigue"]
related_pages: ["Fatigueanalysis,S-NandT-Ncurves.md", "Fatigueanalysis,Analysisdata.md", "Fatigueanalysis,Data.md", "Fatigueanalysis,Fatiguepoints.md", "Fatigueanalysis,Introduction.md", "Fatigueanalysis,Loadcasesdataforregularanalysis.md", "Fatigueanalysis,Loadcasesdataforrainflowanalysis.md", "Fatigueanalysis,Loadcasesdataforspectralanalysis.md", "Fatigueanalysis,LoadcasesdataforSHEAR7.md", "Lineresults,Stressstrain.md", "Lineresults,Forces.md", "Dynamicanalysis.md", "Dynamicanalysis,Timehistorysynthesis.md", "Environment,Wavedata.md", "Referencesandlinks.md"]
last_ingested: "2026-05-05"
---
# Fatigue analysis: How damage is calculated

## Summary
This page provides the complete mathematical framework for fatigue damage calculation in OrcaFlex. It covers the four-stage damage accumulation process (response calculation, load case damage, scaling by exposure, summation over load cases), the S-N curve damage function including the endurance limit, four mean stress correction models (Goodman, Soderberg, Gerber, Smith-Watson-Topper), and the specific damage summation formulas for regular, rainflow, spectral, T-N curve (mooring), and SHEAR7 fatigue methods. This is the most equation-dense page in the fatigue analysis topic group.

## Key Content

For each load case and fatigue point, OrcaFlex calculates damage values as follows:

1. The response, under that load case at that fatigue point, is calculated. For *homogeneous pipes* the ZZ stress variable is used. For *stress factor fatigue* then the stress is calculated based on the stress factors. For *mooring fatigue* the response variable is effective tension.
2. The value of **load case damage** corresponding to this response is calculated -- see below for details. This value represents the damage at that fatigue point due to *one occurrence* of that load case.
3. The load case damage values are scaled according to the exposure associated with that load case, to give a **total exposure damage** value for that load case and fatigue point.
4. Finally, these total exposure damage values are summed over all load cases, to obtain the **overall total damage** value at that specific fatigue point.

### Damage calculation using S-N curves

The S-N curve defines the number of cycles to failure, $N(S)$, for stress range $S$, and also defines an endurance limit, $F_\mathrm{L}$, below which no damage occurs. OrcaFlex uses these to calculate a damage value given by

$$
\begin{equation}
    D(S) =
        \begin{cases}
            1/N(S) & \text{if $S \gt F_\mathrm{L}$} \\
            0 & \text{if $S \leq F_\mathrm{L}$}
        \end{cases} \label{Damage}
\end{equation}
$$

The damage value $D$ can be thought of as the proportion of the fatigue life that is used up by one cycle of stress range $S$.

### Mean stress effects

S-N data are usually generated assuming that the mean stress, $\Sm$ is zero. The precise definition of mean stress, $\Sm$, depends on the analysis method being used:

1. For regular analysis, $\Sm$ is defined to be the mean of the min and max stress values associated with the stress range $\Sr$.
2. For rainflow analysis when the **mean calculation method** is specified as **overall mean**, $\Sm$ is the mean value of the local turning points in the stress time history. The same value of $\Sm$ is used for each half-cycle produced by the rainflow analysis, at this fatigue point.
3. For rainflow analysis when the **mean calculation method** is specified as **per half-cycle means**, $\Sm$ is the mean of the two local turning points that were used to define the stress range $\Sr$, and so each individual half-cycle has its associated mean value.
4. For spectral fatigue based on time domain simulation files, $\Sm$ is the mean of the time history used to determine the stress RAOs.
5. For spectral fatigue based on frequency domain simulation files, $\Sm$ is the static state value.

A non-zero value of mean stress will, generally speaking, require a modification of the stress range $S$ used in the damage equation. This modified value, the **effective stress** $\Se$, can be calculated by a number of different methods as follows.

The **Goodman** and **Soderberg** models are given by

$$
\begin{equation}
    \Se =
        \begin{cases}
            \cfrac{\Sr}{1 - \Sm/\Sref} & \text{if $0 \lt \Sm \lt \Sref$} \\
            \Sr & \text{if $-\Sref \lt \Sm \leq 0$}
        \end{cases}
\end{equation}
$$

where $\Sr$ is the true stress range, $\Sm$ is the mean stress and $\Sref$ is the reference stress as specified in the S-N data. For the Goodman model $\Sref$ is the tensile strength SMTS and for the Soderberg model $\Sref$ is the yield strength SMYS.

The **Gerber** model is

$$
\begin{equation}
    \Se = \frac{\Sr}{1 - (\Sm/\Sref)^2} \textrm{ if $-\Sref \lt \Sm \lt \Sref$}
\end{equation}
$$

where $\Sref$ is the tensile strength SMTS.

The **Smith-Watson-Topper** model is defined in terms of the R ratio

$$
\begin{equation}
    \Se = \Sr\sqrt{\frac{2}{1-R}}
\end{equation}
$$

where

$$
\begin{equation}
    \begin{aligned}
        R &=
            \begin{cases}
                \cfrac{\Smin}{\Smax} & \text{if $\Smax \neq 0$} \\
                0 & \text{otherwise} \\
            \end{cases} \\
        \Smin &=
            \begin{cases}
                S_1 & \text{if $|S_1| \lt |S_2|$} \\
                S_2 & \text{otherwise} \\
            \end{cases} \\
        \Smax &=
            \begin{cases}
                S_2 & \text{if $|S_1| \lt |S_2|$} \\
                S_1 & \text{otherwise} \\
            \end{cases} \\
        S_1 &= \Sm + \Sres + \Sr/2 \\
        S_2 &= \Sm + \Sres - \Sr/2 \\
        \Sres &= \textrm{residual stress as defined by the S-N data} \\
    \end{aligned}
\end{equation}
$$

### Regular analysis

For a regular analysis, the stress range $S$ is defined by $S = \Smax-\Smin$, where $\Smax$ and $\Smin$ are the maximum and minimum values of stress over the last simulated wave cycle. The associated single-occurrence load case damage value is then given by $D(\kappa S)$, where $\kappa$ is the product of the stress concentration factor and the thickness correction factor. If one of the mean stress effects methods is used, then the equivalent stress range $\Se$ is used for $S$.

### Rainflow analysis

For rainflow analysis, the stress time history is analysed using the rainflow cycle counting method. This gives a number of stress ranges for half-cycles, say $S_i$ where $i$ runs from 1 to the number of stress ranges. The associated single-occurrence load case damage value is then given by

$$
\begin{equation}
    \frac{1}{2} \sum D(\kappa S_i)
\end{equation}
$$

where the summation is over all the half-cycles and $\kappa$ is as for regular analysis. Note that the factor of $1/2$ arises because the rainflow algorithm counts half-cycles rather than full-cycles. If one of the mean stress effects methods is used, then the equivalent stress range is used for each $S_i$.

### Spectral analysis

For either of the spectral analysis methods, damage is calculated in the frequency domain by statistical methods. In either case, the calculation requires a power spectral density function (PSD) for response, obtained as follows.

For a **frequency domain** analysis, the PSD is obtained from a frequency domain simulation. This PSD is then used to calculate damage using either Dirlik's formula or the Rayleigh distribution. The stress concentration factor, thickness correction factor and mean stress effects are all accounted for in the spectral damage calculation.

For a **response RAOs** analysis, the response PSD is obtained from either a time domain response calculation or a frequency domain simulation. OrcaFlex calculates response RAOs which are then combined with the load case wave spectrum to give the response PSD. Once the response PSD is calculated, damage is calculated in exactly the same manner as for frequency domain spectral analysis.

For detailed references on how spectral fatigue analysis calculates damage from stress PSDs, we recommend:

1. Barltrop and Adams (1991), which has an excellent section on spectral fatigue analysis
2. Dirlik (1985), the original reference for Dirlik's stress range distribution formula

### Damage calculation using T-N curves

T-N curves are handled in an analogous way to S-N curves. A T-N curve defines the number of cycles to failure, $N(T)$, for effective tension range $T$.

As for S-N curves, OrcaFlex defines damage as

$$
\begin{equation}
    D(T) = \frac{1}{N(T)}
\end{equation}
$$

The summation of damage is then performed in an identical manner to that for S-N curves.

### Damage calculation for SHEAR7 fatigue

SHEAR7 fatigue is rather different from the other fatigue methods, in that the damage itself is calculated not by OrcaFlex, but by SHEAR7. OrcaFlex merely provides a means to collate, sum and plot the damage from a number of different SHEAR7 load cases in a convenient manner. This is done based on the damage rate output in the SHEAR7 `.plt` file; this value is multiplied by the load case exposure time to produce the damage associated with that load case.

## Cross-References
- [[Fatigueanalysis,S-NandT-Ncurves.md|S-N and T-N curves]]
- [[Fatigueanalysis,Analysisdata.md|Analysis data]] -- SCF and thickness correction factor
- [[Fatigueanalysis,Data.md|Data]] -- analysis types, damage calculation methods, cycle range distribution
- [[Fatigueanalysis,Fatiguepoints.md|Fatigue points]]
- [[Fatigueanalysis,Introduction.md|Introduction]] -- load case data and exposure
- [[Fatigueanalysis,Loadcasesdataforregularanalysis.md|Load cases data for regular analysis]] -- number of cycles
- [[Fatigueanalysis,Loadcasesdataforrainflowanalysis.md|Load cases data for rainflow analysis]] -- exposure time
- [[Fatigueanalysis,Loadcasesdataforspectralanalysis.md|Load cases data for spectral analysis]] -- spectral form and parameters
- [[Fatigueanalysis,LoadcasesdataforSHEAR7.md|Load cases data for SHEAR7]] -- SHEAR7 exposure time
- [[Lineresults,Stressstrain.md|Line results: Stress/Strain]] -- ZZ stress
- [[Lineresults,Forces.md|Line results: Forces]] -- effective tension
- [[Dynamicanalysis.md|Dynamic analysis]] -- frequency domain
- [[Dynamicanalysis,Timehistorysynthesis.md|Time history synthesis]]
- [[Environment,Wavedata.md|Wave data]] -- response calculation
- [[Referencesandlinks.md|References and links]] -- Barltrop & Adams, Dirlik, Maddox, Rychlik
