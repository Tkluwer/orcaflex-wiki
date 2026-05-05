---
title: "Modelling nonlinear homogeneous pipes"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingnonlinearhomogeneouspipes.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "8c755d9db31164233914ac9e72574620becd3721.html"
topics: [modelling, nonlinear, homogeneous-pipe, stress-strain, Ramberg-Osgood, plasticity, bend-stiffness, yield]
entities_referenced: ["Line", "Line Type"]
concepts_referenced: ["nonlinear-stress-strain", "Ramberg-Osgood", "plasticity", "bend-moment-curvature", "direct-tensile-strain", "homogeneous-pipe", "yield-stress"]
related_pages: ["Modellingbendrestrictors.md", "Linetypes,Structuredata.md", "Linetypes,Data.md", "Linetypes,Geometry,massexpansiondata.md", "Linetypes,Plasticitywizard.htm"]
last_ingested: "2026-05-05"
---
# Modelling nonlinear homogeneous pipes

## Summary
This page covers how to model nonlinear stress-strain relationships in OrcaFlex homogeneous pipes, most commonly used for elastomeric bend stiffeners or plastic deformation of steel pipes during installation. It explains the advantages of the homogeneous pipe category over the general category, the two ways to define stress-strain relationships (Ramberg-Osgood curve or tabular), how OrcaFlex handles direct tensile strain variation, and the algorithm for generating bend moment-curvature relationships.

## Key Content

### Overview
A nonlinear stress-strain relationship is most commonly used to model nonlinear behaviour of elastomeric bend stiffeners or plastic deformation of steel pipes during installation. This may be used with a line type of category either general or homogeneous pipe.

**Advantages of the homogeneous pipe category:**
1. Data entered directly, without needing the line type wizard for homogeneous pipe or the plasticity wizard -- simpler data checking.
2. The effects of a diameter profile and a nonlinear material (e.g., bend stiffener) are handled automatically.
3. The effects of direct tensile strain variation are handled automatically.
4. Stress results are derived using the stress-strain relationship.

**Important:** If you wish to model hysteretic bending behaviour, you must use a line type of the general category.

### Data

#### Stress-Strain Relationship
The relationship between stress and strain can be specified by either **Ramberg-Osgood curve** or **Stress-strain table**.

#### Ramberg-Osgood Parameters
Material E, Reference Stress ($\sigma_\mathrm{y}$, usually taken to be yield stress), $K$, $n$ define:

$$
\epsilon(\sigma) = 
    \begin{cases}
        \cfrac{\sigma}{E} + K\left(\frac{\sigma}{\sigma_\mathrm{y}}\right)^n  & \text{for }\sigma{\geq}0 \\
        -\epsilon(-\sigma) & \text{for }\sigma{\lt}0
    \end{cases}
$$

**Note:** An alternative parameterisation of the Ramberg-Osgood equation exists. It is straightforward to convert between the two forms, but take care that data correspond to the parameterisation given here.

#### Stress-Strain Table
Directly defines the relationship between stress and strain. Values for positive strain must be entered; negative strain values are determined by reflection so that $\epsilon(\sigma) = -\epsilon(-\sigma)$. The table is interpolated linearly; linear extrapolation is used for values outside the table.

### Model Building
OrcaFlex uses the stress-strain relationship to generate a table of bend moment against curvature, using the same algorithm as the plasticity wizard. Each segment in the model uses a distinct bend moment / curvature table -- necessary if the line type has a non-uniform diameter profile.

The bend moment / curvature relationship depends upon:
1. The stress-strain relationship
2. The line type inner and outer diameter
3. The direct tensile strain

**Direct tensile strain effect:** This can be significant if it is large. Consider a steel pipe under tension such that the direct tensile strain equals the yield strain -- any small curvature will yield the pipe outer fibres. An unstressed steel pipe (zero direct tensile strain) can withstand significant curvature before outer fibres yield.

**Performance assumption:** The bend moment / curvature relationship could in principle be recalculated at each time step, but this would incur significant performance cost. Instead, the assumption is that the effect of dynamic variation of direct tensile strain on the bend moment / curvature relation is small. This allows using a constant value of direct tensile strain *for the purpose of deriving the bend moment / curvature relation*. Each segment has a distinct relationship based on a distinct constant value. OrcaFlex does, of course, account for dynamic variation of direct tensile strain when calculating wall tension, effective tension, etc.

**Algorithm for choosing the constant value:**
1. Perform a statics calculation assuming zero direct tensile strain. Create nonlinear bend moment / curvature relationships for each segment under this assumption.
2. The direct tensile strain values from this initial static solution are used to update the nonlinear bend moment / curvature relationships.
3. Repeat the statics calculation with the updated relations to obtain a solution accounting for direct tensile strain effects.

### Stress Results
The nonlinear stress-strain relationship is used to calculate certain stress results from strain values. Nonlinear stress-strain leads to a nonlinear elastic *bend* stiffness, but the *axial* and *torsional* stiffnesses are assumed to remain linear. The only stress results affected are those depending on bending:
- Max bending stress
- Von Mises stress
- Max von Mises stress
- zz stress

## Cross-References
- [[Modellingbendrestrictors.md]] -- Modelling bend stiffeners
- [[Linetypes,Structuredata.md]] -- Line type structural data (nonlinear bend stiffness, Young's modulus)
- [[Linetypes,Data.md]] -- Line type category data
- [[Linetypes,Geometry,massexpansiondata.md]] -- Profiled line types and diameter data
- Links to pages not yet ingested: Linetypes,Plasticitywizard.htm; Homogeneouspipe.htm; Linetheory,Calculationstage2bendmoments.htm; Lineresults,Stressstrain.htm
