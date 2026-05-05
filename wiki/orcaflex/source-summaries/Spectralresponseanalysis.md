---
title: "Spectral response analysis"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Spectralresponseanalysis.htm"
toc_path: "Theory"
source_hash: "20173baacbc16d6c313b3698d9d10fb33816fc3d.html"
topics: ["dynamics", "spectral-response", "RAO", "FFT", "frequency-domain", "time-domain", "random-wave", "nonlinear"]
entities_referenced: ["Vessel"]
concepts_referenced: ["spectral-response-analysis", "RAO", "FFT", "frequency-domain", "time-domain", "response-calculation", "power-spectral-density", "frequency-leakage", "Nyquist-frequency"]
related_pages: ["Dynamicanalysis,Frequencydomainsolution.md", "Environment,Dataforresponsecalculation.md", "Environment,Wavedata.md", "Generaldata,Responsecalculation.md", "Generaldata,Logging.md"]
last_ingested: "2026-05-05"
---
# Spectral response analysis

## Summary
This page describes OrcaFlex's spectral response analysis capability, which determines response RAOs from a random-wave time domain simulation using FFT, rather than a frequency domain solve. The method's key advantage is that nonlinearities are handled implicitly through the fully nonlinear time domain simulation, avoiding the need for special linearisation techniques. The page covers the random wave type required, spectral calculation details including the selection of FFT-efficient sample counts, RAO calculation, and precautions against frequency leakage. A warning notes that generated RAOs are not always accurate.

## Key Content

### Overview
The **spectral response analysis** capability allows you to determine the response characteristics for any OrcaFlex result. It produces output similar to a **frequency domain solve** but the calculation is based on a random wave **time domain** simulation. Results are transformed into the frequency domain using a **fast Fourier transform (FFT)** and the spectral response is calculated. The final output is the **response amplitude operator (RAO)** for the result of interest.

### Time domain random wave for spectral response analysis
To calculate spectral response you must first perform a random-wave time-domain simulation. You must specify a single wave train with wave type of **response calculation**. This random wave type has a **truncated white noise spectrum** with the energy spread evenly over a user-defined range of frequencies.

### Spectral response calculation details
The analysis starts from the time history of the result, covering the response calculation simulation period. The duration of this period, together with the logging interval $\delta t$, determine the total number of samples available for the FFT.

**Sample selection**: OrcaFlex does not necessarily use all available samples -- the FFT is slow when the time history size is a large prime or product of large primes. Suppose $N$ is the total number of available samples. OrcaFlex chooses a value $M$ with properties: (i) $M \leq N$ and (ii) the FFT can be calculated quickly and efficiently for $M$ samples. Having chosen $M$, OrcaFlex selects the $M$ samples from the original time history that are closest to the end of the simulation.

**PSD calculation**: OrcaFlex calculates the power spectral density (PSD) of these $M$ samples using the FFT. The PSD is denoted $\{f_i, P_i\}$ for $i=1,2,\ldots,M/2$. The values $f_i$ are integer multiples of the FFT's fundamental frequency, $\Delta f = 1/(\delta t M)$, given by $f_i = i\Delta f$. The maximum frequency, $(M/2)\Delta f = 1/(2\delta t)$, is the Nyquist critical frequency.

**RAO calculation**:
\begin{equation}
    R_i = \sqrt{\frac{P_i}{S_i}} \text{ for }i=1,2,\ldots,\frac{M}{2}
\end{equation}
where $R_i$ is the RAO at frequency $f_i$ and $S_i$ is the spectral density at frequency $f_i$ for the response calculation random wave.

> **Notes:**
> - Provided that a response calculation wave type has been selected, the waves page of the environment data form reports the value of $M$ which will be used.
> - Only frequencies which lie in the **target frequency range** are used for wave components. Consequently, there may be fewer than $M/2$ wave components.

### Spectral response random wave components
It is important that the random wave components have frequencies which match those produced by the FFT. This is because of **frequency leakage** -- a phenomenon of the FFT which would occur if component frequencies did not match FFT frequencies, making the output noisy.

The response calculation wave components are selected with frequencies that are also integer multiples of $\Delta f$, avoiding frequency leakage.

Not all frequencies are used because simulating a wave with that many components (for large $M/2$) would be prohibitive. You control the frequency range with the **target frequency range** data on the environment data form.

### Comparison with traditional frequency domain methods
For frequency domain approaches, each nonlinearity must be handled in special ways. However, by calculating RAOs using a **fully nonlinear time domain simulation** and then transforming to the frequency domain using Fourier transform methods, the nonlinearities are included in the calculation **automatically**.

The advantage is that **nonlinearities can be handled implicitly** without the need for special, bespoke linearisation techniques.

> **Warning:** The generated response RAOs are **not always accurate**. Depending on the type of system, it may be impossible to calculate good quality response RAOs using this method. You must use the output with caution.

## Cross-References
- [[Dynamicanalysis,Frequencydomainsolution.md|Frequency domain solution]] -- traditional frequency domain approach for comparison
- [[Environment,Wavedata.md|Wave data]] -- wave type (response calculation), number of wave trains
- [[Environment,Dataforresponsecalculation.md|Environment: Response calculation data]] -- target frequency range
- [[Generaldata,Responsecalculation.md|General data: Response calculation]] -- simulation period
- [[Generaldata,Logging.md|General data: Logging]] -- logging interval
