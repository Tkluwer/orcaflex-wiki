---
title: "VIVA data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/VIVAdata.htm"
toc_path: "VIV analysis|Frequency domain models|VIVA"
source_hash: "c09cef5321e0eb7c0b3006fbbc160d87eeeabc45.html"
topics: ["VIV", "VIVA", "data", "frequency-domain", "damping", "fatigue", "section-type", "strake", "fairing"]
entities_referenced: ["Line"]
concepts_referenced: ["VIV", "VIVA", "VIVA-data", "convergence-tolerance", "target-mode", "multi-mode-response", "VIV-diameter", "damping-type", "structural-damping", "fatigue", "S-N-curve", "section-type", "strake", "fairing"]
related_pages: ["VIVA.md", "VIVAresults.md", "VIVAmodesfiles.md", "Linedata.md", "Linedata,Structure.md", "Linetypes,Dragliftdata.md"]
last_ingested: "2026-05-05"
---
# VIVA data

## Summary
This page documents all VIVA-specific data that cannot be derived automatically by OrcaFlex from its own data. The data are organized into model-wide properties (executable location, text data file inclusion), whole-line properties (convergence tolerance, target mode, number of points, damping type, fatigue data), and section-specific properties (section type, VIV diameter, strake and fairing parameters). The page covers how the target mode selects between single-mode and multi-mode VIVA results, and lists all available VIVA section types including smooth, staggered buoyancy, strake (general and specific), fairing, and various Vetco configurations.

## Key Content

Some data needed by VIVA cannot be derived automatically by OrcaFlex from the ordinary OrcaFlex data. These are described below and appear usually on the VIVA data form, or (exceptionally) on the VIV page of the line data form.

### Model-Wide Properties

#### Include VIVA Data in Text Data File
By default the VIVA data are not included in text data files saved by OrcaFlex. This option allows you to override that default.

If you are using the coupled VIVA interface, then the VIVA data are always included in text data files irrespective of this setting.

#### VIVA Executable Location
In order for OrcaFlex to run VIVA, the location of the VIVA executable file `viva.exe` must be defined. This file location may be given either as a relative or full path.

### Whole Line Properties

#### Convergence Tolerance (line data form)
The tolerance to use in the coupled statics iteration.

#### Target Mode (line data form)
VIVA predicts which modes of oscillation might be excited and it gives separate VIV results for each possible excited mode. In addition it gives VIV results for *multi-mode* response, i.e. response that is a mixture of the possible modes.

You select which set of VIVA $C\urm{D}$ results to use, based on the type of response you expect, by setting the target mode. This can be a mode number, to use the single mode results for that mode number, or it can be set to ~ to use the multi-mode results.

If you set the target mode to a mode number that VIVA does not predict will be excited, then OrcaFlex will report a warning and use the OrcaFlex line type $C\urm{D}$ values.

#### Number of Points (NP)
VIVA requires an equally-spaced discretisation of the line. The data supplied to VIVA will contain NP equally-spaced points covering the line. OrcaFlex may need to use interpolation to produce the VIVA input data, for instance if the OrcaFlex line is not uniformly segmented, or if the number of nodes in the line differs from NP.

For some input files, VIVA detects that the discretisation may be too coarse. If so, OrcaFlex will report a warning which can usually be resolved by increasing the value of NP.

#### Damping Type
The VIVA damping type data, taking a value of either *modal* or *constant*. For details see the VIVA documentation, where it is referred to as G_M.

#### Transverse Damping Ratio
The structural damping ratio that VIVA should use. It is a single value that applies to the whole line. For details see the VIVA documentation, where it is referred to as ZETA.

#### Use Relative Fluid Velocity
VIVA needs to know the flow velocity at each point along the line. You can choose to use either the relative velocity (including the velocity of the line) or only the fluid velocity (ignoring any velocity of the line). Since VIVA is only called from the OrcaFlex static analysis, this data item only has any effect if the model starting velocity is non-zero. Orcina recommends that the relative velocity should be used, since it is the total relative velocity that generates vortices.

#### Fatigue
The S-N data and stress concentration factor used by VIVA's fatigue calculations. The S-N curve is specified in the usual OrcaFlex way:

$$N = a S^{-m}$$

The values on the data form are those of $\log_{10} a$ and $m$.

### Section-Specific Properties
For each section of the line, you must specify the VIVA section type and its properties. The OrcaFlex line type and length of the sections are displayed for information, but they are not editable here (they may be edited on the structure page on the OrcaFlex line data form).

#### VIV Diameter
The VIV diameter specifies the diameter used by the VIV model. Separate values can be specified for each section. The value specified is used for all nodes in that section. For a node at the intersection of two sections the VIV diameter of the following section is used. The VIV Diameter can be set to '~', which is taken to mean *same as the section normal drag diameter*.

#### Section Type
The VIVA **section type** may be one of the following:

| Section Type | Additional Data Required |
|-------------|------------------------|
| **Smooth** | No further VIVA section data are needed |
| **Staggered buoyancy/bare** | No further VIVA section data are needed |
| **Strake (general)** | You must also specify the **height to diameter ratio** for the strakes |
| **Strake (P/D=17, h/D=0.2)** | No further VIVA section data are needed |
| **Fairing** | You must also specify the **chord length** and **thickness** of the fairing |
| **Vetco 0 deg** | No further VIVA section data are needed |
| **Vetco 30 deg** | No further VIVA section data are needed |
| **Vetco 60 deg** | No further VIVA section data are needed |
| **Vetco 90 deg** | No further VIVA section data are needed |
| **Vetco 120 deg** | No further VIVA section data are needed |
| **Vetco 150 deg** | No further VIVA section data are needed |

For details of these VIVA data see the VIVA documentation.

## Cross-References
- [[VIVA.md|VIVA]] -- parent topic; VIVA interface and coupling methods
- [[VIVAresults.md|VIVA results]] -- VIVA results worksheets
- [[VIVAmodesfiles.md|VIVA modes files]] -- generating modes files for VIVA
- [[Linedata.md|Line data]] -- line data form
- [[Linedata,Structure.md|Line data: Structure]] -- line sections definition
- [[Linetypes,Dragliftdata.md|Line type drag data]] -- normal drag diameter
