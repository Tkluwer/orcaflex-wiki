---
title: "Waves: Handling of current"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Handlingofcurrent.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "60232d38ac727392bdc023dc46c74194b1dee65f.html"
topics: [current, nonlinear waves, wave-current interaction, Eulerian current, build-up period, ramping]
entities_referenced: ["Environment"]
concepts_referenced: [nonlinear wave theories, Eulerian current, current profile, wave direction, mean water level, build-up period, ramping, Airy waves]
related_pages: ["Waves,Nonlinearwavetheories.md", "Currenttheory.md", "Wavetheory.md"]
last_ingested: "2026-05-05"
---
# Waves: Handling of current

## Summary
This page describes how OrcaFlex handles the interaction between nonlinear wave theories and a spatially or temporally varying current. Since the nonlinear wave theories only account for a uniform Eulerian current, OrcaFlex applies a compromise: the wave is analysed assuming the current speed at the mean water level in the wave direction, then the general current profile is added by superposition after subtracting the uniform current used in the wave theory. The page also gives the modified formulas that apply during the build-up period when ramping is active.

## Key Content

Each of the nonlinear wave theories implemented allows for a uniform Eulerian current, but none are designed to deal with a current that varies with time or spatial location. As the theories are nonlinear, it is not possible to simply analyse the wave assuming zero current and then add in the current afterwards, as we do for Airy waves. Instead, we adopt the following compromise.

The current profile is defined as usual, and the current speed with which we analyse the wave is the component of current in the wave direction at the mean water level, $c_\textrm{mwl}$. The wave theory thus gives us the total fluid velocity, $\vec{v}_\mathrm{w}(\vec{x}, t; c_\textrm{mwl})$, at any given point $\vec{x}$ and time $t$, assuming a constant current velocity, $c_\textrm{mwl} \hat{\vec{w}}$, where $\hat{\vec{w}}$ is a vector in the wave direction. To adjust this value for a general current velocity profile, $\vec{c}(\vec{x}, t)$, we apply the formula

\begin{equation}
    \vec{v}(\vec{x}, t) = \vec{v}_\mathrm{w}(\vec{x}, t; c_\textrm{mwl}) - c_\textrm{mwl} \hat{\vec{w}} + \vec{c}(\vec{x}, t)
\end{equation}

so that the value of $\vec{v}(\vec{x}, t)$, the total fluid velocity at $\vec{x}$, now accounts for the general current profile. The compromise here is that the wave theory itself was applied assuming constant uniform current. In the case that $\vec{c}(\vec{x}, t) = c_\textrm{mwl} \hat{\vec{w}}$, the above formula reduces to $\vec{v}(\vec{x}, t) = \vec{v}_\mathrm{w}(\vec{x}, t; c_\textrm{mwl})$, as we would expect.

During the build-up period, we incorporate the ramping factor $R$

\begin{equation}
    \vec{v}(\vec{x}, t) = R\,[\vec{v}_\mathrm{w}(\vec{x}, t; c_\textrm{mwl}) - c_\textrm{mwl} \hat{\vec{w}}] + \vec{c}(\vec{x}, t)
\end{equation}

and if, in addition, the current is ramped, then the whole of the current profile has the ramping factor applied, so

\begin{equation}
    \vec{v}(\vec{x}, t) = R\,[\vec{v}_\mathrm{w}(\vec{x}, t; c_\textrm{mwl}) - c_\textrm{mwl} \hat{\vec{w}} + \vec{c}(\vec{x}, t)]
\end{equation}

## Cross-References
- [[Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] -- the theories this current-handling method applies to
- [[Currenttheory.md|Current theory]] -- how current profiles are defined
- [[Wavetheory.md|Wave theory]] -- overview of wave modelling including Airy waves

The following pages are referenced from this source but have not yet been ingested:
- Environment,Dataforregularwaves.htm#SeaCurrentSpeedInWaveDirection -- current in the wave direction
- Dynamicanalysis,Ramping.htm -- build-up period and ramping
- Environment,Currentdata.htm#SeaCurrentRamp -- current ramping
