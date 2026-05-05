---
title: "Importing hydrodynamic data: Generic text files"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importinghydrodynamicdata,Generictextfiles.htm"
toc_path: "Modelling, data and results|Vessels|Importing hydrodynamic data"
source_hash: "e82b58043fa2ebb8d146d2026175a2700147cf66.html"
topics: [import, hydrodynamic data, generic text files, markup, RAO, QTF, added mass, damping, conventions, units]
entities_referenced: [Vessel Type]
concepts_referenced: [generic text file import, RAO markup, QTF markup, added mass and damping markup, conventions specification, units specification, scaling factors, generic text format]
related_pages: ["Importinghydrodynamicdata.md", "Importinghydrodynamicdata,RAOtableheaders.md", "Importinghydrodynamicdata,MOSES.md", "Importinghydrodynamicdata,Hydrostar.md", "Importinghydrodynamicdata,WADAM.md"]
last_ingested: "2026-05-05"
---
# Importing hydrodynamic data: Generic text files

## Summary
This page describes how to import hydrodynamic data from generic text files -- output from diffraction programs other than AQWA, OrcaWave or WAMIT, or from model test results -- by adding appropriate markup markers to the data. It covers the specification of conventions and units, and the required formats for importing RAOs, QTFs, and added mass and damping matrices. Examples are cross-referenced to specific program output pages (MOSES, Hydrostar, WADAM).

## Key Content

### Overview
You can use generic text files to import data from other ship response calculation programs or model test results, so long as the data are in suitable tabular form and you add the appropriate markers to indicate the data to OrcaFlex.

The file must contain data for one or more named draughts. If any draught does not already exist for the selected vessel type, it will be created at import with default OrcaFlex vessel type data. If a named draught already exists, data it contains *of the same type* as that given in the text file will be deleted. Data of other types for that draught will not be affected.

This means that for each draught you import, all displacement RAOs (for example) *for that draught* must be in a single file, but you can choose to put the displacement RAOs *for all draughts* in a single file or have separate files for separate draughts.

Data types that can be imported:
1. Displacement and load RAOs
2. Newman QTFs
3. Frequency dependent added mass and damping matrices

### Specifying Conventions and Units
You can add markup to define the conventions and units of the data. If conventions do not match the selected vessel type or units do not match the OrcaFlex model, OrcaFlex will convert the imported data as part of the import process.

A conventions block is marked by lines containing `OrcaFlex Conventions Start` and `OrcaFlex Conventions End`. The lines in between specify conventions using standard OrcaFlex data names and values:

```
***OrcaFlex Conventions Start***
RAOResponseUnits=degrees
RAOWaveUnit=amplitude
RAOPhaseConvention=lags
RAOPhaseUnitsConvention=degrees
RAOPhaseRelativeToConvention=crest
SurgePositive=forward
SwayPositive=port
HeavePositive=up
RollPositiveStarboard=down
PitchPositiveBow=down
YawPositiveBow=port
***OrcaFlex Conventions End***
```

Note that the *waves are referred to by* convention is not allowed because the `WP`, `WFH` or `WFR` header string identifies the period/frequency convention. The *symmetry* convention should not be specified in this block: instead set it in the OrcaFlex model.

If some conventions are omitted, OrcaFlex uses the prevailing value from the selected vessel type conventions. If the block is omitted altogether, a warning is issued and no conventions conversion is performed. Not all conventions are relevant to all data types: Newman QTFs and added mass and damping require only the direction conventions.

The units of data are specified similarly:

```
***OrcaFlex Units Start***
LengthUnits=m
ForceUnits=kN
***OrcaFlex Units End***
```

For displacement RAOs the length unit is the only one used. For load RAOs and QTFs both length and force units are required.

**Warning:** The units setting does *not* apply to added mass and damping matrices. These are not converted automatically to OrcaFlex model units, since their scaling is rather more complicated. You must ensure that either their units are consistent with the OrcaFlex model, or scale the data yourself.

**Note:** The reference origins are not read in from the file. They should be set on the import vessel data form.

### Importing RAOs
The RAO data must appear in one or more tables, each for one draught and one direction:

1. For **displacement** RAOs, each table must be preceded by `OrcaFlex Displacement RAO Start` and followed by `OrcaFlex Displacement RAO End`. For **load** RAOs, use `OrcaFlex Load RAO Start` and `OrcaFlex Load RAO End`. No blank lines between the markers.

2. Immediately after the `RAO Start` line, two lines specify draught and direction (in either order). Draught: `Draught DraughtName` (use quotes if name contains spaces). Direction: `Direction x` where x is the wave progression direction in degrees, measured positive from forward towards port side. `Direction 0` = waves from astern, `Direction 90` = waves from starboard.

3. The first line of the table must be a list of headers defining the columns. Columns with unrecognised headers are ignored.

4. To ignore a column, insert an unrecognised header string (e.g. `N/A` or `~`). If the table contains both wave period and frequency you must indicate that one is to be ignored.

5. Remaining lines contain numbers, one per header, separated by tabs and/or spaces. The order of columns matters, not their actual horizontal position.

### Importing QTFs
Full QTFs are at present only imported from AQWA, OrcaWave and WAMIT results files. Newman QTFs may also be imported from generic text files in much the same way as RAOs.

Since QTFs contain no phase information, the phase-related conventions have no relevance. All QTFs are assumed relative to waves of unit amplitude (implicitly). Of the convention settings, only direction conventions apply. Both length and force unit settings apply, if given.

The format follows that of RAOs with these exceptions:
1. Identifier lines are `OrcaFlex QTF Start/End`
2. Column headers are `surge`, `sway`, `heave`, `roll`, `pitch`, `yaw` (instead of `X`, `Y`, `Z`, `RX`, `RY`, `RZ`)
3. Phase data are not given

### Importing Added Mass and Damping
Frequency-dependent added mass and damping may be imported from generic text files with suitable markup, in the usual $6{\times}6$ matrix form. This only applies to independent vessel data: multibody data cannot be imported this way.

Only direction conventions apply. Unit settings do **not** apply to added mass and damping data import. Instead, you define scaling factors to reinstate the data to their full dimensional form. The scaling factor(s) may take one of several forms:

1. **Absent**: data must be unscaled and in the same units as the OrcaFlex model. Data will be converted for direction conventions but not otherwise scaled.
2. **Single value**: multiplies each imported value (example: MOSES data scaled by vessel structural mass).
3. **Different factors per sub-matrix**: different scaling factors for each $3{\times}3$ added mass sub-matrix and each $3{\times}3$ damping sub-matrix. Required for fully non-dimensional data since submatrices have different dimensions (example: WADAM). Also necessary if data are in different units.

Scaling factors may be entered multiple times and will be updated each time they are encountered (useful if they depend on frequency).

Each $6{\times}6$ matrix is delineated by `OrcaFlex Added Mass Matrix Start`/`End` or `OrcaFlex Damping Matrix Start`/`End`. Immediately following the `Start` line: a draught line (`Draught DraughtName`), then a period/frequency line (`WP x` for seconds, `WFR x` for rad/sec, `WFH x` for Hz). There is no `Direction` line, since added mass and damping are not directional. Row/column headers (1,2,..,6) are ignored by OrcaFlex.

### Examples
Examples are given for markup required for three commonly-encountered packages:
1. MOSES
2. Hydrostar
3. WADAM

OrcaFlex can import data produced by other programs so long as they follow the format described.

## Cross-References
- [[Importinghydrodynamicdata.md|Importing hydrodynamic data]] -- general import process and the import vessel data form
- [[Importinghydrodynamicdata,RAOtableheaders.md|RAO table headers]] -- valid header strings for RAO tables
- [[Importinghydrodynamicdata,MOSES.md|MOSES]] -- MOSES-specific import examples
- [[Importinghydrodynamicdata,Hydrostar.md|Hydrostar]] -- Hydrostar-specific import examples
- [[Importinghydrodynamicdata,WADAM.md|WADAM]] -- WADAM-specific import examples
- Vesseltypes,Conventions.htm -- vessel type conventions
- Generaldata.htm -- OrcaFlex model units
