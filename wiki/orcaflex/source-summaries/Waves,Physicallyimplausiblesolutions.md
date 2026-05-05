---
title: "Waves: Physically implausible solutions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Waves,Physicallyimplausiblesolutions.htm"
toc_path: "Theory|Environment theory|Waves"
source_hash: "70a5ae50615298e7252d5505b1882aace4bfcbbf.html"
topics: [nonlinear waves, physically implausible solutions, wave theory validity, stream function, Stokes' 5th, cnoidal, multiple crests, fluid velocity anomalies]
entities_referenced: []
concepts_referenced: [stream function theory, Stokes' 5th, cnoidal theory, nonlinear wave theories, physically implausible solutions, wave profile anomalies, multiple crests, fluid velocity inversion]
related_pages: ["Waves,Nonlinearwavetheories.md", "Waves,Rangesofapplicability.md", "Waves,Deanstreamfunctiontheory.md", "Waves,Stokes'5th.md", "Waves,Cnoidaltheory.md"]
last_ingested: "2026-05-05"
---
# Waves: Physically implausible solutions

## Summary
This page warns that misapplied nonlinear wave theories can produce mathematically valid but physically implausible results. Examples include wave profiles with multiple crests (from stream function or Stokes' 5th theory) and horizontal fluid velocities that increase with depth under a crest. OrcaFlex will issue warnings when such anomalies are detected, but cannot detect all possible issues -- notably, Stokes' 5th theory can produce wave profiles with inflection points other than at crest and trough. The user is ultimately responsible for judging the validity of results.

## Key Content

The nonlinear wave theories implemented in OrcaFlex each have their own ranges of applicability and limitations, as described above. It is possible to obtain a solution for a particular wave train which is physically implausible. For example, if the stream function or Stokes' 5th theories are misapplied, they may predict wave profiles with multiple crests. While these are valid solutions to the mathematical problem they address, they are not physically realistic. It may also be predicted, by any of the theories, that the horizontal fluid velocities under a crest increase with depth. Again, this is physically implausible. OrcaFlex will warn you if such unrealistic solutions occur; it is then up to you to judge the validity of the results.

It is not possible, however, for OrcaFlex to detect all such anomalies. In particular, you should be aware that the Stokes' 5th theory can predict wave profiles with points of inflection other than at crest and trough.

## Cross-References
- [[Waves,Nonlinearwavetheories.md|Nonlinear wave theories]] -- overview of the nonlinear theories
- [[Waves,Rangesofapplicability.md|Ranges of applicability]] -- how to choose the correct theory
- [[Waves,Deanstreamfunctiontheory.md|Dean stream function theory]] -- the stream function theory
- [[Waves,Stokes'5th.md|Stokes' 5th]] -- the Stokes' 5th order theory
- [[Waves,Cnoidaltheory.md|Cnoidal theory]] -- the cnoidal theory
