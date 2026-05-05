---
title: "Text data files"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Textdatafiles.htm"
toc_path: "User interface|OrcaFlex files"
source_hash: "e009ae2d4d1f6d7702320e68dfce943e24143c37.html"
topics: [files, text data files, YAML, .yml, model representation, automation, expression evaluator, ordering, IncludeFile]
entities_referenced: [General, Environment, Lines, Vessel Types, 3D Buoys]
concepts_referenced: [YAML format, text data files, significant indentation, name/value pairs, lists, tables, grouping, comments, IncludeFile, ordering rules, inactive data, automation, variation models, expression evaluator, variable definitions, UpdateModelWhilstReadingFile]
related_pages: ["Textdatafiles,Automatinggeneration.md", "Textdatafiles,Examplesofsettingdata.md", "Datafiles.md", "Relativepaths.md"]
last_ingested: "2026-05-05"
---
# Text data files

## Summary
This page is a comprehensive reference for OrcaFlex's text data file format (YAML `.yml`). It covers the YAML syntax elements (name/value pairs, lists, tables, grouping, comments, IncludeFile), critical ordering rules (references must precede use; inactive data cannot be set before their enabling data), the expression evaluator with its supported operators and functions, and the `UpdateModelWhilstReadingFile` setting for automation correctness. Text data files are the human-readable alternative to binary `.dat` files, enabling easy model editing, scripting, and automation.

## Key Content

### Overview
Text data files are used to define and represent OrcaFlex models in a human readable and easily editable format. Text data files can be opened and saved by OrcaFlex. A simple example:

```yaml
General:
  StageDuration:
    - 10.0
    - 50.0
Lines:
  - Name: Line1
    Length, TargetSegmentLength:
      - [60.0, 5.0]
      - [40.0, 2.0]
      - [120.0, 10.0]
```

This defines a 10s build-up stage, a stage 1 with 50s duration, creates "Line1", and specifies three sections. Default values are used for all unspecified data.

**Note:** The formatting (colour, bold, italic etc.) in examples has been added to aid readability, and is not a feature or requirement of text data files.

### Editing Models as Text
The text data representation of an OrcaFlex model can be viewed and edited using the **edit data as text** item on the model menu.

### YAML File Format
Text data files use the YAML format and should be saved with `.yml` extension. YAML files are plain text and can be edited in any text editor. Notepad++ is recommended for its code folding, syntax highlighting, and tabbed interface.

**Note:** YAML files must be saved with the UTF-8 character encoding.

### Elements of a Text Data File

**Name/value pairs:** The most basic element. The name (data name) is written first, followed by colon, space, then the value:

```yaml
UnitsSystem: SI
```

Names and values can contain spaces and other punctuation. Names used are the same as batch script data names.

**Lists:** New items introduced by a dash followed by a space. Items can span multiple lines:

```yaml
Lines:
  - Name: Riser
    TopEnd: End B
    ContentsDensity: 0.8
  - Name: Umbilical
    TopEnd: End A
    ContentsDensity: 0.0
```

**Significant indentation:** Outline indentation delimits blocks. Must use SPACE characters (not TAB). Indentation must be consistent within each block; OrcaFlex uses 2-space indentation when writing YAML files.

**Tables:** Lists are used to represent tables of data. Column names are comma-separated:

```yaml
Lines:
  - Name: Line1
    LineType, Length, TargetSegmentLength:
      - [Line Type1, 60, 5]
      - [Line Type1, 40, 2]
      - [Line Type2, 120, 10]
```

Column order is flexible. You can omit columns (defaults used):

```yaml
    LineType, Length:
      - [Line Type1, 60]
      - [Line Type1, 40]
      - [Line Type2, 120]
```

**Grouping:** Closely related data can be grouped (e.g. `InitialPosition: [0, 0, 10]` instead of separate `InitialX`, `InitialY`, `InitialZ`). X,Y,Z components appear in that order by convention.

**Comments:** Introduced by `# ` (hash followed by space). Comments are not preserved by OrcaFlex when saving.

**IncludeFile:** The `IncludeFile` identifier allows moving data into a separate file:

```yaml
# File: C:\Desktop\main.yml
VesselTypes:
  - Name: FPSO
    IncludeFile: FPSO.yml
```

The included file contains just the data for that object. It can be a text file or a ZIP file containing a single YAML file. Using relative paths, OrcaFlex looks in the same directory as the main file. This approach offers significant QA benefits.

**File header:** A text data file saved by OrcaFlex contains extra information:

```yaml
%YAML 1.1
# Program: OrcaFlex 9.3a
# File: C:\Desktop\untitled.yml
# Created: 12:35 on 21/07/2009
# User: kevin
# Machine: crusher42
---
# ... data ...
...
```

The section between `---` and `...` is the YAML document body. Everything else is optional. Multiple documents can exist (separated by `---` lines) but all data are read into a single model. The `%YAML 1.1` directive can be omitted; the header comments can be omitted.

### Ordering Issues
The order in which data appear is very important. OrcaFlex processes the file line by line.

**References** must be ordered so that the referenced object appears before any references to it. So line types appear before lines, vessels and buoys appear before lines, links, winches and shapes.

**Inactive data** cannot be specified. Data not currently available (e.g. explicit solver data when implicit is selected) are inactive. This means you must set enabling data before using dependent data:

```yaml
# WRONG:
General:
  InnerTimeStep: 0.01
  DynamicsSolutionMethod: Explicit

# CORRECT:
General:
  DynamicsSolutionMethod: Explicit
  InnerTimeStep: 0.01
```

### Automation
Text data files can easily be modified and/or generated by computer programs/scripts. Combined with a scripting language (Python, Perl, Ruby etc.), this forms a very effective automation tool. The OrcaFlex spreadsheet provides a facility for automating production of text data files. Variation models enable systematic variations of a base case. The expression evaluator provides another automation feature.

### UpdateModelWhilstReadingFile
Some data items are interpreted with respect to other data values (e.g. connection data). Updates to position and connection are postponed until the entire file has been loaded, which can be counter-intuitive for automation tasks where the same actions carried out interactively in the GUI behave as expected. The solution is to force OrcaFlex to update the model fully after each item is read, by setting:

```yaml
General:
  UpdateModelWhilstReadingFile: True
```

This setting is disabled by default because it affects load performance. For large YAML files it is not desirable, but for small variation files the impact is negligible. Use it as a matter of course for text data file automation.

### Expression Evaluator
OrcaFlex can understand mathematical expressions in text data files, indicated by a prefixed equals sign:

```yaml
General:
  StageDuration:
    - =4+3      # = 7
    - =5*(4+3)  # = 35
```

**Named variables** can be defined:

```yaml
Variables:
  BuildUp: 7
  Stage1: =5*BuildUp
General:
  StageDuration:
    - =BuildUp
    - =Stage1
```

**Supported operators:**
- Arithmetic: `+` `-` `*` `/`
- Exponentiation: `^`
- Comparison: `<` `<=` `>` `>=` `<>` `=` (evaluate to 1 if true, 0 if false; used with `if(X, Y, Z)`)

**Pre-defined constant:** `pi` = $\pi$

**Pre-defined functions:**

| Function | Description |
|---|---|
| `abs(X)` | Magnitude/absolute value of X |
| `sgn(X)` | Sign of X: -1 if X<0, +1 if X>0, 0 if X=0 |
| `rand` | Random number between 0 and 1 |
| `if(X, Y, Z)` | Conditional: Y if X≠0, Z if X=0 |
| `round(X)` | Nearest integer to X |
| `floor(X)` | Largest integer not greater than X |
| `ceil(X)` | Smallest integer not less than X |
| `pow(X, Y)` | X^Y |
| `sqrt(X)` | Square root of X |
| `exp(X)` | Exponential function e^X |
| `ln(X)` | Natural logarithm |
| `log10(X)` | Logarithm base 10 |
| `deg(X)` | Radians to degrees: $\frac{180}{\pi}$ X |
| `rad(X)` | Degrees to radians: $\frac{\pi}{180}$ X |
| `sin(X)` | Sine |
| `cos(X)` | Cosine |
| `tan(X)` | Tangent |
| `asin(X)` | Inverse sine |
| `acos(X)` | Inverse cosine |
| `atan(X)` | Inverse tangent |
| `atan2(Y, X)` | Two-argument inverse tangent |
| `sinh(X)` | Hyperbolic sine |
| `cosh(X)` | Hyperbolic cosine |
| `tanh(X)` | Hyperbolic tangent |
| `asinh(X)` | Inverse hyperbolic sine |
| `acosh(X)` | Inverse hyperbolic cosine |
| `atanh(X)` | Inverse hyperbolic tangent |

## Cross-References
- [[Textdatafiles,Automatinggeneration.md|Automating generation]] -- spreadsheet-based automation
- [[Textdatafiles,Examplesofsettingdata.md|Examples of setting data]] -- practical examples for setting model data via YAML
- [[Relativepaths.md|Relative paths]] -- how relative paths work in text data files
- Filemenu.htm -- opening and saving files
- Modelmenu.htm -- edit data as text
- Batchscript,Obtainingdatanames.htm -- data names
- Variationmodels.htm -- variation models
