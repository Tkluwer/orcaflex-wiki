---
title: "Code checks: Properties report"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Codechecks,Propertiesreport.htm"
toc_path: "Modelling, data and results|Lines|Code checks"
source_hash: "73359431aec0674f827745d180a493516ab40592.html"
topics: [code checks, properties report, internal quantities, derived values, alpha_c]
entities_referenced: [Line, Line Type, Code Check]
concepts_referenced: [code check properties report, elastic collapse pressure, burst pressure, yield tension, plastic moment, yield moment, characteristic bending moment, characteristic tension]
related_pages: [Codechecks.md, Codechecks,APIRP2RD.md, Codechecks,APISTD2RD.md, Codechecks,APIRP1111.md, Codechecks,DNVSTF101.md, Codechecks,DNVOSF201.md, Codechecks,PD8010.md, Dataforms.md]
last_ingested: "2026-05-05"
---
# Code checks: Properties report

## Summary
The code checks properties report displays internal quantities used in code check calculations that are neither data items nor available as results. The report is accessed from the popup menu on the data form. Most quantities can be derived directly from input data in reset state, with the exception of $M_\mathrm{k}$ and $T_\mathrm{k}$ for DNV OS F201 which depend on the analysis-output value $\alpha_\mathrm{c}$.

## Key Content

### Access
The code checks properties report is available from the popup menu on the data form.

### Reported Values by Code Check
The values reported vary for each code check, as follows:

| Code Check | Reported Quantities |
|------------|-------------------|
| API RP 2RD | Nothing reported |
| API STD 2RD | $p_\mathrm{c}, p_\mathrm{b}, T_\mathrm{y}, M_\mathrm{p}, M_\mathrm{y}$ |
| API RP 1111 | $p_\mathrm{c}, p_\mathrm{b}, T_\mathrm{y}, \epsilon_\mathrm{b}, g$ |
| DNV ST F101 | $p_\mathrm{c}, p_\mathrm{b}, M_\mathrm{p}, S_\mathrm{p}$ |
| DNV OS F201 | $p_\mathrm{c}, p_\mathrm{b}, M_\mathrm{k}, T_\mathrm{k}$ |
| PD 8010 | $p_\mathrm{c}, F_\mathrm{xc}, M_\mathrm{p}, M_\mathrm{c}, \tau_\mathrm{c}, \epsilon_\mathrm{bc}$ |

### Dependence on Analysis
In the main, these quantities can all be derived directly from input data. Therefore the values are available in reset state, and are not dependent on values calculated by an OrcaFlex analysis. The exception are $M_\mathrm{k}, T_\mathrm{k}$ for DNV OS F201. These values also depend on a value that the code terms $\alpha_\mathrm{c}$ that is normally calculated from the output of an OrcaFlex analysis. For the purpose of the properties report, you can enter a value for $\alpha_\mathrm{c}$ and the values are reported based on that user supplied value.

## Cross-References
- [[Codechecks.md|Code checks]] -- overview of all code checks
- [[Codechecks,APIRP2RD.md|Code checks: API RP 2RD]]
- [[Codechecks,APISTD2RD.md|Code checks: API STD 2RD]]
- [[Codechecks,APIRP1111.md|Code checks: API RP 1111]]
- [[Codechecks,DNVSTF101.md|Code checks: DNV ST F101]]
- [[Codechecks,DNVOSF201.md|Code checks: DNV OS F201]]
- [[Codechecks,PD8010.md|Code checks: PD 8010]]
- [[Dataforms.md|Data forms]]
