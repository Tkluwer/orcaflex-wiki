---
title: "Vessel types: How to check RAOs"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Vesseltypes,HowtocheckRAOs.htm"
toc_path: "Modelling, data and results|Vessels|Vessel types"
source_hash: "461736ce4d54831c83b9dd06823b40d0892181dc.html"
topics: [vessel types, RAOs, checking RAOs, troubleshooting, RAO quality, common problems]
entities_referenced: [Vessel, VesselType]
concepts_referenced: [RAO checking, long-wave limit, RAO smoothness, phase conventions, direction conventions, complex value RAO graphs]
related_pages: [Vesseltypes,CheckingRAOs.md, Vesseltypes,RAOdatachecklist.md, Vesseltypes,Conventions.md, Vesseltheory,RAOqualitychecks.md]
last_ingested: "2026-05-05"
---
# Vessel types: How to check RAOs

## Summary
This page provides practical guidance for checking RAO data using the complex value RAO graphs. It describes what to look for (smooth curves approaching the expected long-wave limit), gives examples of well-behaved and problematic data, and lists common problems with their symptoms, such as incorrect phase sign, direction convention, or phase lead/lag errors. Three example graphs illustrate typical issues.

## Key Content

For each draught and wave direction, you should check that the curves on the complex value RAO graphs are reasonably smooth and approach the circle, which is the expected long-wave limit for a free-floating vessel. Note that:

1. The curve might not approach the expected long-wave limit if the RAO data do not include values for any long waves. Wave periods over 20 seconds for ships, or 30 seconds for semisubmersibles, are considered to be sufficiently long for this purpose.
2. The curve might also not approach the circle if the vessel is not free-floating. For example the heave displacement RAO amplitude of a tension leg platform will not approach the usual long-wave limit of 1.
3. The circle on the yaw graph only applies to slender vessels (i.e. long in the $x$-direction and narrow in the $y$-direction).
4. Smooth graphs can only be expected if the data includes RAOs for reasonably closely spaced periods.

### Example graphs
Three example graphs are shown:

1. **Well-behaved data:** The curve is smooth and the long-wave limit agrees with the expected value marked by the circle.
2. **Phase or direction error:** For a freely floating vessel, the curve does not lead to the expected long-wave limit. The RAO data for long waves has the correct amplitude, but its phase differs by 180 degrees from the expected long-wave value. Likely causes: phase lead/lag convention set wrongly (phase angle sign error), or convention for direction of positive motion set wrongly (phase error of 180 degrees).
3. **Zero-period RAO error:** The curve approaches the expected long-wave limit, but then suddenly goes to zero. This suggests that the RAO data for infinite period has not been set correctly.

### Common problems
It is not unusual to be given RAO data without all the conventions that apply. Common problems and their symptoms:

1. The quoted wave direction might be measured clockwise (viewed from above) from the $x$-direction, rather than anticlockwise (the OrcaFlex convention). The effect would be a 180 degree shift in the sway, roll and yaw phases.
2. The quoted wave direction may be the direction the wave is *coming from*, rather than the direction it is *progressing towards* (the OrcaFlex convention). The effect would be to negate all the phase values.
3. The phases may be leads instead of lags. OrcaFlex will accept either as specified by the RAO phase conventions. The effect of an error here would be to negate all the phase values.

Beware that several common problems have very similar symptoms, so it is not always possible to identify the problem. It is therefore important to get as much information as possible from the original RAO data supplier.

## Cross-References
- [[Vesseltypes,CheckingRAOs.md]] -- complex value RAO graphs
- [[Vesseltypes,RAOdatachecklist.md]] -- information to obtain from data supplier
- [[Vesseltypes,Conventions.md]] -- RAO phase and direction conventions
- [[Vesseltheory,RAOqualitychecks.md]] -- expected long-wave limits and quality checks
