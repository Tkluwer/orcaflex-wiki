---
title: "Python applied loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Pythonappliedloads.htm"
toc_path: "Modelling, data and results|Variable data"
source_hash: "ceb4662b78a16903c7912d5dbb7412feac5d3508.html"
topics: [variable-data, Python, applied-loads, forces, moments, simulation]
entities_referenced: [Variable data source, Python applied load, Line]
concepts_referenced: [Python-variable-data, applied-loads, ramping, simulation-time, arc-length]
related_pages: ["Pythonvariabledata.md", "Externalfunctions.md", "Variabledata.md"]
last_ingested: "2026-05-05"
---
# Python applied loads

## Summary
A Python applied load allows applying forces and moments as general functions of simulation time and (for lines) arc length. It is a type of Python variable data source with specific outputs (force F and moment M, as scalars or vectors) and inputs (simulation time t, arc length s for lines). The page also documents auxiliary quantities available in the equation script, including ramp factors and their derivatives/integrals.

## Key Content

### Outputs
- **F**: Applied force. Can be a scalar (used regardless of direction component) or a vector (tuple/list with three components, where the component corresponds to the x, y, or z force component being requested).
- **M**: Applied moment. Can also be a scalar or vector.

### Inputs
- **t**: The simulation time.
- **s**: The arc length of the line node at which the load acts (only available for lines).

### Additional Quantities in Equation Script
The following simulation-time-related quantities are also available in the Python variable data equation script:
- **t0**: Simulation time at the start of the simulation
- **rampStartTime**: Simulation time when the ramp becomes non-zero
- **rampFinishTime**: Simulation time when the ramp equals one
- **ramp**: Current value of the ramping factor
- **rampDot**: First time derivative of the ramping factor
- **rampDotDot**: Second time derivative of the ramping factor
- **intRamp**: Time integral of the ramping factor

## Cross-References
- [[Pythonvariabledata.md|Python variable data]] -- the parent variable data source type
- [[Externalfunctions.md|External functions]] -- more powerful but higher overhead alternative
- [[Variabledata.md|Variable data]] -- all variable data source types
