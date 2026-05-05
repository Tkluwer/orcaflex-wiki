---
title: "Importing hydrodynamic data: Hydrostar"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,Hydrostar.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "58624aa15635363db95799fdeb6e3db870279a3a.html"
topics: [import, hydrodynamic data, Hydrostar, ARIANE, RAO, QTF, added mass, damping, markup]
entities_referenced: [Vessel Type]
concepts_referenced: [Hydrostar import, Hydrostar-for-ARIANE format, RAO markup, QTF markup, added mass and damping import, direction conventions]
related_pages: ["Importinghydrodynamicdata.md", "Importinghydrodynamicdata,Generictextfiles.md", "Importinghydrodynamicdata,WAMIT.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: Hydrostar

## Summary
This page covers importing hydrodynamic data from Hydrostar into OrcaFlex. The easiest method is to write Hydrostar results in WAMIT format (available in newer versions). If that is not available, Hydrostar has a 'pour ARIANE' output format which can be imported with appropriate markup. The page provides full examples of the markup required for displacement RAOs, Newman QTFs, and added mass/damping matrices in Hydrostar-for-ARIANE format, including the necessary conventions specification.

## Key Content

### Import Methods
The easiest way to import from Hydrostar is to write the results in WAMIT format, an option available in more recent versions of Hydrostar. The vessel in your Hydrostar model should not have any forward speed, because Hydrostar reports results at encounter period/frequency but OrcaFlex requires data at actual wave period/frequency. WAMIT-format output files are recognised and imported as native WAMIT `.out` files, with no markup needed.

If the WAMIT format option is not available, Hydrostar has an option to output results in a format suitable for import directly into ARIANE (*'pour ARIANE'*). This form is suitable for import into OrcaFlex with appropriate markup.

You should take care in setting direction conventions: the Hydrostar direction conventions differ from the default OrcaFlex ones. The native Hydrostar axis conventions also differ from the Hydrostar-for-ARIANE ones: the conventions shown in the examples are specifically those appropriate to the *'for ARIANE'* form of Hydrostar output.

### RAOs
The required markup and settings for displacement RAOs are shown in the examples. Hydrostar outputs the 'horizontal' components of the RAOs first, then the 'vertical' components: particular care must be taken to order the column headers correctly.

The example shows the conventions for Hydrostar-for-ARIANE:
```
RAOResponseUnits = degrees
RAOWaveUnit = amplitude
RAOPhaseConvention = leads
RAOPhaseUnitsConvention = degrees
RAOPhaseRelativeToConvention = trough
SurgePositive = forward
SwayPositive = starboard
HeavePositive = down
RollPositiveStarboard = down
PitchPositiveBow = up
YawPositiveBow = starboard
```

### Newman QTFs
Data for horizontal-plane QTFs (surge, sway and yaw) are shown with the necessary markup and conventions/units. OrcaFlex will set the data for degrees of freedom not imported (heave, roll and pitch) to zero. Horizontal-plane data in this form are common for vessels with large water plane areas, such as barges and tankers.

### Added Mass and Damping
Full $6{\times}6$ added mass and damping matrices are output without any normalising or scaling factors, and can be imported with the required markup text. The example shows dimensional added mass and damping matrices at two frequencies (0.100 and 0.125 r/s) with the direction conventions block. The viscous damping matrix output is also shown (but not marked for import).

## Cross-References
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]] -- general import process
- [[Importinghydrodynamicdata,Generictextfiles.md|Generic text files]] -- markup format for generic imports
- [[Importinghydrodynamicdata,WAMIT.md|Importing WAMIT data]] -- WAMIT format import
