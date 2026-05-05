---
title: "Variable added mass"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Variableaddedmass.htm"
toc_path: "Modelling, data and results|Variable data"
source_hash: "7ddad25a262fb026909fc800e8ee27071d01b76b.html"
topics: ["variable data", "added mass", "sea surface", "seabed", "submergence", "6D buoy", "line types"]
entities_referenced: ["6D Buoy", "Line Type"]
concepts_referenced: ["variable-added-mass", "added-mass-coefficient", "submergence", "normalised-submergence", "height-above-seabed"]
related_pages: ["orcflex/source-summaries/Slammingtheory.md", "orcflex/source-summaries/6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md", "orcflex/source-summaries/Linetheory,Hydrodynamicandaerodynamicloads.md"]
last_ingested: "2026-05-05"
---
# Variable added mass

## Summary
Brief navigation page introducing the two forms of variable added mass coefficient supported by OrcaFlex: variation with submergence close to the sea surface (using the same cylinder model and normalised submergence definition as slamming theory), and variation with normalised height above the seabed. Identifies which model objects support each form: 6D buoys and line types for surface variation; line types only for seabed variation.

## Key Content

For some OrcaFlex objects, you may define added mass coefficients which vary with position in some way. This variation may take the following forms, for the listed model objects in each case.

### Variation close to the sea surface

Added mass coefficients can be defined which vary with submergence below the sea surface, using the same cylinder model as the [[Slammingtheory.md|slamming theory]], and the same definition of submergence (normalised submergence $h/s$). This form of variation may be used by [[6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md|6D buoys]] and by [[Linetheory,Hydrodynamicandaerodynamicloads.md|line types]].

### Variation close to the seabed

Added mass varying with normalised height above the seabed may be defined for and used by line types. These data are described in full under the line theory topic: [[Linetheory,Hydrodynamicandaerodynamicloads.md|added mass variation close to seabed]].

## Cross-References

- [[Slammingtheory.md|Slamming theory]] -- same cylinder model and submergence definition
- [[6Dbuoytheory,Sparbuoyandtowedfishaddedmassanddamping.md|6D buoy theory: Spar buoy and towed fish added mass and damping]] -- buoy variable added mass coefficient
- [[Linetheory,Hydrodynamicandaerodynamicloads.md|Line theory: Hydrodynamic and aerodynamic loads]] -- line type variable added mass (surface and seabed)
