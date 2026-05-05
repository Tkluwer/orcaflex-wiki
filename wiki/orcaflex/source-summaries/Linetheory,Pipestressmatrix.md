---
title: "Line theory: Pipe stress matrix"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Pipestressmatrix.htm"
toc_path: "Theory|Line theory"
source_hash: "bfc0781be2f2c5526bb090bb3764d944a1d7ff7f.html"
topics: ["line theory", "pipe stress", "stress matrix", "hoop stress", "axial stress", "shear stress", "Lamé's equation", "nonlinear stress-strain"]
entities_referenced: ["Line", "Line Type", "Homogeneous Pipe"]
concepts_referenced: ["stress matrix", "radial stress", "hoop stress", "axial stress", "shear stress", "Lamé's equation", "thick-walled cylinder", "nonlinear stress-strain", "stress loading factors", "wall tension", "bend moment", "shear force", "torque"]
related_pages: ["Linetheory,Overview.md", "Linetheory,Pipestresscalculation.md", "Lineresults,Stressstrain.md"]
last_ingested: "2026-05-05"
---
# Line theory: Pipe stress matrix

## Summary
This page presents the full $3{\times}3$ symmetric stress matrix calculated by OrcaFlex at any point within a pipe cross section. It derives the diagonal terms (radial, hoop, and axial stresses) using Lamé's equation for thick-walled cylinders and the applied loads, and gives the off-diagonal shear stress terms. Both linear and nonlinear stress-strain cases are covered for axial stress. The page references Sparks (1980, 1984) as useful external references.

## Key Content

The pipe stress matrix at [[Linetheory,Pipestresscalculation.md#Figure|point $\vec{p}$]] can be written as

$$\begin{bmatrix}
    \sigma_\textrm{RR} & \sigma_\textrm{RC} & \sigma_\textrm{RZ} \\
    \sigma_\textrm{RC} & \sigma_\textrm{CC} & \sigma_\textrm{CZ} \\
    \sigma_\textrm{RZ} & \sigma_\textrm{CZ} & \sigma_\textrm{ZZ}
\end{bmatrix}$$

These stress components are calculated as follows. For terminology see [[Linetheory,Pipestresscalculation.md#Terminology|pipe stress calculation]].

> **Note:** If homogeneous pipe additional bending stiffness is in use, then while the stress loading factors used below must each have their default value of 1, the input loads to these calculations of stress will have been automatically scaled to represent the load share between the original bending stiffness and the additional stiffness.

### Diagonal terms

The three diagonal entries of the stress matrix, $\sigma_\textrm{RR}$, $\sigma_\textrm{CC}$ and $\sigma_\textrm{ZZ}$, are the radial, circumferential (or hoop) and axial (or longitudinal) stresses, respectively.

#### Radial and hoop stresses

$\sigma_\textrm{RR}$ and $\sigma_\textrm{CC}$ are due to the internal and external pressure. They are calculated using Lamé's equation for a thick-walled cylinder whose internal and external diameters are $I\!D_\textrm{stress}$ and $O\!D_\textrm{stress}$, as specified on the line types form. This gives

\begin{align}
    \sigma_\textrm{RR} &= \text{ radial stress } = a - \frac{b}{r_\textrm{wall}^2} \\
    \sigma_\textrm{CC} &= \text{ hoop stress } = a + \frac{b}{r_\textrm{wall}^2}
\end{align}

where

\begin{equation}
    r_\textrm{wall} =
    \begin{cases}
        0.5\ I\!D_\textrm{stress} & \text{ for } r \lt 0.5\ I\!D_\textrm{stress} \\
        0.5\ O\!D_\textrm{stress} & \text{ for } r \gt 0.5\ O\!D_\textrm{stress} \\
        r        & \text{ otherwise } \\
    \end{cases}
\end{equation}

and where a and b satisfy

\begin{align}
    a - \frac{b}{(0.5\ I\!D_\textrm{stress})^2} &= -p_\mathrm{i} \\
    a - \frac{b}{(0.5\ O\!D_\textrm{stress})^2} &= -p_\mathrm{o}
\end{align}

> **Notes:**
> - $I\!D_\textrm{stress}$ and $O\!D_\textrm{stress}$ are by default equal to the geometric ID and OD on the line type form. They can, however, be set to different values, in which case the above calculation assumes that the material between ID and $I\!D_\textrm{stress}$, and between $O\!D_\textrm{stress}$ and OD, is transparent to pressure. That is, the internal pressure applies right through to the $I\!D_\textrm{stress}$ and the external pressure applies right through to $O\!D_\textrm{stress}$.
> - If $I\!D_\textrm{stress}$ is zero, then OrcaFlex assumes that external pressure applies throughout the structure -- i.e. that $\sigma_\textrm{RR} = \sigma_\textrm{CC} = -p_\mathrm{o}$.

#### Axial stress (linear stress-strain)

The axial stress $\sigma_\textrm{ZZ}$ is given by

\begin{equation}
    \sigma_\textrm{ZZ} = \text{direct tensile stress} + \text{bending stress}
\end{equation}

The direct tensile stress is the contribution due to wall tension; the bending stress is the contribution due to bend moment. The wall tension is assumed to be uniformly distributed across the stress area, so its contribution is  $T_\mathrm{w}/a_\textrm{stress}$, while the contribution due to bend moment varies across the cross section and is given by $C_2 r (m_\mathrm{x}\sin\theta - m_\mathrm{y}\cos\theta) / I_\mathrm{xy}$ where $C_2$ is the bending stress loading factor.

The axial stress in the linear case is therefore

\begin{equation}
    \sigma_\textrm{ZZ} = \frac{T_\mathrm{w}}{a_\textrm{stress}} + \frac{C_2 r}{I_\mathrm{xy}} (m_\mathrm{x}\sin\theta - m_\mathrm{y}\cos\theta)
\end{equation}

#### Axial stress (nonlinear stress-strain)

For a homogeneous pipe with nonlinear stress-strain, the nonlinearity means that $\sigma_\textrm{ZZ}$ cannot be split into tensile and bending components. Instead, it is calculated directly from the supplied stress-strain relationship

\begin{equation}
    \sigma_\textrm{ZZ} = \sigma(\epsilon_\textrm{ZZ})
\end{equation}

where $\epsilon_\textrm{ZZ}$ is the axial strain given by

\begin{equation}
    \epsilon_\textrm{ZZ} = \epsilon_t + r(c_\mathrm{x}\sin\theta + c_\mathrm{y}\cos\theta)
\end{equation}

and $\epsilon_t$ is the direct tensile strain.

### Off-diagonal terms

The six off-diagonal terms are the shear stresses, but there are in fact only three independent terms since the matrix is symmetric. They are given by

\begin{align}
    \sigma_\textrm{RC} &= 0 \\
    \sigma_\textrm{RZ} & = \frac{C_3}{a_\textrm{stress}} (s_\mathrm{x}\cos\theta + s_\mathrm{y}\sin\theta)  \label{srz} \\
    \sigma_\textrm{CZ} & = C_4\frac{\tau r}{I_\mathrm{z}} + \frac{C_3}{a_\textrm{stress}} (s_\mathrm{y}\cos\theta - s_\mathrm{x}\sin\theta) \label{scz}
\end{align}

where $C_3$ and $C_4$ are the shear and torsional stress loading factors.

The contribution $C_4\frac{\tau r}{I_\mathrm{z}}$ in equation (\ref{scz}) is the shear stress contribution due to torque. If torsion is not [[Linedata.md#IncludeTorsion|included]] in the model, then it is zero. The remaining $C_3$ contribution in (\ref{scz}), and that in (\ref{srz}), is due to the shear force, which is assumed to be uniformly distributed across the stress area.

Finally, for two useful references on this subject, see Sparks (1980) and Sparks (1984) (not yet ingested: `Referencesandlinks.htm`).

## Cross-References

**Pages existing in the wiki:**
- [[Linetheory,Overview.md|Line theory overview]] -- parent theory section
- [[Linetheory,Pipestresscalculation.md|Pipe stress calculation]] -- the load definitions and terminology used here
- [[Lineresults,Stressstrain.md|Line results: Stress/Strain]] -- stress results derived from this matrix
- [[Linedata.md|Line data]] -- torsion inclusion setting

**Pages not yet ingested (original URLs noted):**
- `Linetypes,Stressdata.htm` -- stress diameters and stress loading factors on line types form
- `Linetypes,Structuredata.htm` -- homogeneous pipe additional bending stiffness and Young's modulus
- `Linetypes,Geometry,massexpansiondata.htm` -- line type geometric diameters
- `Modellingnonlinearhomogeneouspipes.htm` -- stress-strain relationship for nonlinear case
- `Referencesandlinks.htm` -- Sparks (1980) and Sparks (1984) references
