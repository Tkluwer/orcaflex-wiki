---
title: "FatigueAnalysis"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["fatigue analysis", "damage calculation", "S-N curve", "T-N curve", "rainflow", "spectral fatigue", "regular wave", "SHEAR7", "histogram", "Palmgren-Miner"]
source_pages:
  - "Fatigueanalysis,Introduction.md"
  - "Fatigueanalysis,Data.md"
  - "Fatigueanalysis,Howdamageiscalculated.md"
  - "Fatigueanalysis,S-NandT-Ncurves.md"
  - "Fatigueanalysis,Analysisdata.md"
  - "Fatigueanalysis,Componentsdata.md"
  - "Fatigueanalysis,Fatiguepoints.md"
  - "Fatigueanalysis,Integrationparameters.md"
  - "Fatigueanalysis,Loadcasesdataforregularanalysis.md"
  - "Fatigueanalysis,Loadcasesdataforrainflowanalysis.md"
  - "Fatigueanalysis,Loadcasesdataforspectralanalysis.md"
  - "Fatigueanalysis,LoadcasesdataforSHEAR7.md"
  - "Fatigueanalysis,Resultsfordamagebasedmethods.md"
  - "Fatigueanalysis,Resultsforhistogramcollation.md"
  - "Fatigueanalysis,Automation.md"
  - "Fatigueanalysis,Commands.md"
related_entities:
  - "[[Line.md]]"
  - "[[CodeCheck.md]]"
  - "[[VIVAnalysis.md]]"
  - "[[ModalAnalysis.md]]"
related_concepts: []
---
# FatigueAnalysis

## Overview
A FatigueAnalysis is a self-contained post-processor within OrcaFlex that calculates cumulative fatigue damage on lines. It is not a physical object in the model but rather an analysis data form with its own menus, configuration, and results -- essentially a sub-program within OrcaFlex, accessed from the Results menu. A FatigueAnalysis collates and sums fatigue damage from a set of user-specified load cases, each representing a distinct environmental condition that the line will experience over its lifetime.

The analysis supports six damage calculation methods: homogeneous pipe stress (for metal risers, using ZZ stress), stress factors (for umbilicals and flexible risers), mooring fatigue (using T-N curves on effective tension), SHEAR7 (externally calculated VIV damage collated by OrcaFlex), externally-calculated stress, and histogram collation (which produces cycle count distributions without calculating damage, typically for engineering criticality assessments).

Damage is summed using one of four analysis types: regular (deterministic regular wave), rainflow (irregular wave with cycle counting), spectral (frequency-domain statistical methods), or SHEAR7 collation. The histogram method is a separate category that does not involve damage at all.

## Purpose & Typical Use
FatigueAnalysis is used when you need to assess the cumulative fatigue life of lines subject to long-term environmental loading. Typical scenarios include:

- **Riser fatigue**: Calculating damage at multiple points along a riser using S-N curves and homogeneous pipe stress, accounting for mean stress effects.
- **Mooring line fatigue**: Using T-N curves to calculate damage from effective tension ranges on mooring components.
- **Umbilical fatigue**: Applying stress factors (tension and curvature) to model the complex cross-sectional stress response of umbilicals without detailed structural modelling.
- **VIV fatigue collation**: Collating damage results from multiple SHEAR7 runs for different current profiles.
- **ECA histogram generation**: Producing cycle count histograms for subsequent engineering criticality assessment, without calculating damage values.

The analysis complements a suite of OrcaFlex dynamic or frequency domain simulations. You first run simulations modelling each load case, then the FatigueAnalysis post-processes them. The tool uses all available processor cores to process load cases concurrently. Calculation speed is often limited by disk access, so simulation files should be stored on a fast local disk.

## Key Properties / Members

### General Data
| Name | Description |
|------|-------------|
| Title | Label used for all output of the fatigue analysis |
| Damage calculation | One of: homogeneous pipe stress, stress factors, mooring, histograms, SHEAR7, externally-calculated stress |
| Analysis type | Regular, rainflow, or spectral (not applicable for histogram or SHEAR7 methods) |
| Units | Independent of the load case simulation file units; automatic conversion is applied |
| Cycle range distribution | Spectral only: Dirlik's formula (recommended) or Rayleigh distribution |

### Analysis Data (Arc Length Intervals)
| Name | Description |
|------|-------------|
| Arc length intervals | From and to arc length ranges defining which parts of the line to analyse |
| Radial position | Inner, outer, mid-wall, or user-specified point on the pipe cross-section |
| Number of thetas | Number of equally-spaced circumferential fatigue points; not used for mooring or SHEAR7 |
| SCF | Stress concentration factor applied to stress ranges before damage calculation |
| Thickness correction factor | Additional scaling factor for stress ranges |
| S-N curve / T-N curve | Which curve to use for each arc length interval |
| Critical damage | Warning threshold; damage values exceeding this are highlighted in results |
| Line length | SHEAR7 only: dimensionalises the arc length output from non-dimensional x/L |

### Components Data (Stress Factors Only)
| Name | Description |
|------|-------------|
| Component name | Identifies a layer or element in the cross-section; supports `%theta%` substitution |
| Tension variable | Wall tension or effective tension |
| Tension stress factor (Kt) | Multiplier on the tension contribution to stress |
| Curvature stress factor (Kc) | Multiplier on the curvature contribution to stress |
| S-N curve | Which S-N curve to use for the component |

### S-N Curves
Specified by parameters (log10(a), m, region boundary for bilinear) or a table of (S, N) pairs with log-linear interpolation. An endurance limit FL defines the stress range below which no damage occurs. Four mean stress correction models are available: Goodman, Soderberg, Gerber, and Smith-Watson-Topper.

### T-N Curves
For mooring fatigue, specified by parameters (m, k, reference breaking strength RBS) or a table of (T, N) pairs. Defined as N = k(T/RBS)^(-m).

### Load Case Data
| Analysis Type | Key Fields |
|---------------|------------|
| Regular | Simulation file name, line name, number of cycles |
| Rainflow | Simulation file name, line name, simulation period, exposure time |
| Spectral (frequency domain) | Simulation file name, line name, exposure time |
| Spectral (response RAO) | Simulation file name, line name, exposure time, spectral form (JONSWAP, ISSC, Ochi-Hubble, Torsethaugen), spectral parameters |
| SHEAR7 | .plt file name, exposure time |

### Results Output
| Output | Description |
|--------|-------------|
| Total damage/life graphs | Maximum damage (over theta) or life versus arc length |
| Individual load case graphs | Damage or life from a single load case |
| Worst cases graphs | Contribution from the five most damaging load cases |
| Damage summary sheet | Worst damage location, excessive damage points (exceeding critical damage) |
| Damage tables sheet | Overall damage per arc length with detailed per-load-case breakdowns |
| Load case sheets | Stress/tension results per fatigue point with environmental data |
| Histogram graphs | Cycle count distributions at selected arc lengths and cross-section positions |
| Combined/load case histogram tables | Cycle rates combined over all load cases or per load case |

## Relationships
- **Operates on**: [[Line.md]] -- a FatigueAnalysis is always associated with a line; each load case references a specific line name within a simulation file.
- **Complements**: [[CodeCheck.md]] -- fatigue analysis addresses cumulative long-term damage while code checks address instantaneous strength/utilization compliance.
- **Depends on**: [[VIVAnalysis.md]] -- when using the SHEAR7 damage calculation method, the VIV analysis (SHEAR7 interface) generates the .plt files used as load cases.
- **Depends on**: [[ModalAnalysis.md]] -- SHEAR7 and VIVA VIV analyses require modal analysis to generate modes files, which in turn feed into SHEAR7 fatigue collation.

## Common Workflows
1. **Set up load case simulations**: Build an OrcaFlex model and run dynamic or frequency domain simulations for each environmental condition in the wave scatter table.
2. **Open fatigue analysis tool**: Via Results > Fatigue analysis menu.
3. **Configure general data**: Select damage calculation method (e.g. homogeneous pipe stress) and analysis type (e.g. rainflow).
4. **Configure analysis data**: Define arc length intervals, number of thetas, select S-N curves, set SCF and thickness correction.
5. **Define S-N curves**: Enter parameters or table data, set endurance limit, choose mean stress correction model if needed.
6. **Enter load cases**: Add rows for each simulation file, specifying line name and exposure (cycles or time).
7. **Check data**: Run the Check command to verify all simulation files exist and contain the specified lines and arc length ranges.
8. **Calculate**: Execute the fatigue analysis. Results display graphs and spreadsheet tables.
9. **Export**: Save results to Excel for reporting. Binary .ftg files preserve results for later viewing without recalculation.

## Gotchas & Notes
- **Same discretisation required**: The line in all load case simulation files must have the same number and distribution of segments in the areas being analysed. Changing segmentation between load cases produces errors.
- **Arc length intervals may overlap**: This is desirable when calculating damage for both inner and outer fibres of a homogeneous pipe, since these require different radial positions.
- **Units independence**: The fatigue analysis units do not need to match the simulation file units. OrcaFlex automatically converts. This allows entering S-N data in MPa (m, MN units) even if simulations use kPa (m, kN).
- **S-N curve unit trick**: Change fatigue analysis units to user system with m and MN (giving MPa stresses), enter S-N data, then switch back to desired units -- the S-N data will auto-convert.
- **Dirlik recommended over Rayleigh**: Dirlik's formula is applicable even when the response is not narrow-banded. Use Dirlik for spectral analyses unless you have specific reason to use Rayleigh.
- **Wave scatter discretisation**: For regular analysis the wave scatter conversion facility provides an efficient way to generate regular wave bins from a random sea scatter table. Good regular wave bin discretisation yields results in good agreement with rainflow.
- **Response RAO sensitivity**: For spectral response RAO analysis, the quality of results depends critically on the accuracy of response RAOs. Sensitivity studies are recommended to determine how many distinct simulation files are needed to capture nonlinearity effects.
- **Rainflow accuracy vs. cost**: Rainflow is most accurate but most demanding of computer time and disk storage. Reducing simulation duration trades accuracy for speed. Regular analysis is much faster and, with good discretisation, gives comparable results.
- **Batch mode and disk speed**: All processor cores are used concurrently. Disk access speed is often the bottleneck -- store simulation files on a fast local disk.
- **Check before calculate**: Always run Check before a long fatigue analysis. It catches data errors that would otherwise only surface part-way through.
- **SHEAR7 results independence**: For SHEAR7 fatigue, damage is calculated externally by SHEAR7; OrcaFlex merely collates, sums, and plots the damage from .plt files.
- **Integration parameters**: The spectral fatigue integration parameters should normally not be modified from defaults. Contact Orcina if convergence problems arise.
- **YAML comment for batch**: When using YAML text files for fatigue automation in batch processing, the first line must be `# Type: Fatigue` to distinguish fatigue files from model files.

## See Also
- [[Line.md]] -- the line object on which fatigue damage is calculated
- [[CodeCheck.md]] -- instantaneous strength and utilization compliance checking (complementary to long-term fatigue)
- [[VIVAnalysis.md]] -- vortex induced vibration analysis; SHEAR7 VIV model generates .plt files used as fatigue load cases
- [[ModalAnalysis.md]] -- modal analysis generates modes files required by SHEAR7 and VIVA VIV programs
