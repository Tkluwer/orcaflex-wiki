---
title: "Ropewire"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["rope", "wire", "synthetic-rope", "wire-rope", "mooring", "line-type-wizard", "nylon", "polyester", "polypropylene", "6x19", "MBL", "nominal-diameter", "axial-stiffness", "added-mass"]
source_pages:
  - "orcaflex/source-summaries/Ropewire.md"
  - "orcaflex/source-summaries/Ropewire,Data.md"
  - "orcaflex/source-summaries/Ropewire,Axialandbendingstiffness.md"
  - "orcaflex/source-summaries/Ropewire,Massperunitlength.md"
  - "orcaflex/source-summaries/Ropewire,Minimumbreakingloads.md"
  - "orcaflex/source-summaries/Ropewire,Outer,innerandcontactdiameters.md"
  - "orcaflex/source-summaries/Ropewire,Stressdiametersandallowablestress.md"
related_entities:
  - "../entities/LineType.md"
  - "../entities/Line.md"
  - "../entities/Chain.md"
related_concepts: []
---
# Ropewire

## Overview

Ropewire is a line type category in OrcaFlex that covers both synthetic fibre ropes and steel wire ropes -- two classes of flexible tension members widely used in offshore towing, mooring, and winching applications. The line type wizard supports five distinct rope/wire construction types and derives all structural and hydrodynamic properties as functions of the rope's **nominal diameter** $d$.

The five construction types are:

1. **Nylon (8-strand Multiplait)** -- a synthetic fibre rope with nylon fibres
2. **Polyester (8-strand Multiplait)** -- a synthetic fibre rope with polyester fibres
3. **Polypropylene (8-strand Multiplait)** -- a synthetic fibre rope with polypropylene fibres
4. **6x19 wire rope with fibre core** -- a steel wire rope (6 strands of 19 wires) with a non-metallic fibre core
5. **6x19 wire rope with wire core** -- a steel wire rope with an independent steel wire rope core

Most of the derivation formulae are based on data from a catalogue published by Marlow Ropes Ltd (1995). All quantities are expressed as functions of the nominal diameter $d$ in metres, though OrcaFlex automatically adjusts the formulae to match the model's unit system.

A critical design note: the line type outer diameter derived by the wizard is **less** than the nominal diameter, because gaps between fibres mean not all of the specified nominal diameter contributes to displaced volume (buoyancy). Drag and added mass coefficients correspond to this derived OD, not the nominal diameter.

As with all wizard-generated values, these are approximate first estimates and suppliers' data should be preferred where available.

## Purpose and Typical Use

Rope/wire line types are used for:

- **Mooring lines**: wire rope upper sections in chain-wire mooring systems, or synthetic rope in taut-leg moorings
- **Towing arrangements**: tow lines between vessels
- **Winching**: lines connected to winch objects for active tension control
- **Lifting and deployment**: crane wires, A-frame rigging, guide wires
- **Tether systems**: tension-leg tendons, though steel pipe types are more common for this

The wizard's synthetic fibre rope types (nylon, polyester, polypropylene) are distinguished by their mass per unit length, axial stiffness, and minimum breaking load. Nylon ropes lose up to 15% of their strength when wet -- a behaviour captured by separate dry and wet MBL values. Wire ropes have significantly higher mass, stiffness, and strength than synthetic ropes of the same nominal diameter.

## Key Properties

### Wizard Inputs

| Input | Description |
|-------|-------------|
| Nominal Diameter $d$ | The overall diameter of the rope or wire. All derived properties are functions of $d$. |
| Construction | One of the five construction types listed above. Determines which derivation coefficients are used for mass, stiffness, OD, and MBL. |

### Outer, Inner, and Contact Diameters

The line type outer diameter is an **effective** diameter giving correct buoyancy, derived by equating the line type displaced volume $V = \pi\,OD^2/4$ to the estimated displaced volume of the actual rope/wire $V = m/\rho$, where $m$ is mass per unit length and $\rho$ the average material density:

$$OD = \begin{cases}
0.85 d & \text{nylon (density 1.14 te/m$^3$)} \\
0.86 d & \text{polyester (density 1.38 te/m$^3$)} \\
0.80 d & \text{polypropylene (density 0.91 te/m$^3$)} \\
0.82 d & \text{wire with fibre core (density 6.87 te/m$^3$)} \\
0.80 d & \text{wire with wire core (density 7.85 te/m$^3$)}
\end{cases}$$

The average material density for wire with fibre core was estimated assuming a 6:1 ratio between wire and fibre volume, with fibre taken to have the density of fresh water.

The inner diameter is set to zero for all construction types. Contact diameters are set to `~` for all types.

### Mass per Unit Length

Derived from Marlow Ropes catalogue data using simple statistical analysis:

$$m = \begin{cases}
0.6476 d^2 \text{ te/m} & \text{nylon} \\
0.7978 d^2 \text{ te/m} & \text{polyester} \\
0.4526 d^2 \text{ te/m} & \text{polypropylene} \\
3.6109 d^2 \text{ te/m} & \text{wire with fibre core} \\
3.9897 d^2 \text{ te/m} & \text{wire with wire core}
\end{cases}$$

Wire ropes are approximately 5-9 times heavier per unit length than synthetic fibre ropes of the same nominal diameter.

### Axial and Bending Stiffness

#### Fibre Ropes

Axial stiffness for fibre ropes is estimated from catalogue data reflecting the likely working environment: ropes that have been pre-worked (loaded to 50% MBL and rested for 24 hours), subjected to slowly-varying loads, and pre-soaked in water. Values are taken at the tangent of the stress-strain curve at 10% mean extension:

$$\text{axial stiffness} = \begin{cases}
1.18{\times}10^5 d^2 \text{ kN} & \text{nylon} \\
1.09{\times}10^6 d^2 \text{ kN} & \text{polyester} \\
1.06{\times}10^6 d^2 \text{ kN} & \text{polypropylene}
\end{cases}$$

Note that for loads varying at wave frequency, stiffness should be approximately twice these values. Nylon has approximately an order of magnitude lower stiffness than polyester and polypropylene, reflecting its greater elasticity.

#### Wire Ropes

Axial stiffness for wire ropes is calculated directly from Young's modulus $E$ (from the HER Group Marine Equipment & Wire Rope Handbook) and an assumed metallic area $A = 0.455 \times \pi d^2/4$:

$$E = \begin{cases}
1.03{\times}10^8 \text{ kN/m$^2$} & \text{fibre core} \\
1.13{\times}10^8 \text{ kN/m$^2$} & \text{wire core}
\end{cases}$$

$$\text{axial stiffness} = \begin{cases}
3.67{\times}10^7 d^2 \text{ kN} & \text{fibre core} \\
4.04{\times}10^7 d^2 \text{ kN} & \text{wire core}
\end{cases}$$

#### Bending Stiffness and Compression

For all construction types, **bending stiffness is set to zero**. For systems where bend stiffness is significant, this value should be overridden with the true value from the rope supplier. **Compression is not limited** for ropes (unlike chain), consistent with the assumption that ropes can sustain some compressive load in practice.

### Minimum Breaking Loads

The wizard displays approximate MBL values useful for setting the allowable tension. These are derived from manufacturers' catalogue data using least squares fitting:

| Rope/Wire Type | MBL (kN) |
|----------------|----------|
| Nylon (dry) | $163950\,d^2$ |
| Nylon (wet) | $139357\,d^2$ |
| Polyester | $170466\,d^2$ |
| Polypropylene | $105990\,d^2$ |
| Wire with fibre core | $584175\,d^2$ |
| Wire with wire core | $633358\,d^2$ |

Nylon ropes lose approximately 15% of their dry strength when wet. The formulae were found to give good agreement with manufacturers' data, other than underestimating MBL for small-diameter fibre ropes. Wire rope MBL values are approximately 3-6 times higher than synthetic ropes of the same nominal diameter.

### Drag and Added Mass

The wizard does not explicitly derive drag or added mass coefficients for ropes and wires -- these must be set manually by the user. However, the **warning** from the wizard data page is critical: because the derived line type OD is less than the nominal diameter $d$, drag and added mass coefficients must correspond to the derived OD, not the nominal diameter. When transferring drag data between programs that use different reference diameters, coefficients must be adjusted accordingly.

### Stress Diameters and Allowable Stress

The line type wizard sets stress diameters and allowable stress to `~` (unset) because the entire structure is load bearing. Stress results in OrcaFlex are typically not meaningful for complex structures such as ropes and wires.

## Relationships

Ropewire is one of the six structure types supported by the **[[../entities/LineType.md|line type wizard]]**. It produces a General-category line type. The generated line type is assigned to sections of a **[[../entities/Line.md]]**, providing the rope or wire's physical behaviour. One rope/wire line type can be shared across multiple line sections.

Ropewire complements **[[../entities/Chain.md]]** in mooring systems: chain is typically used for the bottom portion (providing weight and catenary stiffness), while wire rope or synthetic rope is used for the upper portion (providing lighter weight and axial compliance). Unlike chain, ropes have compression-is-limited set to false, meaning segments can support compression if bend stiffness is non-zero.

For synthetic fibre ropes that exhibit tension-dependent stiffness, the wizard's linear axial stiffness may need to be replaced with an axial static-dynamic stiffness model (coefficient or tabular method) on the line type data form.

## Common Workflows

### 1. Creating a Rope/Wire Line Type via the Wizard

1. Create a new line type on the line types data form.
2. Ensure the model is in reset state.
3. Open the wizard and select "Rope/Wire" as the structure category.
4. Enter the nominal diameter $d$ and select the construction type.
5. Review derived properties in Stage 2. Note the relationship between nominal diameter and derived OD.
6. In Stage 3, review all data and make any adjustments needed.
7. Click finish. Manually set drag coefficients, added mass coefficients, friction coefficients, and allowable tension (using the displayed MBL as guidance).

### 2. Setting Drag and Added Mass for Rope/Wire

Because derived OD is less than nominal diameter $d$, use coefficients that correspond to the derived OD as the reference diameter. For a wire rope with fibre core, the derived OD is $0.82 d$, so drag coefficients referenced to $d$ must be scaled by $1/0.82 \approx 1.22$ (the ratio of reference areas is $(d / 0.82d)^2 \approx 1.49$, and drag force uses both coefficient and diameter).

### 3. Using Rope/Wire in a Mooring System

1. Assign the rope/wire line type to the upper mooring line sections.
2. Assign a chain line type to the lower sections.
3. Set allowable tension based on the MBL displayed by the wizard, applying appropriate safety factors.
4. For synthetic ropes, consider whether axial static-dynamic stiffness is needed to capture tension-dependent stiffness behaviour during dynamic analysis.

### 4. Using MBL for Allowable Tension

The wizard's minimum breaking load values provide a starting point for setting allowable tension. A typical safety factor of 2-3 on MBL is common for mooring systems, but consult the applicable design code for your project.

## Gotchas and Notes

**Derived OD is less than nominal diameter.** This is the most important note for rope/wire modelling. The effective OD ($0.80d$ to $0.86d$) gives correct buoyancy but is smaller than the nominal diameter. Drag and added mass coefficients and diameters must be set consistently with this derived OD. Transferring data from programs that use the nominal diameter as the reference requires coefficient scaling.

**Values are approximate first estimates.** Properties are based on specific manufacturers' catalogue data (Marlow Ropes Ltd, 1995) and statistical fitting. Supplier-specific data should be preferred.

**Nylon loses strength when wet.** The wizard provides separate dry and wet MBL values. For subsea applications, the wet MBL ($139357 d^2$ kN) should be used as the basis for allowable tension.

**Fibre rope axial stiffness is load-history dependent.** The wizard values assume pre-worked ropes under slowly-varying loads at 10% mean extension. For wave-frequency loads, stiffness should be approximately doubled. A robust analysis may require sensitivity studies on axial stiffness or the use of static-dynamic stiffness modelling.

**Bending stiffness is zero by default.** Most rope systems rely on tension rather than bending to maintain shape. If your analysis involves significant bend curvature (e.g., bending over a fairlead or sheave), obtain the true bending stiffness from the rope supplier and override the wizard value.

**Stress results are not meaningful for ropes and wires.** Because stress diameters and allowable stress are unset, OrcaFlex's stress results should not be used. Use tension-based results and code checks instead.

**Wire rope axial stiffness is approximately 300 times that of nylon.** The large stiffness range across construction types means that selecting the wrong construction type will significantly affect mooring line dynamics and tensions.

**Compression is not limited.** Unlike chain, ropes can support compression in the model if bending stiffness is added. This is physically appropriate for wire ropes with some inherent bending stiffness but may be unrealistic for soft synthetic ropes. Consider limiting compression manually if needed.

## See Also

- [[../entities/LineType.md]] -- the line type object; rope/wire is one of six wizard structure types
- [[../entities/Line.md]] -- the line object whose sections reference rope/wire line types
- [[../entities/Chain.md]] -- complementary mooring line type with zero bend stiffness and compression-is-limited behaviour
- [[../entities/HoseAndUmbilical.md]] -- hose and umbilical line type categories derived from empirical relationships
