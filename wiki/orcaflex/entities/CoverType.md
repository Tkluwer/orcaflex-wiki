---
title: "Cover Type"
product: "OrcaFlex"
type: entity
category: "object"
topics: [cover type, buried lines, uplift resistance, soil cover, mobilisation, cover load models, Python variable data, ratcheting, downward stiffness]
source_pages:
  - "Covertypes.md"
related_entities:
  - "LineType.md"
  - "Line.md"
related_concepts:
  - "buried-lines.md"
---
# Cover Type

## Overview

A cover type is an OrcaFlex object that encodes the material properties of the soil or material covering a buried line. It governs the interaction between the line and the cover when the line experiences uplift, lateral movement, or downward re-entry -- the full soil-structure interaction for a pipeline or cable that has been trenched and backfilled, or naturally buried.

Each cover type defines the force-displacement relationship that resists upward motion of the line through the cover, handling peak resistance, mobilisation behaviour, unloading response, and the ratcheting mechanism that captures how cover material falls into the void beneath the pipe as it rises. Cover types are assigned to line sections via the line's seabed data, allowing different cover materials along the length of a single line.

## Purpose and Typical Use

Use cover types when modelling:

- **Buried pipelines** for upheaval buckling or lateral buckling analysis
- **Trenched and backfilled cables** where cover material restrains the line
- **Rock-dumped pipelines** with granular cover that provides uplift resistance
- **Burial scenarios** where the cover response is a critical part of the structural analysis

A cover type works alongside (and can replace) OrcaFlex's standard seabed contact model for the covered sections of a line. Where a cover type is active, the cover's resistance-displacement relationship replaces the normal seabed reaction forces for that section.

## Key Properties

### Resistance Data

| Name | Type | Description |
|------|------|-------------|
| **Resistance Scale** | Constant, variable data, or cover load model | The characteristic scale of the force resisting upward motion, per unit length. Usually set to the peak resistance. Often a function of cover height above the line. |
| **Normalised Resistance** | Constant or variable data | Non-dimensional factor dictating what proportion of the resistance scale is applied. Multiplied by the resistance scale to obtain uplift force. When variable, it is a function of upward pipe displacement non-dimensionalised by the mobilisation scale. |
| **Unloading Stiffness** | ~, N/A, or non-negative number | Determines behaviour when the line descends back into the cover after uplift. `~` uses the initial slope of the profile at zero displacement. `N/A` means elastic unloading along the original profile. Zero means no unloading. Only relevant for variable normalised resistance. |

### Mobilisation and Penetration

| Name | Type | Description |
|------|------|-------------|
| **Mobilisation Scale** | Constant, variable data, or cover load model | Non-dimensionalising factor for the x-axis of the normalised resistance curve. Commonly set to the peak mobilisation distance -- the displacement needed to mobilise peak uplift resistance. Available only with variable normalised resistance. |
| **Downward Stiffness** | Linear value, variable data, or ~ | The reaction force applied per unit depth of penetration into the cover, per unit area of contact. `~` uses the seabed normal stiffness at the seabed surface. Always elastic. |
| **Ratcheting Length** | Constant, variable data, or cover load model | The length scale controlling when downward stiffness takes effect upon reversal of motion. Infinity means downward stiffness only applies after the pipe returns to its as-buried position. Zero means immediate effect upon descent. A positive value defines the distance below the maximum uplift extent at which the stiffness engages. Corresponds to how much cover material falls into the void beneath the pipe as it rises. |

### Advanced Features

| Name | Description |
|------|-------------|
| **Layers** | Multi-layer cover modelling, available only with a cover load model. Enables simulation of lines buried under multiple different covering materials. |
| **Pen** | Defines the colour, line style, and thickness for drawing the cover type. Each line using the cover type can independently toggle drawing of covered sections. |

## Cover Load Models

A cover load model is a Python variable data source that allows specifying the resistance scale, mobilisation scale, and ratcheting length as exact mathematical formulae rather than tabulated data.

### Outputs

The Python source can define any or all of three functions:

1. `R_c` -- resistance scale per unit length
2. `d_m` -- mobilisation scale
3. `d_r` -- ratcheting length

Only the outputs actually in use need to be defined. Different cover load models can supply different outputs, and they can be mixed with constant values or tabular variable data.

### Inputs

1. `D` -- the covered line diameter
2. `H` -- the initial cover height, measured from the uppermost point of the line's cross section in its as-buried position. A scalar for single-layer cover; a Python list for multi-layer cover.
3. `z` -- the upwards displacement (mobilisation) of the line from its as-buried position

> **Warning:** Making `R_c`, `d_m`, or `d_r` functions of `z` means they become time-dependent quantities, which may increase simulation runtimes. Use only in advanced applications where the time-dependence is physically necessary.

## Relationships

- **Assigned to**: [[Line.md]] -- a line's seabed data specifies which cover types apply to which arc-length sections
- **Replaces**: the standard seabed contact model for covered line sections
- **Referenced by**: individual line nodes, which look up the local cover type to compute uplift resistance
- **Depends on**: the covered line diameter, which derives from the [[LineType.md]] outer contact diameter

## Common Workflows

1. **Define a single-layer soil cover**: Set a resistance scale (e.g. constant peak resistance), a normalised resistance curve (displacement vs. fraction of peak), a mobilisation scale, and a downward stiffness. Assign to the buried portion of a line.
2. **Model ratcheting uplift**: Set a finite ratcheting length so that as the pipe cycles up and down through the cover, the infill level rises, capturing the progressive accumulation of cover material beneath the pipe.
3. **Use a cover load model**: Write a Python variable data source that computes $R_c$ as a function of cover height $H$ and line diameter $D$, using an analytical soil model (e.g. a drained or undrained uplift formulation).

## Gotchas and Notes

- **Cover types are distinct from seabed types.** A cover type models the material specifically covering the line; the seabed type models the general seabed surface elsewhere.
- **The infill level** (the level below which downward stiffness applies) is determined by the ratcheting length. A value of infinity mimics perfectly elastic cover that reforms completely; a value of zero mimics granular cover that immediately fills the void.
- **Multi-layer covers** require a cover load model and are an advanced feature. Each layer can have different material properties, and the `H` input becomes a list of layer thicknesses.
- **Cover load models can mix sources**: you might use a Python model for $R_c$, a constant value for mobilisation scale, and a tabular variable data set for ratcheting length.

## See Also

- [[Line.md]] -- The line object, whose seabed data references cover types
- [[LineType.md]] -- Line types provide the contact diameters used for cover interaction calculations
- [[PyModel.md]] -- P-y models, which handle lateral soil resistance (complementing the vertical resistance from cover types)
