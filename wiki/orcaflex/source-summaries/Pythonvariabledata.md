---
title: "Python variable data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Pythonvariabledata.htm"
toc_path: "Modelling, data and results|Variable data"
source_hash: "f0425fe3d758c7834eeaffa9e25aea34be6fba6d.html"
topics: [variable-data, Python, equations, SymPy, user-defined-formulae, constants]
entities_referenced: [Variable data source, Python variable data, Cover type]
concepts_referenced: [Python-variable-data, SymPy, equation-script, constants, dimensions, test-input-output, frequency-domain, derivatives, Jacobian]
related_pages: ["Externalfunctions.md", "Pythonappliedloads.md", "Variabledata.md", "Generaldata.md", "Covertypes.md"]
last_ingested: "2026-05-05"
---
# Python variable data

## Summary
Python variable data sources allow defining data items using bespoke mathematical formulae, supporting multiple independent variables (unlike tabular variable data) and exact evaluation (avoiding interpolation). They require less overhead than external functions and, when using SymPy, can automatically compute derivatives needed by OrcaFlex. Users can define equations in terms of input symbols and constants, test them interactively, and associate context-dependent constant values with specific model objects.

## Key Content

### Overview
Python variable data sources allow defining data items as mathematical formulae. Each data item is labelled by an output symbol (e.g., $R_c$ for cover type resistance scale) and specified as an equation of input symbols (e.g., $H$ for cover height, $D$ for line diameter). Generically:

$$y_1 = f_1(x_1, x_2, \ldots; c_1, c_2, \ldots), \quad y_2 = f_2(x_1, x_2, \ldots; c_1, c_2, \ldots), \ldots$$

where $f_1, f_2, \ldots$ are user-specified functions.

### Advantages Over Tabular Variable Data
1. Multiple independent variables (tabular supports only one)
2. Exact formula evaluation avoids interpolation errors
3. Lower overhead than external functions
4. SymPy mode can automatically compute derivatives

**Note:** Python must be installed to use Python variable data sources.

### Equation Type
Determines whether output variables are interpreted as SymPy expressions or ordinary Python:
- **SymPy**: Usually faster, can be automatically differentiated for Jacobians
- **Python**: Faster and more intuitive with conditional branching

Note: The SymPy module must be installed for the SymPy equation type.

### Evaluate Derivatives
Specifies whether OrcaFlex should differentiate formulae when needed (e.g., for convergence). Only available with SymPy equation type. Turning off derivatives can improve performance but may cause poor convergence.

**Note:** Computation of derivatives is always recommended for frequency domain analyses, since Jacobians directly influence frequency domain load results.

### Equation Script
Define formulae for each required output symbol as a function of input symbols and constants. Output and input symbols are documented per data item; defaults set all outputs to zero. Common mathematical functions (sin, cos, sqrt, etc.) are pre-imported; others can be imported normally.

### Test Input/Output
Allows testing equation scripts by setting input symbols to specific values and observing computed outputs. Features:
- Error messages displayed in the test output box
- `context` variable to specify which constants apply
- `testCurve` dictionary to plot graphs of the equation:
  - `from`, `to`, `step`: x-axis range and increment
  - `input`, `output`: which symbols to plot
  - `inputComp`, `outputComp`: 0-based component indices for vector quantities

### Constants
Constants represent physical properties of the modelled system. Defined by pressing the **edit constants** button. Each constant has:

**Name**: Symbolic name referenced in the equation script.

**Context**: Which model object the constant applies to. **All** means the same value applies to all objects using this data source. Context-specific values allow sharing equations between objects with different properties.

**Value**: The numeric value.

**Dimensions**: String specifying physical dimensions using fundamental components:
- `"LL"`: length
- `"MM"`: mass
- `"TT"`: time
- `"FF"`: force
- `"$S"`: stress or pressure
- `"$E"`: energy
- `"$P"`: power

Components separated by `.` or `/`, with optional exponent `^N`. Examples:
- `"LL^2"`: area
- `"FF.LL"`: moment
- `"LL.TT^-1"`: velocity
- `"MM/LL^3"`: density
- `"FF/LL^2"`: stress/pressure (equivalent to `"$S"`)

**Units**: Read-only; shows the units given the model's units system and the constant's dimensions.

## Cross-References
- [[Externalfunctions.md|External functions]] -- more powerful but higher-overhead alternative
- [[Pythonappliedloads.md|Python applied loads]] -- specific applied load use case
- [[Variabledata.md|Variable data]] -- all variable data source types
- [[Generaldata.md|General data]] -- units system and frequency domain settings
- [[Covertypes.md|Cover types]] -- example application context
