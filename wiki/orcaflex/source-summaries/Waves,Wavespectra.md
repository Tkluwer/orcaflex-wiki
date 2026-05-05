---
title: "Waves: Wave spectra"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Wavespectra.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "157c29edb96fc3accff70932979fd165402e1ecb.html"
topics: [wave spectra, ISSC, Bretschneider, Pierson-Moskowitz, JONSWAP, Gaussian swell, Ochi-Hubble, Torsethaugen, double-peaked spectra, significant wave height, peak frequency, random waves]
entities_referenced: ["Environment"]
concepts_referenced: [ISSC spectrum, Bretschneider spectrum, Pierson-Moskowitz spectrum, JONSWAP spectrum, Gaussian swell spectrum, Ochi-Hubble spectrum, Torsethaugen spectrum, double-peaked spectra, significant wave height, peak frequency, swell, wind sea, North Sea, wave trains]
related_pages: ["Wavetheory.md", "Environment,Wavedata.md"]
last_ingested: "2026-05-05"
---
# Waves: Wave spectra

## Summary
This page presents the mathematical definitions of all five standard wave frequency spectra available in OrcaFlex: ISSC (Bretschneider/modified Pierson-Moskowitz), JONSWAP, Gaussian swell, Ochi-Hubble, and Torsethaugen. It includes complete formulas, parameter descriptions, and important practical guidance. Notably, a warning is given that the two-peaked Ochi-Hubble and Torsethaugen spectra make no allowance for the directionality of swell and wind components, and it is often more appropriate to model a two-peaked sea state using two separate OrcaFlex wave trains.

## Key Content

### ISSC spectrum

The ISSC spectrum (also known as Bretschneider or modified Pierson-Moskowitz) is defined as

\begin{equation}
    S(f) =
    \frac{5}{16}H_\mathrm{s}^2\ f_\mathrm{m}^4\ f^{-5}\ \exp\left\{ -\frac{5}{4}\left( \frac{f}{f_\mathrm{m}} \right)^{-4}\right\}
\end{equation}

where $f$ is frequency. The other two parameters, the peak frequency $f_\mathrm{m}$ and the significant wave height $H_\mathrm{s}$, are data items.

For more details see Tucker 1991, page 107.

### JONSWAP spectrum

The JONSWAP spectrum is defined as

\begin{equation}
    S(f) = \frac{\alpha g^2}{16\pi^4}\ f^{-5}\
        \exp\left\{ -\frac{5}{4}\left( \frac{f}{f_\mathrm{m}} \right)^{-4}\right\} \gamma^b
\end{equation}

where

\begin{align}
    b &= \exp\left\{ -\frac{1}{2\sigma^2}\left( \frac{f}{f_\mathrm{m}}-1 \right)^2 \right\} \\
    \sigma &=
        \begin{cases}
            \sigma_1 \quad &\text{for $f\le f_\mathrm{m}$} \\
            \sigma_2 \quad &\text{for $f\gt f_\mathrm{m}$} \\
        \end{cases} \\
\end{align}

with $g$ the acceleration due to gravity and the remaining parameters $\gamma$, $\alpha$, $\sigma_1$ and $\sigma_2$ being data items.

For more details see Barltrop and Adams, page 277; Tucker 1991, page 108; Isherwood 1987.

### Gaussian swell spectrum

The Gaussian swell spectrum is based on the normal (or Gaussian) probability density function and is defined as

\begin{equation}
    S(f) = \left( \frac{H_\mathrm{s}}{4} \right) ^2\ \frac{1}{\sigma\sqrt{2\pi}}\
        \exp\left\{ -\frac{(f-f_\mathrm{m})^2}{2\sigma^2} \right\}
\end{equation}

where $H_\mathrm{s}$, $f_\mathrm{m}$ and $\sigma$ are the input data.

### Ochi-Hubble spectrum

The Ochi-Hubble spectrum allows double-peaked spectra to be set up, enabling you to represent sea states that include both a remotely generated swell and a local wind generated sea. See the Ochi-Hubble paper for full details.

*(An example graph shows the Ochi-Hubble spectrum and its two components.)*

The Ochi-Hubble spectrum is the sum of two separate component spectra -- the example graph shows the two components and their sum. The component with the lower frequency peak corresponds to the remotely-generated swell; that with the higher frequency peak corresponds to the local wind-generated sea. This is why the Ochi-Hubble spectrum is often called a two-peaked spectrum; however in practice, the resulting total spectrum typically has only one peak (from the remotely-generated swell) plus a *shoulder* of energy from the local wind-generated sea.

The component spectra are each determined by a set of three parameters -- $H_\mathrm{s_1}$, $f_\mathrm{m_1}$, $\lambda_1$ for the lower frequency component and $H_\mathrm{s_2}$, $f_\mathrm{m_2}$, $\lambda_2$ for the higher. In OrcaFlex you can either specify all these six parameters explicitly, or you can simply give the overall significant wave height $H_\mathrm{s}$ and tell OrcaFlex to automatically select the most probable six parameters for that value of $H_\mathrm{s}$ based on formulae given in the Ochi-Hubble paper (Table 2b).

The Ochi-Hubble spectrum is defined as

\begin{equation}
    S(f) = \sum_{j=1}^2 \left\{ \frac{\left(\frac{4\lambda_j+1}{4}\right)^{\lambda_j} f_{\mathrm{m}_j}^{4\lambda_j}H_{\mathrm{s}_j}^2}{4\Gamma(\lambda_j)} \right\}
    f^{-(4\lambda_j+1)}
    \exp\left\{ -\left(\frac{4\lambda_j+1}{4}\right) \left(\frac{f}{f_{\mathrm{m}_j}}\right)^{-4} \right\}
\end{equation}

### Torsethaugen spectrum

The Torsethaugen spectrum is another two-peaked spectrum, more suited to North Sea application than Ochi-Hubble. The formulae used to define the spectrum are taken from the Torsethaugen and Haver paper. The spectrum is defined by two user input parameters, $H_s$ and $T_p$ ($= 1/f_m$). In order to define the spectrum we must first define a number of other terms:

\begin{eqnarray}
a_1 & = & 0.5 \\
a_2 & = & 0.3 \\
a_3 & = & 6 \\
a_{10} & = & 0.7 \\
a_{20} & = & 0.6 \\
b_1 & = & 2\ \textrm{s} \\
G_0 & = & 3.26 \\
k_g & = & 35 \\
k_1 & = & 0.0016 \\
k_2 & = & 0.286 \\
k_3 & = & \frac{k_2}{k_1^{1/3}} \\
k_f & = & k_3 g^{-1/2} \\
F_e & = & 370,000\ \textrm{m} \\
a_f & = & k_f F_e^{1/6} \\
T_{pf} & = & a_f H_s^{1/3} \\
a_e & = & 2\ \textrm{sm}^{-1/2} \\
T_l & = & a_e H_s^{1/2} \\
T_u & = & 25\ \textrm{s} \\
\epsilon_l & = & \frac{T_{pf} - T_p}{T_{pf} - T_l} \\
\epsilon_u & = & \frac{T_p - T_{pf}}{T_u - T_{pf}} \\
\end{eqnarray}

**Note:** If $\epsilon_l \lt 0$ then $\epsilon_l$ is set to 0. If $\epsilon_l \gt 1$ then $\epsilon_l$ is set to 1. Likewise for $\epsilon_u$.

For wind dominated sea, $T_p \le T_{pf}$, we define

\begin{eqnarray}
R_w & = & (1 - a_{10}) \exp\{-(\epsilon_l/a_1)^2\} + a_{10} \\
H_1 & = & R_w H_s \\
T_{p1} & = & T_p \\
s_p & = & \frac{2\pi}{g}\frac{H_1}{T_{p1}^2} \\
\gamma & = & k_g s_p^{6/7} \\
H_2 & = & (1 - R_w^2)^{1/2} H_s \\
T_{p2} & = & T_{pf} + b_1 \\
\end{eqnarray}

For swell dominated sea, $T_p \gt T_{pf}$, we define

\begin{eqnarray}
R_s & = & (1 - a_{20}) \exp(-(\epsilon_u/a_2)^2) + a_{20} \\
H_1 & = & R_s H_s \\
T_{p1} & = & T_p \\
s_f & = & \frac{2\pi}{g}\frac{H_s}{T_{pf}^2} \\
\gamma_f & = & k_g s_f^{6/7} \\
\gamma & = & \gamma_f (1 + a_3 \epsilon_u) \\
H_2 & = & (1 - R_s^2)^{1/2} H_s \\
T_{p2} & = & a_f H_2^{1/3} \\
\end{eqnarray}

**Note:** If $\gamma \lt 1$ then $\gamma$ is set to 1.

These two branches of the formulation define $H_1$, $H_2$, $T_{p1}$, $T_{p2}$ and $\gamma$ which are then used to define the spectrum as

\begin{equation}
S(f) = \sum_{j=1}^2 E_j S_{jn}(f_{jn})
\end{equation}

where

\begin{eqnarray}
j & = & 1\ \textrm{is the primary sea system} \\
j & = & 2\ \textrm{is the secondary sea system} \\
f_{1n} & = & f T_{p1} \\
f_{2n} & = & f T_{p2} \\
\sigma & = &
    \begin{cases}
    0.07 \quad & \textrm{for $f_{1n} \le 1$} \\
    0.09       & \textrm{for $f_{1n} \gt 1$} \\
    \end{cases} \\
E_1 & = & (1/16) H_1^2 T_{p1} \\
E_2 & = & (1/16) H_2^2 T_{p2} \\
A_\gamma & = & \frac{1 + 1.1 \log_e(\gamma)^{1.19}}{\gamma} \\
S_{1n}(f_{1n}) & = & G_0 A_\gamma f_{1n}^{-4} \exp(-f_{1n}^{-4}) \gamma^{\exp\{-(1/2\sigma^2) (f_{1n} - 1)^2\}} \\
S_{2n}(f_{2n}) & = & G_0 f_{2n}^{-4} \exp(-f_{2n}^{-4}) \\
\end{eqnarray}

**Warning:** The two-peaked Ochi-Hubble and Torsethaugen spectra make no allowance for the directionality of the swell and wind components of the sea state. In reality the separate components frequently come from different directions. However, since an OrcaFlex wave train has a single principal direction, it is more appropriate to model a two-peaked sea state using two separate OrcaFlex wave trains, one for the swell component and one for the local wind generated component.

## Cross-References
- [[Wavetheory.md|Wave theory]] -- overview of random waves and frequency spectrum discretisation
- [[Environment,Wavedata.md|Environment: Wave data]] -- where wave spectra are selected as wave types

The following pages are referenced from this source but have not yet been ingested:
- Environment,DataforJONSWAPandISSCspectra.htm -- JONSWAP and ISSC data items
- Environment,DataforGaussianswellspectrum.htm -- Gaussian swell input data
- Environment,DataforOchi-Hubblespectrum.htm -- Ochi-Hubble data and parameters
- Referencesandlinks.htm#Tucker1991 -- Tucker 1991
- Referencesandlinks.htm#Barltrop1991 -- Barltrop and Adams
- Referencesandlinks.htm#Isherwood1987 -- Isherwood 1987
- Referencesandlinks.htm#OchiHubble1976 -- Ochi-Hubble paper
- Referencesandlinks.htm#TorsethaugenHaver2004 -- Torsethaugen and Haver paper
