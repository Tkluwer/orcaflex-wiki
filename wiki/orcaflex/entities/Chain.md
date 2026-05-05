---
title: "Chain"
product: "OrcaFlex"
type: entity
category: "object"
topics: ["chain", "studlink", "studless", "anchor-chain", "mooring", "line-type-wizard", "bar-diameter", "drag-coefficients", "added-mass", "stiffness", "stress"]
source_pages:
  - "orcaflex/source-summaries/Chain.md"
  - "orcaflex/source-summaries/Chain,Data.md"
  - "orcaflex/source-summaries/Chain,Addedmass.md"
  - "orcaflex/source-summaries/Chain,Axialandbendingstiffness.md"
  - "orcaflex/source-summaries/Chain,Drag.md"
  - "orcaflex/source-summaries/Chain,Mechanicalproperties.md"
  - "orcaflex/source-summaries/Chain,Outer,innerandcontactdiameters.md"
  - "orcaflex/source-summaries/Chain,Stressdiametersandallowablestress.md"
related_entities:
  - "../entities/LineType.md"
  - "../entities/Line.md"
related_concepts: []
---
# Chain

## Overview

Chain is a line type category in OrcaFlex used to model anchor chain -- the most common mooring component for floating offshore structures. Anchor chain is characterised entirely by its nominal (bar) diameter $d$, the diameter of the metal bar that forms each link. The line type wizard derives all structural and hydrodynamic properties from this single parameter, producing a General-category line type with zero bend stiffness and compression-is-limited behaviour appropriate for link-to-link articulation.

Two chain link types are supported: **studlink** (each link has a central stud for rigidity and strength) and **studless** (links without studs). Both types share the same property derivation methodology but differ in their numerical coefficients, reflecting the additional metal mass and larger envelope of studlink chains. All wizard-derived property formulae are based on catalogue data from the chain manufacturer Scana Ramnas (1990 and 1995 catalogues).

As with all wizard-generated values, these properties are approximate first estimates. Due to variations in properties between products, OrcaFlex recommends using suppliers' data where available.

## Purpose and Typical Use

Chain line types are used primarily in **mooring analysis** for floating platforms -- catenary, taut, and semi-taut mooring systems. They are also used for anchor handling studies, towing arrangements, and lifting rigging. Chain sections are typically the lower portion of a mooring line (bottom chain), sometimes combined with wire rope in the upper section, or form the entire mooring leg from fairlead to anchor.

The line type wizard's chain option streamlines setup: the user enters the bar diameter and chooses the link type, and the wizard populates all relevant data fields. This removes the need to derive geometry, mass, stiffness, drag, and added mass from first principles or supplier catalogues.

## Key Properties

### Wizard Inputs

| Input | Description |
|-------|-------------|
| Bar Diameter $d$ | The diameter of the metal bar forming the chain links. All derived properties are functions of this diameter, assumed to be in metres. |
| Link Type | **Studless** or **Studlink**. Determines which set of coefficients the wizard applies across all derived properties. |

### Geometry (OD, ID, Contact Diameters)

The effective outer diameter of the line type representing the chain is derived by equating the volume per metre $V = m/\rho_s$ to the cylindrical cross-sectional area expression $V = \pi\,OD^2/4$, where $\rho_s = 7.8$ te/m$^3$ is the density of steel:

$$OD = \sqrt{\frac{4m}{\pi\rho_s}} = \begin{cases} 1.80 d \text{ m} & \text{(studless)} \\ 1.89 d \text{ m} & \text{(studlink)} \end{cases}$$

The inner diameter is set to zero. The **outer contact diameter** is set to the chain link envelope diameter (the extreme span across a link):

$$\text{contact diameter} = \begin{cases} 3.35 d \text{ m} & \text{(studless)} \\ 3.60 d \text{ m} & \text{(studlink)} \end{cases}$$

The inner contact diameter is unset (`~`).

### Mass per Unit Length

From Scana Ramnas catalogue data, the mass per metre length $m$ is:

$$m = \begin{cases} 19.9 d^2 \text{ te/m} & \text{(studless)} \\ 21.9 d^2 \text{ te/m} & \text{(studlink)} \end{cases}$$

The derivation further gives the centreline length of bar needed to make a single link: $l = 13.0 d$ (studless) or $l = 14.3 d$ (studlink), obtained by combining the volume per link from geometry with the volume per link from mass and steel density.

### Axial and Bending Stiffness

**Young's modulus** values, deduced from stress-strain relationships in which the cross-sectional area of two bars is taken as the load-bearing area, are:

$$E = \begin{cases} 5.44{\times}10^7 \text{ kN/m$^2$} & \text{(studless)} \\ 6.40{\times}10^7 \text{ kN/m$^2$} & \text{(studlink)} \end{cases}$$

Taking $A$ as the combined cross-sectional area of two bars, $A = 2(\pi d^2/4)$, the axial stiffness is:

$$EA = \begin{cases} 0.854{\times}10^8 d^2 \text{ kN} & \text{(studless)} \\ 1.010{\times}10^8 d^2 \text{ kN} & \text{(studlink)} \end{cases}$$

**Bending stiffness** is set to zero for both link types -- chain links articulate freely. Consistent with this, **compression is limited**, meaning a slack segment's compression is capped at the Euler buckling load $\pi^2 EI / l_0^2$, which for a zero-EI chain is zero, correctly preventing any compression.

### Drag Coefficients and Diameters

Following the guidance of DNV OS E301, section 701:

| Property | Studless | Studlink |
|----------|----------|----------|
| Normal drag coefficient | 2.4 | 2.6 |
| Normal drag diameter | $d$ | $d$ |
| Axial drag coefficient | 1.15 | 1.4 |
| Axial drag diameter | $d/\pi$ | $d/\pi$ |

The normal drag diameter is the bar diameter $d$; the axial drag diameter is $d/\pi$. Note that OrcaFlex calculates axial drag area as $\pi d_a l$, so using $d/\pi$ gives an effective area of $d \times l$.

### Added Mass Coefficients

The normal added mass coefficient is taken as $\C{an} = 1.0$, the same as a circular cylinder. For the axial coefficient, Bureau Veritas NR 493 guidance is followed: $\C{aa} = 0.5$. Both values apply identically to studless and studlink chains.

### Stress Diameters and Allowable Stress

The line type wizard sets stress diameters and allowable stress to `~` (unset) because the entire chain cross-section is load bearing. Stress results in OrcaFlex are typically not meaningful for chain.

### Friction and Minimum Breaking Load

The **friction coefficient** is typically 0.4 to 0.8 depending on the seabed (both types). Published data from Taylor and Valent (1984) give sliding friction coefficients of 0.74 for chain on sand and 0.56 on mud/clay.

**Minimum breaking loads** depend on nominal diameter and chain grade, derived from the manufacturer's catalogue:

$$\text{min breaking load} = c\, d^2 (44-80d) \text{ kN}$$

where $c$ is a grade-dependent constant: Grade 2 = $1.37{\times}10^4$, Grade 3 = $1.96{\times}10^4$, ORQ = $2.11{\times}10^4$, R4 = $2.74{\times}10^4$. Studless and studlink chains with the same nominal diameter withstand the same break and proof loads.

## Relationships

Chain is one of the six structure types supported by the **[[../entities/LineType.md|line type wizard]]**. It produces a General-category line type. The generated line type is then assigned to one or more sections of a **[[../entities/Line.md]]**, giving the line its physical behaviour. One Chain-derived line type can be shared across multiple line sections or multiple lines within the same model.

Chain differs from rope/wire line types in that it has zero bending stiffness and compression-is-limited behaviour, making it suitable for mooring lines where catenary action governs the response. Chain is not suitable for risers or structural members where bending stiffness is significant.

## Common Workflows

### 1. Creating a Chain Line Type via the Wizard

1. On the line types data form, create a new line type and give it a name.
2. Ensure the model is in reset state.
3. Open the line type wizard and select "Chain" as the structure category.
4. Enter the bar diameter $d$ and select the link type (studless or studlink).
5. Review the derived properties displayed in Stage 2 -- verify that OD, mass, axial stiffness, and drag coefficients are physically reasonable for your application.
6. In Stage 3, review all data. Bold items are wizard-derived. Make any adjustments needed, or go back to modify the wizard inputs.
7. Click finish to apply.
8. Manually set the friction coefficient (typically 0.4-0.8 depending on seabed type) and any other values the wizard could not derive.

### 2. Using Chain in a Mooring Line

1. Assign the chain line type to the appropriate sections of the line (typically the lower portion for a chain-wire mooring, or the entire line for an all-chain mooring).
2. For the associated wire rope sections, create a separate rope/wire line type.
3. Ensure the statics method is appropriate: catenary statics handles chain naturally since bend stiffness is zero.
4. When defining line end connections at the anchor, set height above seabed to 0 to avoid unrealistic seabed reaction forces at the end node.

### 3. Re-deriving After Design Changes

If the chain bar diameter changes, re-open the wizard on the same line type (in reset state). Note that re-running the wizard overwrites all wizard-derived data, so any manual adjustments (e.g., custom friction coefficients) must be re-applied afterwards.

## Gotchas and Notes

**Values are approximate.** The wizard-derived properties are first estimates based on specific manufacturers' catalogue data. Properties for chain from different manufacturers may vary. Where supplier data is available, prefer it over wizard output.

**Effective OD is not the physical link dimension.** The line type outer diameter (1.80d or 1.89d) is an equivalent diameter giving correct buoyancy, not the physical diameter of a chain link. The link envelope diameter (3.35d or 3.60d) is the outer contact diameter used for seabed and solid contact calculations.

**Stress results are not meaningful.** Because the entire chain cross-section is load bearing and stress diameters are unset, OrcaFlex's stress and fatigue results should not be used for chain line types. Use tension-based results (effective tension, wall tension) instead.

**No bending stiffness.** Chain has zero EI, which means compression must be limited to prevent unrealistic compressive forces. If your analysis requires any bending stiffness, consider using a different line type category.

**Wizard re-derivation overwrites manual edits.** Re-opening the wizard and clicking finish regenerates all derived data, discarding any post-wizard manual adjustments.

**Axial drag area factor of pi.** OrcaFlex calculates axial drag area as $\pi d_a l$. The wizard sets $d_a = d/\pi$, yielding an effective area of $d \times l$. When transferring drag data from other programs, be aware that some software omits the $\pi$ factor.

## See Also

- [[../entities/LineType.md]] -- the line type object that holds all chain properties; chain is one of six wizard structure types
- [[../entities/Line.md]] -- the line object whose sections reference chain line types
- [[../entities/Ropewire.md]] -- another mooring line category: synthetic and wire rope line types, which have non-zero axial stiffness and no compression limiting
- [[../entities/HoseAndUmbilical.md]] -- hose and umbilical line type categories, which use empirical relationships rather than geometric derivations
