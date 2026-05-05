---
title: "Waves: Ranges of applicability"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Rangesofapplicability.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "dc37086630911e5b1dae7f2d5b274dad105b389f.html"
topics: [wave theory selection, Ursell number, range of applicability, Stokes' 5th, cnoidal, Dean stream function, Airy wave, wave height, wave length, nominal depth]
entities_referenced: ["Environment"]
concepts_referenced: [Ursell number, wave theory applicability, Airy wave theory, Dean stream function theory, Stokes' 5th, cnoidal theory, wave length, nominal depth, wave height]
related_pages: ["Waves,Nonlinearwavetheories.md", "Waves,Deanstreamfunctiontheory.md", "Waves,Stokes'5th.md", "Waves,Cnoidaltheory.md", "Waves,Physicallyimplausiblesolutions.md", "Waves,Breakingwaves.md"]
last_ingested: "2026-05-05"
---
# Waves: Ranges of applicability

## Summary
This page provides practical guidance on selecting the appropriate wave theory for a given regular wave train, based on water depth, wave height, and wave period. It introduces the Ursell number $U = HL^2/d^3$ as the key discriminant: $U \ll 40$ calls for Stokes' 5th or Dean, $U \approx 40$ for Dean, and $U \gg 40$ for cnoidal or Dean. Dean's stream function theory is recommended as the most robust and generally applicable method. The page emphasises that users should validate Stokes' 5th or cnoidal results by comparison with Dean's stream function theory, and that OrcaFlex cannot automatically determine if a theory has been misapplied.

## Key Content

Regular wave trains are specified in OrcaFlex by water depth, wave height and wave period. Which wave theory should one choose for any given wave train? For a close-to-idealised infinitesimal wave in deep water, Airy wave theory is accurate. For less ideal waves, a nonlinear theory should be used -- but which one? Our advice is that you won't go far wrong with Dean's stream function theory. As a numerical best-fit method, it does not suffer from the possible truncation problems of the Stokes' 5th and cnoidal theories which depend on finite power series expansions. The stream function method is robust: in all circumstances it will, if it converges, give sensible results. By contrast, the other two methods may, if misapplied, give misleading results.

If you do wish to use either the Stokes' 5th or cnoidal method, you should check its validity by calculating the Ursell number $U$ given by

\begin{equation}
    U = \frac{H L^2}{d^3}
\end{equation}

where $H$ is wave height, $L$ is wavelength and $d$ is the nominal depth.

If $U{\lt}40$, then the waves are said to be short and Stokes' 5th may be used. For $U{\gt}40$, you have long waves and the cnoidal theory is appropriate. The stream function theory is applicable for any wave. The boundary value 40 should not be considered a hard and fast rule. In fact, for Ursell number close to 40, both Stokes' 5th theory and the cnoidal theory have inaccuracies and Dean's stream function method is recommended. In regions well away from Ursell number 40 then the relevant analytic theories (Stokes' 5th or cnoidal) perform very well.

Our recommendations are therefore:

| Ursell number | Recommended wave theory |
|---|---|
| ${\ll} 40$ | Dean or Stokes' 5th |
| $\approx 40$ | Dean |
| ${\gg} 40$ | Dean or cnoidal |

You should also carry out a further check on the validity of Stokes' 5th or cnoidal by comparing against the stream function theory. This is a very important point. OrcaFlex has no way of telling if a theory has been misapplied, other than giving warnings for obvious abuses -- it is up to you, the user, to make sure you are using an applicable theory. By comparing with the stream function theory a reliable check can be made -- and if two theories give the same answers then one should be filled with confidence!

## Cross-References
- [[Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] -- overview of available theories
- [[Waves,Deanstreamfunctiontheory.md|Dean stream function theory]] -- the recommended general-purpose theory
- [[Waves,Stokes'5th.md|Stokes' 5th]] -- deep water steep wave theory (valid for $U \ll 40$)
- [[Waves,Cnoidaltheory.md|Cnoidal theory]] -- shallow water long wave theory (valid for $U \gg 40$)
- [[Waves,Physicallyimplausiblesolutions.md|Physically implausible solutions]] -- what can go wrong when a theory is misapplied
- [[Waves,Breakingwaves.md|Breaking waves]] -- breaking wave height criterion

The following pages are referenced from this source but have not yet been ingested:
- Environment,Seabeddata.htm#NominalDepth -- nominal depth
