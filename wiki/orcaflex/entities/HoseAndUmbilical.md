---
title: "Hose and Umbilical"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["hose", "umbilical", "flexible-riser", "flowline", "line-type-wizard", "high-pressure-hose", "low-pressure-hose", "fold-flat-hose", "empirical-relationships", "axial-stiffness", "bending-stiffness", "stress"]
source_pages:
  - "orcaflex/source-summaries/Hosesandumbilicals.md"
  - "orcaflex/source-summaries/Hosesandumbilicals,Axialandbendingstiffness.md"
  - "orcaflex/source-summaries/Hosesandumbilicals,Dataforhoses.md"
  - "orcaflex/source-summaries/Hosesandumbilicals,Dataforumbilicals.md"
  - "orcaflex/source-summaries/Hosesandumbilicals,Massperunitlength.md"
  - "orcaflex/source-summaries/Hosesandumbilicals,Outer,innerandcontactdiameters.md"
  - "orcaflex/source-summaries/Hosesandumbilicals,Stressdiametersandallowablestress.md"
related_entities:
  - "../entities/LineType.md"
  - "../entities/Line.md"
related_concepts: []
---
# Hose and Umbilical

## Overview

Hose and Umbilical are two distinct line type categories in OrcaFlex, handled through separate wizards within the line type wizard system. Unlike Chain and Ropewire -- where properties are derived geometrically from a bar or nominal diameter -- hose and umbilical properties are derived from **empirically estimated relationships** fitted to project data. The general form is a power law:

$$y = a d^b$$

where $d$ is the inner diameter (for hoses) or outer diameter (for umbilicals), and $b$ is an integer value. Coefficients $a$ differ by category and property type.

Four categories are available across the two wizards:

- **High pressure hose**: flexible risers and flowlines of unbonded construction, inside diameters in the range 2 to 15 inches (50 to 380 mm)
- **Low pressure hose**: floating hoses of bonded rubber construction, inside diameter from 2 to 20 inches (50 to 500 mm)
- **Fold-flat hose**: low pressure hoses with steel reinforcement, inside diameter around 6 inches (150 mm)
- **Umbilical**: steel wire armour and thermoplastic hoses, outside diameter up to 250 mm

Data availability varies significantly by category. There are limited data for low pressure and fold-flat hoses. More data exist for high pressure hoses and umbilicals, but with considerable spread: for each property, the minimum and maximum ratio of observed value to fitted value is reported (e.g., 40%-160% for high pressure hose axial stiffness). Departing significantly from the indicative size ranges could generate misleading line type data.

As with all wizard-generated values, these are approximate first estimates. OrcaFlex recommends using suppliers' data where available.

## Purpose and Typical Use

**Hoses** are used for fluid transfer applications:

- **High pressure hoses**: flexible risers connecting subsea flowlines to floating production vessels; flowlines on the seabed; unbonded construction allows high pressure ratings
- **Low pressure hoses**: floating export hoses for offloading crude oil from FPSOs to tankers; bonded rubber construction handles flexing at the sea surface
- **Fold-flat hoses**: temporary or emergency fluid transfer; can be flattened when empty and reeled for storage

**Umbilicals** are multi-function cables carrying electrical power, communication signals, and hydraulic fluids between surface vessels and subsea equipment (submersibles, wellheads, manifolds).

Both hoses and umbilicals are modelled as Lines with appropriate line types. The wizard provides a rapid first-pass property set; detailed design should use specific manufacturer data.

## Key Properties

### Wizard Inputs

#### Hose Wizard

| Input | Description |
|-------|-------------|
| Inner Diameter $ID$ | The bore diameter of the hose. All derived line type properties are functions of this inner diameter. |
| Hose Type | **High pressure**, **low pressure**, or **fold-flat**. Each type has separate empirical coefficients for every derived property. |

#### Umbilical Wizard

| Input | Description |
|-------|-------------|
| Outer Diameter $OD$ | The overall outside diameter of the umbilical. All derived line type properties are functions of this outer diameter. |

### Mass per Unit Length

#### Hoses

For each hose type, mass per metre is estimated as a function of **inner** diameter:

$$m = \begin{cases}
0.7253\, ID \text{ te/m} & \text{high pressure } (55\%-145\%) \\
0.3642\, ID \text{ te/m} & \text{low pressure} \\
0.1844\, ID \text{ te/m} & \text{fold-flat}
\end{cases}$$

The ranges in parentheses indicate the spread of observed-to-fitted ratios in the underlying data set.

#### Umbilicals

For umbilicals, mass per metre is estimated as a function of **outer** diameter:

$$m = 1.8\, OD^2 \text{ te/m } (35\%-170\%)$$

### Outer, Inner, and Contact Diameters

#### Hoses

The inner diameter $ID$ is wizard input data. The outer diameter $OD$ is derived as a function of $ID$ and hose type:

$$OD = \begin{cases}
1.40\, ID \text{ m} & \text{high pressure } (90\%-150\%) \\
1.28\, ID \text{ m} & \text{low pressure} \\
1.34\, ID \text{ m} & \text{fold-flat}
\end{cases}$$

#### Umbilicals

The outer diameter $OD$ is wizard input data. The inner diameter is set to zero.

#### Contact Diameters

For both hoses and umbilicals, contact diameters are set to `~` (unset).

### Axial and Bending Stiffness

#### Hoses

Axial and bending stiffness are functions of **inner** diameter:

$$\begin{aligned}
\text{axial stiffness} &= \begin{cases}
2.80{\times}10^6\, ID \text{ kN} & \text{high pressure } (40\%-160\%) \\
3.40{\times}10^4\, ID \text{ kN} & \text{low pressure} \\
6.56{\times}10^3\, ID \text{ kN} & \text{fold-flat}
\end{cases} \\[6pt]
\text{bending stiffness} &= \begin{cases}
3{\times}10^4\, ID^4 \text{ kN m$^2$} & \text{high pressure } (45\%-300\%) \\
6{\times}10^2\, ID^3 \text{ kN m$^2$} & \text{low pressure} \\
1{\times}10^3\, ID^3 \text{ kN m$^2$} & \text{fold-flat}
\end{cases}
\end{aligned}$$

#### Umbilicals

Axial and bending stiffness are functions of **outer** diameter:

$$\begin{aligned}
\text{axial stiffness} &= 1.44{\times}10^6\, OD \text{ kN } (15\%-415\%) \\[4pt]
\text{bending stiffness} &= 3{\times}10^3\, OD^3 \text{ kN } (55\%-240\%)
\end{aligned}$$

#### Compression

For both hoses and umbilicals, **compression is not limited**. Because bending stiffness is significant, the line can support compressive loads.

### Stress Diameters and Allowable Stress

For both hoses and umbilicals, the wizard sets stress diameters and allowable stress to `~` (unset). OrcaFlex stress results are typically not meaningful for hoses and umbilicals.

### Spread and Limitations

The empirical relationships carry significant uncertainty. For high pressure hoses, the observed-to-fitted ratio ranges from 40% to 300% depending on the property. For umbilicals, the range is 15% to 415%. These spreads reflect the diversity of real hose and umbilical designs and the limited data sets from which the relationships were derived.

The size ranges listed in the wizard are indicative. OrcaFlex does not limit input to these ranges, but the empirical relationships were derived from a limited number of data points within these ranges. Extrapolation well beyond the indicative ranges can produce unreliable results.

## Relationships

Hose and Umbilical are two of the six structure types supported by the **[[../entities/LineType.md|line type wizard]]**. Each produces a General-category line type. The generated line type is assigned to sections of a **[[../entities/Line.md]]**, providing the line's physical behaviour.

Unlike Chain and Ropewire -- where properties follow from established engineering relationships (geometry, steel density, Young's modulus) -- hose and umbilical properties are **purely empirical**. This means:

- The wizard cannot derive drag coefficients, added mass coefficients, or friction coefficients. These must be set manually.
- The derived values represent typical products within the dataset's size range. A specific manufacturer's product may differ substantially.
- The relationships are not based on underlying physics and cannot be extrapolated reliably.

The distinction between the Hose and Umbilical wizards is essential: hoses use **inner diameter** as the primary input (the bore governs flow capacity and internal pressure rating), while umbilicals use **outer diameter** (the overall envelope governs installation and handling).

## Common Workflows

### 1. Creating a Hose Line Type via the Wizard

1. Create a new line type on the line types data form.
2. Ensure the model is in reset state.
3. Open the wizard and select "Hose" as the structure category.
4. Enter the hose inner diameter $ID$ and select the hose type (high pressure, low pressure, or fold-flat).
5. In Stage 2, review derived values. Check that the derived OD, mass, and stiffnesses are physically plausible for your application.
6. In Stage 3, review all data and make adjustments.
7. Click finish. Manually set drag coefficients, added mass coefficients, friction coefficients, and allowable tension -- the wizard does not derive these.

### 2. Creating an Umbilical Line Type via the Wizard

1. Create a new line type.
2. Ensure the model is in reset state.
3. Open the wizard and select "Umbilical" as the structure category.
4. Enter the umbilical outer diameter $OD$.
5. Review derived properties in Stage 2.
6. In Stage 3, review and adjust. Manually set all non-derived properties (drag, added mass, friction, allowable tension, minimum bend radii).

### 3. Selecting Between Hose Types

| Consideration | High Pressure | Low Pressure | Fold-Flat |
|---------------|---------------|--------------|-----------|
| Construction | Unbonded | Bonded rubber | Steel reinforced |
| Typical ID range | 2-15 inches | 2-20 inches | ~6 inches |
| Axial stiffness | High ($2.8{\times}10^6\,ID$) | Medium ($3.4{\times}10^4\,ID$) | Low ($6.56{\times}10^3\,ID$) |
| Bend stiffness exponent | $ID^4$ | $ID^3$ | $ID^3$ |
| Typical use | Risers, flowlines | Floating export | Temporary transfer |
| Data confidence | Moderate (spread provided) | Low (limited data) | Low (limited data) |

### 4. Supplementing Wizard Data with Supplier Information

For detailed design, use the wizard as a starting point and replace derived values with supplier-specific data where available. Key properties to verify against supplier data include:

- Mass per unit length (affects catenary shape and vessel payload)
- Axial stiffness (affects tension distribution and dynamic response)
- Bending stiffness (affects curvature, fatigue, and minimum bend radius compliance)
- Outer diameter (affects buoyancy, drag, and interference)

For umbilicals, supplier data on minimum bend radius as a function of tension is particularly important for design -- this can be entered as variable data on the line type form.

## Gotchas and Notes

**Empirical relationships have large spreads.** The observed-to-fitted ratios range from 15% to 415% across different properties and categories. A wizard-derived property could differ from a real product by a factor of 4 or more. For any analysis beyond preliminary feasibility, use supplier data.

**Departing from indicative size ranges can mislead.** The empirical relationships were derived from data within specific diameter ranges. Extrapolating well beyond these ranges -- for example, modelling a 600 mm umbilical when the data set covers up to 250 mm -- may produce unreliable property estimates.

**Hoses use ID, umbilicals use OD as the primary input.** This reversal reflects different design drivers: hose bore governs flow capacity, while umbilical envelope governs installation and handling. Entering the wrong diameter type will produce incorrect results.

**Drag and added mass are not derived.** The hose and umbilical wizards derive only structural properties (mass, diameters, stiffness). All hydrodynamic properties (drag coefficients, added mass coefficients, inertia coefficients) must be set manually. Use industry guidance (e.g., DNV recommended practices) for appropriate coefficient values.

**Stress results are not meaningful.** Stress diameters and allowable stress are unset because hoses and umbilicals are complex composite structures. OrcaFlex's stress calculations assume a homogeneous circular cross-section and do not apply to layered hose constructions or multi-component umbilicals. Use tension-based and curvature-based design checks instead.

**Data scarcity for low pressure and fold-flat hoses.** The empirical fits for these categories are based on very limited data and carry correspondingly high uncertainty. Consider high pressure hose relationships as a rough guide if your low pressure or fold-flat application is outside the typical size range.

**The wizard cannot overwrite what it does not derive.** When running the wizard multiple times, only the derived properties are regenerated. Manually set drag coefficients, friction coefficients, and other user-defined values are preserved. This is different from Chain and Ropewire wizards, where most properties are derived.

**Compression is not limited.** For bend-stiff hoses and umbilicals operating near the seabed, compression-is-limited may need to be set manually if compressive loads are unrealistic for the specific product.

## See Also

- [[../entities/LineType.md]] -- the line type object; hose and umbilical are two of the six wizard structure types
- [[../entities/Line.md]] -- the line object whose sections reference hose or umbilical line types
- [[../entities/Chain.md]] -- chain mooring line type, with properties derived geometrically rather than empirically
- [[../entities/Ropewire.md]] -- rope and wire line types, with catalogue-based property derivations
- [[../entities/HomogeneousPipe.md]] -- homogeneous pipe line type for steel risers, which uses physics-based property derivation (unlike the empirical hose/umbilical approach)
