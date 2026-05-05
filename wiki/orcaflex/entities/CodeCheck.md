---
title: "CodeCheck"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["code check", "design standards", "API", "DNV", "BSI", "compliance", "unity check", "utilisation", "LRFD", "WSD", "collapse pressure", "burst pressure"]
source_pages:
  - "Codechecks.md"
  - "Codechecks,APIRP1111.md"
  - "Codechecks,APIRP2RD.md"
  - "Codechecks,APISTD2RD.md"
  - "Codechecks,DNVOSF201.md"
  - "Codechecks,DNVSTF101.md"
  - "Codechecks,DNVfunctionalload.md"
  - "Codechecks,PD8010.md"
  - "Codechecks,Propertiesreport.md"
related_entities:
  - "[[Line.md]]"
  - "[[FatigueAnalysis.md]]"
related_concepts: []
---
# CodeCheck

## Overview
A CodeCheck is a compliance verification tool within OrcaFlex that evaluates line results against published design standards from API, DNV, and BSI. It is a data form -- accessible from the model browser -- that gathers input data for one or more design standards and produces named results during simulation replay. CodeCheck data does not influence the course of a simulation, so input values can be edited after a simulation has completed without re-running.

Each code check recasts the relevant standard's inequality criteria as unity checks: a result value of 1.0 or less indicates compliance. The tool covers six standards: API RP 1111 (offshore pipelines, limit state design), API RP 2RD (risers for floating production systems, first edition 1998), API STD 2RD (second edition 2013, with four alternative methods), DNV OS F201 (dynamic risers, LRFD and WSD formats), DNV ST F101 (submarine pipeline systems, most comprehensive), and PD 8010 (BSI subsea pipelines).

## Purpose & Typical Use
CodeCheck is used to verify that a designed line meets the strength and stability requirements of the applicable design code. Typical scenarios include:

- **Pipeline wall thickness design**: Using API RP 1111 or DNV ST F101 to check combined load, burst pressure, and collapse pressure criteria for subsea pipelines.
- **Riser strength verification**: Applying API RP 2RD or API STD 2RD to check von Mises stress and tension/bending/pressure interaction in production risers.
- **LRFD/WSD assessment**: Using DNV OS F201 to evaluate riser designs under both Load and Resistance Factor Design and Working Stress Design formats, with load separation between functional and environmental components.
- **Installation analysis**: Checking pipeline laying criteria using DNV ST F101 simplified strain (overbend) and simplified stress (sagbend) results.
- **Multi-standard comparison**: Running multiple code checks on the same model to compare results across different design philosophies.

Code check input data falls into two categories: **model-wide** (single value for the entire model) and **per line type** (different values for different line types). The data form structure broadly provides one page per code check, with the DNV functional load page shared between DNV ST F101 and DNV OS F201.

## Key Properties / Members

### Implemented Standards
| Standard | Results Available | Design Format |
|----------|------------------|---------------|
| API RP 1111 | LLD (longitudinal load), CLD (combined load), BEP (bending + external pressure), max combined | Limit state design |
| API RP 2RD | API RP 2RD stress, API RP 2RD utilisation | Von Mises stress with design case factor |
| API STD 2RD | Method 1, Method 2; Method 3 = DNV OS F201, Method 4 = API RP 1111 | Multiple methods |
| DNV OS F201 | LRFD result, WSD result, burst pressure pb, collapse pressure pc | LRFD and WSD |
| DNV ST F101 | Load controlled, displacement controlled, tension utilisation, simplified strain (overbend), simplified stress (sagbend) | Limit state with safety classes |
| PD 8010 | Allowable stress check, axial compression check, bending check, torsion check, load combinations check, bending strain check | Working stress |

### Shared Structure
All code checks recast the standard's inequality as a unity check: report value <= 1 means the check is satisfied. Effective tension Te and bend moment M are influenced by stress loading factors or homogeneous pipe additional bending stiffness before use in calculations.

### Common Input Data Items
| Data Item | Used By | Description |
|-----------|---------|-------------|
| SMYS / fy | All | Material minimum yield strength (or specified minimum yield stress) |
| SMTS / fu / U | API RP 1111, API STD 2RD, DNV ST F101 | Specified minimum ultimate tensile strength |
| Young's modulus E | API RP 1111, API STD 2RD, DNV OS F201, DNV ST F101, PD 8010 | Modulus of elasticity; must be supplied even if line type already specifies it |
| Corrosion thickness / allowance | API RP 2RD, API STD 2RD, PD 8010 | Reduces nominal wall thickness for minimum thickness calculation |
| Ovality / out of roundness | API RP 1111, API STD 2RD, DNV OS F201, DNV ST F101, PD 8010 | Affects collapse pressure calculation |
| Fabrication factor | API STD 2RD, DNV OS F201, DNV ST F101, PD 8010 | Accounts for cold deformation effects on strength |
| Poisson ratio | API RP 1111, API STD 2RD, DNV OS F201, DNV ST F101 | Used in elastic collapse pressure calculation |
| Design / safety factors | All | Various factors (Fd, Cf, gamma_SC, etc.) specific to each code |

### DNV Functional Load (Shared)
The DNV ST F101 and DNV OS F201 standards require separation of functional load from environmental load. The functional load case is specified on a shared page as either:
- **Current model**: Uses the static state of the active model as the functional load.
- **Simulation file**: References an external simulation file (typically static state only). The functional load case must exclude all environmental loading (drag, wave, current, vessel offset). The file model must be consistent with the active model -- lines must have the same names and segmentation.

### Properties Report
A popup menu on the data form reports internal derived quantities (collapse pressure pc, burst pressure pb, plastic moment Mp, yield moment My, tension capacity Ty, etc.) for each code check. Most are available in reset state. The exception is Mk and Tk for DNV OS F201, which depend on the analysis-output value of alpha_c; for the report, the user can supply alpha_c manually.

## Relationships
- **Operates on**: [[Line.md]] -- code checks evaluate line results (effective tension, bend moment, stress, strain) to produce compliance ratios.
- **Complements**: [[FatigueAnalysis.md]] -- code checks address instantaneous strength/utilization compliance, while fatigue analysis addresses cumulative long-term damage.
- **Shares data with**: Code checks referencing DNV standards share the DNV functional load specification page.

## Common Workflows
1. **Build model and run simulation**: Set up the line with appropriate line types, run the static or dynamic analysis.
2. **Open code checks data form**: Access from the model browser.
3. **Configure the relevant standard**: Navigate to the page for the desired code check (e.g. API RP 1111). Enter material properties (SMYS, SMTS, E, etc.), design factors, and geometry parameters (corrosion thickness, ovality).
4. **Set functional load (DNV only)**: On the DNV functional load page, select the functional load source (current model or simulation file).
5. **View results**: After simulation, code check results appear as line results that can be selected for range graphs or tables. A value <= 1 satisfies the check.
6. **Iterate if needed**: Since code check data do not affect the simulation, you can modify input values and immediately see updated results without re-running.
7. **Review properties report**: Use the popup menu to inspect derived quantities (pc, pb, Mp, etc.) to understand the intermediate calculations.

## Gotchas & Notes
- **Post-simulation editing**: Code check input data do not influence the simulation, so they can be changed after the simulation completes and results will update immediately. This is a key time-saver for sensitivity studies.
- **Young's modulus must be re-entered**: Several code checks require a non-zero Young's modulus value even if the line type already specifies it. This is because the code may use E in specific formulas (e.g. elastic collapse pressure) independently of the simulation's structural model.
- **Stress loading factors influence results**: The effective tension Te and bend moment M are modified by stress loading factors or homogeneous pipe additional bending stiffness before being used in code check equations. Ensure these are correctly set.
- **DNV functional load separation**: The functional load case must exclude ALL environmental loads. Including any environmental effects in the functional load case corrupts the load separation and gives incorrect combined load results.
- **Functional load model consistency**: If specified by a simulation file, the functional load model must have the same line names and segmentation as the active model. Any line requiring a code check result must exist with the same name in both.
- **API STD 2RD methods 3 and 4**: These are not provided as dedicated results because they are identical to the DNV OS F201 and API RP 1111 code checks respectively. Use those pages directly.
- **DNV ST F101 displacement controlled results**: Not available at arc lengths where the line type uses hysteretic, externally calculated, or static-dynamic axial stiffness. These stiffness models do not permit derivation of direct tensile strain.
- **CRA liner/clad**: DNV ST F101 supports corrosion resistant alloy liner/clad materials through additional CRA properties (tCRA, fy,CRA, fu,CRA) that affect burst and collapse pressure calculations.
- **Collapse pressure polynomial**: The DNV ST F101, API STD 2RD (DNV OS F101 option), DNV OS F201, and PD 8010 collapse pressures all involve solving a third-degree polynomial. The analytical solution from DNV ST F101 section 13 is used throughout.
- **Load factor permutations (DNV)**: DNV OS F201 and DNV ST F101 evaluate each load effect four times using different combinations of full/reduced load factors, selecting the combination yielding the largest magnitude. A different combination may be used for tension versus moment.
- **PD 8010 fabrication factor**: PD 8010 does not explicitly include the fabrication factor in its equations. OrcaFlex assumes it is applied consistently with DNV OS F101 practice in the collapse pressure calculation.
- **LRFD accidental loads**: DNV OS F201 LRFD excludes accidental load terms. Under SLS/ALS assessments, the environmental load factor gamma_E and accidental load factor gamma_A both take 1.0, so accidental loading can be included in the model alongside environmental loading.

## See Also
- [[Line.md]] -- the line object whose results are evaluated by code checks
- [[FatigueAnalysis.md]] -- fatigue damage and life assessment (complementary to code check strength verification)
- [[VIVAnalysis.md]] -- VIV analysis; drag amplification from VIV affects the drag coefficients and thus the line tensions/moments used in code checks
