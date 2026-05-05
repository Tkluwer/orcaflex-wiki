---
title: "Line results: Stress / strain"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Lineresults,Stressstrain.htm"
toc_path: "Modelling, data and results|Lines|Line results"
source_hash: "60d9cc876d9e1f2565cb87880de51885fbed8737.html"
topics: ["line", "results", "stress", "strain", "pipe-stress", "von-mises", "hoop-stress", "bending-stress", "shear-stress", "linerresults"]
entities_referenced: ["Line", "LineType"]
concepts_referenced: ["total-mean-axial-strain", "direct-tensile-strain", "max-bending-strain", "worst-ZZ-strain", "ZZ-strain", "max-pipelay-von-Mises-strain", "internal-pressure", "external-pressure", "net-internal-pressure", "direct-tensile-stress", "max-bending-stress", "worst-ZZ-stress", "hoop-stress", "max-xy-shear-stress", "von-Mises-stress", "max-von-Mises-stress", "RR-stress", "CC-stress", "ZZ-stress", "RC-stress", "RZ-stress", "CZ-stress", "bending-stress", "Pm", "Pb", "primary-membrane-stress", "primary-bending-stress", "stress-matrix", "Lame-equation", "stress-loading-factors", "stress-diameters", "nonlinear-stress-strain", "homogeneous-pipe", "Poisson-ratio", "gauge-pressure"]
related_pages: ["Lineresults.md", "Lineresults,Endloads.md", "Linetheory,Pipestresscalculation.md", "Linetheory,Pipestressmatrix.md", "Linetheory,Linepressureeffects.md", "Linetheory,Calculationstage1tensionforces.md", "Linetypes,Stressdata.md", "Linetypes,Structuredata.md", "Linetypes,Data.md", "Linetypes,Geometry,massexpansiondata.md", "Modellingnonlinearhomogeneouspipes.md", "Linedata.md", "Coordinatesystems.md"]
last_ingested: "2026-05-05"
---
# Line results: Stress / strain

## Summary
This page documents the stress and strain results available for OrcaFlex lines. Results are available at mid-segment points and line ends. The stress calculations assume a single simple cylinder of specified stress OD/ID made of homogeneous material, accounting for tension, bending, shear, and hoop stress (using the Lame equation for thick-walled cylinders). The page lists six key assumptions and limitations (valid only for steel/titanium risers, not composite flexible risers; nonlinear stiffness limitations; stress concentrations at joints not accounted for). Results covered include: total mean axial strain, direct tensile strain, max bending strain, worst ZZ strain, ZZ strain (at specified cross-section position), max pipelay von Mises strain (with its specific industry formulation), internal/external/net pressure, and comprehensive stress results: direct tensile stress, max bending stress, worst ZZ stress, hoop stress, max xy shear stress, von Mises stress / max von Mises stress (with different calculation methods depending on torsion inclusion), individual stress components (RR, CC, ZZ, RC, RZ, CZ), bending stress, and primary membrane (Pm) and primary bending (Pb) stresses.

## Key Content

### Assumptions
Stress and strain results are available at mid-segment points and at [line ends](Lineresults,Endloads.htm). The stress calculations make the following assumptions (for terminology see the [pipe stress calculation](Linetheory,Pipestresscalculation.htm#Terminology) topic):

1. At each point along the line all the loads are taken by a single simple cylinder of the specified stress OD and stress ID and made of a homogeneous material.
2. The stresses included are those due to tension, bending, shear and hoop stress.
3. The loads (tension, bend moment, shear and torque) which are used in stress calculations are scaled before being used. Scaling is done either by the [stress loading factors](Linetypes,Stressdata.htm#LineTypeStressLoadingFactors), or will be done automatically if homogeneous pipe [additional bending stiffness](Linetypes,Structuredata.htm#HomogeneousPipeAdditionalBendStiffness) is in use.
4. Internal pressure in the line generates wall tension in the line as it would do in a sealed cylinder.
5. For the purpose of calculating the components of the [stress matrix](Linetheory,Pipestressmatrix.htm), the shear stress is assumed to be uniformly distributed across the cross section. Although this is not strictly the case, the shear stress is normally negligible so this simplifying assumption is reasonable.
6. The hoop stress due to static internal and external pressure at the current $Z$-level is included, and is calculated using the standard Lame equation for thick walled cylinders. However the effect of dynamic variations in pressure, for example from the passage of the wave, are not included.

### Limitations of Stress Calculations
These assumptions mean that the stress calculations are only valid for pipes such as steel or titanium risers, not for composite flexible risers, ropes chains, etc.

If the pipe has nonlinear [stiffness](Linetypes,Structuredata.htm) then OrcaFlex cannot, in general, accurately calculate pipe stresses. We use the same formulae for stress calculation as for linear stiffness. For example, the bending stress is calculated as $|\vec{m}|r/I_\mathrm{xy}$. An exception to this is made for a [homogeneous pipe](Linetypes,Data.htm#LineTypeCategory) with [nonlinear stress-strain](Linetypes,Structuredata.htm#LineTypeYoungsModulus), where stress results are calculated using the [stress-strain data](Modellingnonlinearhomogeneouspipes.htm). This approach is valid provided that the direct tensile stress remains within the linear elastic region of the stress-strain curve.

If the line type [stress diameters](Linetypes,Stressdata.htm#LineTypesStressDiameters) differ from the [outer and inner diameters](Linetypes,Geometry,massexpansiondata.htm#LineTypeDiameters), then see the [note on the line pressure effects](Linetheory,Linepressureeffects.htm#StressDiametersNote) page.

OrcaFlex does not, and indeed cannot, allow for the complex stress concentrations that can occur at joints or at the top and bottom of a riser.

## Results

### Total Mean Axial Strain
Available at mid-segment points. This result corresponds to the total mean axial strain presented in the theory describing OrcaFlex [line tension calculations](Linetheory,Calculationstage1tensionforces.htm#LinesCalculatingTensionForces). The stretched length used here includes contributions from all possible sources of strain.

### Direct Tensile Strain
Available at mid-segment points and line ends. The component of axial strain due to [wall tension](Linetheory,Calculationstage1tensionforces.htm), $T_\mathrm{w}$ (which includes the effects of internal pressure, external pressure, and tension torque coupling). In the case of linear [axial stiffness](Linetypes,Structuredata.htm#LineTypeAxialStiffness), $\EA$, it is calculated as $T_\mathrm{w}/\EA$. When the axial stiffness is nonlinear, the variable data source is linearly interpolated and the strain corresponding to the value of wall tension is reported.

**Note:** The direct tensile strain result is not available at arc lengths where the line type uses [hysteretic, externally calculated, or static-dynamic](Linetypes,Structuredata.htm#DirectTensileStrainForHystereticOrExternallyCalculatedWallTension) axial stiffness. Derived results **Worst ZZ strain**, **ZZ strain** and **Max pipelay von Mises strain** are also unavailable.

### Max Bending Strain
Available at mid-segment points and line ends. The axial strain due to bending at the outer fibre on the outside of the bend.

### Worst ZZ Strain
Available at mid-segment points and line ends. This is whichever of direct tensile strain $\pm$ max bending strain has the larger absolute value.

### ZZ Strain
Available at mid-segment points and line ends. Calculated as direct tensile strain + bending strain. ZZ strain varies across the cross section, and so its value is reported at a specified [cross section position](Lineresults.htm#CrossSectionRTheta), $(r,\theta)$.

### Max Pipelay Von Mises Strain
Available at mid-segment points and line ends. A simplified equivalent strain measure commonly used in S-lay analysis, given by:

$$\epsilon_\mathrm{vm} = \sqrt{ \epsilon_\mathrm{zz}^2 + \epsilon_\mathrm{cc}^2 - \epsilon_\mathrm{zz}\epsilon_\mathrm{cc} }$$

where $\epsilon_\mathrm{zz}$ is the axial strain, due to direct tensile strain and bending strain, and $\epsilon_\mathrm{cc}$ is the hoop strain, calculated as:

$$\epsilon_\mathrm{cc} = \sigma_\mathrm{cc} / E_\textrm{eff}$$

Here, $\sigma_\mathrm{cc}$ is the [hoop stress](Linetheory,Pipestressmatrix.htm) and $E_\textrm{eff}$ is an effective Young's modulus. For a [homogeneous pipe](Linetypes,Data.htm#LineTypeCategory) $E_\textrm{eff}$ is equal to the user-specified $E$ when $E$ is constant. When nonlinear Young's modulus is used, $E_\textrm{eff}$ is equal to the stress-strain curve gradient at zero strain.

For line types without an explicitly defined Young's modulus, $E_\textrm{eff}$ is calculated as:

$$E_\textrm{eff} = C_2 EI_\textrm{nom} / I_\mathrm{xy}$$

where $C_2$ is the bending [stress loading factor](Linetypes,Stressdata.htm#LineTypeStressLoadingFactors) and $EI_\textrm{nom}$ the nominal bending stiffness, defined to be the bending stiffness at zero curvature.

The pipelay von Mises strain is evaluated at four points in the plane of bending: the inner and outer pipe fibres on each side of the neutral axis of bending. The maximum of these values is reported.

**Note:** The pipelay von Mises strain result is formulated in a way commonly used in the pipelay industry, and relies upon a number of simplifying assumptions which make it inconsistent with more formal definitions of equivalent strain. The pipe axes are assumed to be the principal axes of the strain tensor, therefore shear strains are not included. The pipe radial strain is assumed to be small and is neglected. A [Poisson ratio](Linetypes,Structuredata.htm#PoissonRatio) of zero is assumed in the derivation of this result; to be completely consistent, a Poisson ratio of zero may be given for the line type.

### Internal and External Pressure
Available at mid-segment points and line ends. The internal and external static pressures, $p_\mathrm{i}$ and $p_\mathrm{o}$, as defined in [line pressure effects](Linetheory,Linepressureeffects.htm).

Pressures in OrcaFlex are gauge pressures, not absolute pressures. That is, they are relative to atmospheric pressure and so can be as low as minus 1 atmosphere (-101.325 kPa).

### Net Internal Pressure
Available at mid-segment points and line ends. Defined as $p_\mathrm{i} - p_\mathrm{o}$.

### Direct Tensile Stress
Available at mid-segment points and line ends. The axial stress due to wall tension (which includes the effects of internal and external pressure). It is constant across the cross section and calculated as $T_\mathrm{w}/a_\textrm{stress}$. A positive value indicates tension; a negative value indicates compression.

### Max Bending Stress
Available at mid-segment points and line ends. The maximum value that the bending stress takes anywhere in the cross section, given by:

$$\textrm{max bending stress} = \frac{C_2 |\vec{m}| O\!D_\textrm{stress}}{2 I_\mathrm{xy}}$$

where $C_2$ is the bending [stress loading factor](Linetypes,Stressdata.htm#LineTypeStressLoadingFactors). This maximum occurs at the extreme fibre on the outside of the bend.

For a [homogeneous pipe](Linetypes,Data.htm#LineTypeCategory) with [nonlinear stress-strain](Linetypes,Structuredata.htm#LineTypeYoungsModulus):

$$\begin{aligned}
    \textrm{max bending stress}
      &= \sigma(\epsilon_\mathrm{zz}) - \textrm{direct tensile stress} \\
      &= \sigma(\epsilon_\mathrm{zz}) - \frac{T_\mathrm{w}}{a_\textrm{stress}}
\end{aligned}$$

where $\sigma(\epsilon)$ is the given [stress-strain relationship](Modellingnonlinearhomogeneouspipes.htm) and $\epsilon_\mathrm{zz}$ is the axial strain at the extreme fibre on the outside of the bend.

### Worst ZZ Stress
Available at mid-segment points and line ends. The value of [zz stress](Linetheory,Pipestressmatrix.htm#AxialStress) that has the greatest magnitude anywhere in the cross section.

### Worst Hoop Stress
Available at mid-segment points and line ends. The [hoop stress](Linetheory,Pipestressmatrix.htm#PipeHoopStress) $\sigma_\mathrm{cc}$ is due to internal and external pressure. It varies across the section and can be positive (tension) or negative (compression); this result reports the hoop stress of greatest magnitude. It is obtained by finding the point in the cross section where the unsigned magnitude of the hoop stress is largest: this must be at either the inside or the outside fibre of the stress area.

### Max xy Shear Stress
Available at mid-segment points and line ends. This value is based upon an assumption that the pipe is thin walled, and is calculated as:

$$\textrm{max xy-shear stress} = \frac{C_4 |\tau|\, O\!D_\textrm{stress}}{2I_\mathrm{z}} + \frac{2\, C_3 |\vec{s}|}{a_\textrm{stress}}$$

where $C_3$ and $C_4$ are the shear and torsional [stress loading factors](Linetypes,Stressdata.htm#LineTypeStressLoadingFactors) respectively.

### Von Mises Stress, Max Von Mises Stress
Available at mid-segment points and line ends. The von Mises stress, $\sigma_\mathrm{vm}$, is often used as a yield criterion. It is a combination of all the components of the stress matrix; in terms of principal stresses it is given by:

$$\sigma_\mathrm{vm} = \sqrt{ \frac{(\sigma_1-\sigma_2)^2 + (\sigma_2-\sigma_3)^2 + (\sigma_3-\sigma_1)^2}{2} }$$

where $\sigma_1,\sigma_2,\sigma_3$ are the principal stresses, i.e. the eigenvalues of the $3{\times}3$ [stress matrix](Linetheory,Pipestressmatrix.htm).

The **von Mises stress** varies across the cross section, so its value is reported at a specified [cross section position](Lineresults.htm#CrossSectionRTheta), $(r,\theta)$.

The **max von Mises stress** is an estimate of the maximum value of the von Mises stress over the cross section. The way in which it is calculated depends on whether the line [includes torsion](Linedata.htm#IncludeTorsion) or not:

1. If torsion is not included, then we assume that the torque is zero. In this case the maximum value of the von Mises stress must occur in the plane of bending. We also assume that the maximum occurs at either the inner or outer fibre. OrcaFlex therefore calculates the von Mises stress at 4 points ($R = \pm I\!D_\textrm{stress}/2$ and $\pm O\!D_\textrm{stress}/2$, in the plane of bending) and reports the largest value.
2. If torsion *is* included, then the maximum value of the von Mises stress can, in general, occur anywhere in the pipe wall, so OrcaFlex calculates the von Mises stress at a grid of points across the pipe wall and reports the largest value found. The grid comprises 36 $\theta$-values (i.e. every 10 degrees around the pipe circumference) at each of 5 $R$-values across the pipe wall.

### RR Stress, CC Stress, ZZ Stress, RC Stress, RZ Stress, CZ Stress
Available at mid-segment points and line ends. These are the individual stress components at a specified [cross section position](Lineresults.htm#CrossSectionRTheta), $(r,\theta)$. See the [pipe stress calculation](Linetheory,Pipestresscalculation.htm) and [pipe stress matrix](Linetheory,Pipestressmatrix.htm) topics for details.

### Bending Stress
Available at mid-segment points and line ends. Calculated as zz stress $-$ direct tensile stress. Bending stress varies across the cross section and so its value is reported at a specified [cross section position](Lineresults.htm#CrossSectionRTheta), $(r,\theta)$.

### Pm, Pb
Available at mid-segment points and line ends. These are the primary membrane stress and primary bending stress, respectively. The results are defined in terms of the ZZ stress, $\sigma_\textrm{ZZ}(r,\theta)$ as follows:

$$\begin{aligned}
    P_\mathrm{m}(\theta) &= \sigma_\textrm{ZZ}(r_\textrm{mid}, \theta) \\
    P_\mathrm{b}(\theta) &= \sigma_\textrm{ZZ}(r_\textrm{outer}, \theta) - P_\mathrm{m}(\theta) \\
    r_\textrm{mid} &= (O\!D_\textrm{stress} + I\!D_\textrm{stress})/4 = \textrm{the mid-wall radius} \\
    r_\textrm{outer} &= O\!D_\textrm{stress}/2 = \textrm{the outer radius}
\end{aligned}$$

## Cross-References
- [[Lineresults.md|Line results]] -- parent page; cross section position
- [[Lineresults,Endloads.md|Line results: End loads]] -- end stress results
- [[Linetheory,Pipestresscalculation.md|Line theory: Pipe stress calculation]] -- stress terminology and theory
- [[Linetheory,Pipestressmatrix.md|Line theory: Pipe stress matrix]] -- stress matrix components, hoop stress, axial stress
- [[Linetheory,Linepressureeffects.md|Line theory: Line pressure effects]] -- stress diameters note, pressure effects
- [[Linetheory,Calculationstage1tensionforces.md|Line theory: Calculation stage 1 tension forces]] -- total mean axial strain
- [[Linetypes,Stressdata.md|Line type: Stress data]] -- stress loading factors, stress diameters
- [[Linetypes,Structuredata.md|Line type: Structure data]] -- axial stiffness, Young's modulus, Poisson ratio, additional bending stiffness
- [[Linetypes,Data.md|Line type: Data]] -- line type category (homogeneous pipe)
- [[Linetypes,Geometry,massexpansiondata.md|Line type: Geometry and mass expansion data]] -- outer and inner diameters
- [[Modellingnonlinearhomogeneouspipes.md|Modelling nonlinear homogeneous pipes]] -- stress-strain relationship
- [[Linedata.md|Line data]] -- include torsion
- [[Coordinatesystems.md|Coordinate systems]] -- global Z-level
