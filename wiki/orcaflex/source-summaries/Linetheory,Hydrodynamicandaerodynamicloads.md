---
title: "Line theory: Hydrodynamic and aerodynamic loads"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Hydrodynamicandaerodynamicloads.htm"
toc_path: "Theory|Line theory"
source_hash: "d9f4ec2d8374b1b983f05eb8b8a5ca368fa79c6a.html"
topics: ["theory", "line", "hydrodynamics", "drag", "lift", "added-mass", "slamming", "morison"]
entities_referenced: ["Line"]
concepts_referenced: ["morison-equation", "cross-flow-drag", "added-mass", "lift-force", "slamming", "variable-data", "reynolds-number"]
related_pages: ["orcflex/source-summaries/Morison'sequation.md", "orcflex/source-summaries/Slammingtheory.md", "orcflex/source-summaries/Linetheory,Interactionwiththeseasurface.md", "orcflex/source-summaries/Variabledata.md"]
last_ingested: "2026-05-05"
---
# Line theory: Hydrodynamic and aerodynamic loads

## Summary
Comprehensive description of hydrodynamic and aerodynamic forces on lines: drag (3 formulations), lift, added mass (constant and variable with depth/height), and slamming. Covers cross-flow drag using three formulations (standard, Pode, Eames), variable drag/lift coefficients with Reynolds number and height above seabed, constant and variable added mass models, and slam force integration with the line half-segment model.

## Key Content

### Drag

Hydrodynamic and aerodynamic drag forces follow the drag term in Morison's equation. The same drag formulation is used for both.

> **Note:** Aerodynamic drag is only included if the include wind loads on lines option is enabled in environment data.

#### Cross-flow principle
Fluid velocity relative to the line $\vec{v}_\mathrm{r}$ is split into normal ($\vec{v}_\mathrm{n}$) and axial ($\vec{v}_\mathrm{z}$) components. Normal drag uses projected area $d_\mathrm{n} l$, axial drag uses skin surface area $\pi d_\mathrm{a} l$.

**Notation:**
- $\rho=$ fluid density
- $p=$ proportion wet (hydrodynamics) or proportion dry (aerodynamics)
- $\vec{f}_\mathrm{D} = (f_\mathrm{Dx},f_\mathrm{Dy},f_\mathrm{Dz})$ in local coordinates

#### Standard formulation
\begin{align}
f_\mathrm{Dx} &= \tfrac12\ p\ \rho\ d_\mathrm{n} l\ C_\mathrm{Dx} v_\mathrm{x} \lvert\vec{v}_\mathrm{n}\rvert \\
f_\mathrm{Dy} &= \tfrac12\ p\ \rho\ d_\mathrm{n} l\ C_\mathrm{Dy} v_\mathrm{y} \lvert\vec{v}_\mathrm{n}\rvert \\
f_\mathrm{Dz} &= \tfrac12\ p\ \rho\ \pi\ d_\mathrm{a} l\ C_\mathrm{Dz} v_\mathrm{z} \lvert v_\mathrm{z}\rvert
\end{align}

The most commonly-used formulation. Promoted by Richtmyer, Reber and Wilson.

#### Pode formulation
\begin{align}
f_\mathrm{Dx} &= \tfrac12\ p\ \rho\ d_\mathrm{n} l\ C_\mathrm{Dx} v_\mathrm{x} \lvert\vec{v}_\mathrm{n}\rvert \\
f_\mathrm{Dy} &= \tfrac12\ p\ \rho\ d_\mathrm{n} l\ C_\mathrm{Dy} v_\mathrm{y} \lvert\vec{v}_\mathrm{n}\rvert \\
f_\mathrm{Dz} &= \pm\tfrac12\ p\ \rho\ \pi\ d_\mathrm{a} l\ C_\mathrm{Dz} \lvert \vec{v}\rvert^2
\end{align}

Preferred for systems with near-tangential flow. Sign of $f_\mathrm{Dz}$ matches the axial component of relative flow vector.

> **Warning:** The Pode formula is discontinuous at $\phi{=}90\degree$ (axial flow component zero). OrcaFlex sets $f_\mathrm{Dz}$ to zero in this case.

#### Eames formulation for bare cables
\begin{align}
f_\mathrm{Dx} &= \tfrac12\ p\ \rho\ d_\mathrm{n} l\ C_\mathrm{Dx} v_\mathrm{x} \lvert\vec{v}_\mathrm{n}\rvert
  + \tfrac12\ p\ \rho\ \pi\ d_\mathrm{a} l\ C_\mathrm{Dz} v_\mathrm{x}(\lvert\vec{v}\rvert-\lvert \vec{v}_\mathrm{n}\rvert) \\
f_\mathrm{Dy} &= \tfrac12\ p\ \rho\ d_\mathrm{n} l\ C_\mathrm{Dy} v_\mathrm{y} \lvert\vec{v}_\mathrm{n}\rvert
  + \tfrac12\ p\ \rho\ \pi\ d_\mathrm{a} l\ C_\mathrm{Dz} v_\mathrm{y}(\lvert\vec{v}\rvert-\lvert \vec{v}_\mathrm{n}\rvert) \\
f_\mathrm{Dz} &= \tfrac12\ p\ \rho\ \pi\ d_\mathrm{a} l\ C_\mathrm{Dz} v_\mathrm{z} \lvert\vec{v}\rvert
\end{align}

#### Drag force variation with incidence angle
For axially symmetric lines ($C_\mathrm{Dx}=C_\mathrm{Dy}=C_\mathrm{Dn}$), with $\phi$ as incidence angle, $R = \frac12\ p\ \rho\ d\ l\ C_\mathrm{Dn} \lvert\vec{v}\rvert^2$, $\mu = \pi\ C_\mathrm{Dz} / C_\mathrm{Dn}$:

| | Normal $|\vec{f}_\mathrm{Dn}|$ | Axial $|\vec{f}_\mathrm{Dz}|$ |
|---|---|---|
| Standard | $R\ {\sin^2}\phi$ | $R\ \mu\ {\cos^2}\phi$ |
| Pode | $R\ {\sin^2}\phi$ | $R\ \mu$ |
| Eames | $R[(1-\mu)\ {\sin^2}\phi + \mu\sin\phi]$ | $R\ \mu \cos\phi$ |

#### Drag coefficient variation with Reynolds number and height above seabed
Normal drag coefficients may vary with Reynolds number ($C_\mathrm{D}(\mathrm{Re})$) and/or height above seabed $z_\mathrm{b}$. For height variation:
$$C_\mathrm{D} = \lambda C_\mathrm{D_2} + (1-\lambda) C_\mathrm{D_1}$$

Where $C_\mathrm{D_1}$ is seabed drag coefficient, $C_\mathrm{D_2}$ is away-from-seabed drag coefficient, $\lambda$ is the drag variation factor (function of $z_\mathrm{b}/d_\mathrm{n}$). $\lambda(0)=0$, $\lambda(\text{large})=1$.

### Lift

Hydrodynamic lift force:
\begin{equation}
\vec{f}_\mathrm{L} = p\ \lvert\vec{u}_\mathrm{n}{\times}\vec{u}_\mathrm{z}\rvert\ \frac12\rho\ d_\mathrm{n} l\ C_\mathrm{L}\ \lvert v_\mathrm{t}\rvert^2 \vec{u}_\mathrm{L}
\end{equation}

The scaling factor $\lvert\vec{u}_\mathrm{n}{\times}\vec{u}_\mathrm{z}\rvert = \cos\theta$ (where $\theta$ is line axis angle to seabed plane) scales down lift as the line becomes inclined. Equivalent to lift per unit projected length rather than per unit arc length.

Lift coefficient can vary with Reynolds number or height above seabed:
$$C_\mathrm{L} = \alpha\ C_\mathrm{L_1}$$

Where $C_\mathrm{L_1}$ is seabed lift coefficient, $\alpha$ is lift decay factor (function of $z_\mathrm{b}/d_\mathrm{n}$, $\alpha(0)=1$, $\alpha(\text{large})=0$).

### Added mass

#### Constant added mass coefficient
\begin{equation}
\vec{f}_\mathrm{A} = C_\mathrm{m}\Delta\ \vec{a}_\mathrm{f} - C_\mathrm{a}\Delta\ \vec{a}_\mathrm{L}
\end{equation}

Where $\Delta$ is reference mass (displaced fluid mass), $C_\mathrm{m}$ is added inertia coefficient, $C_\mathrm{a}$ is constant added mass coefficient. When $C_\mathrm{m}{=}\sim$, the form $(1{+}C_\mathrm{a})\Delta\ \vec{a}_\mathrm{f}$ is used (Froude-Krylov + added mass force).

#### Variable added mass coefficient (close to surface)
Based on normalised submergence $h/s$ (as used for slamming). Reference mass $M$ is the fully-submerged displacement. For $C_\mathrm{mx}{\neq}\sim$:
$$f_\mathrm{Ax} = C_\mathrm{mx}\Delta\ a_\mathrm{fx} - C_\mathrm{ax}\!(h/s)\ M\ a_\mathrm{Lx}$$

For $C_\mathrm{mx}{=}\sim$:
$$f_\mathrm{Ax} = \left(\Delta + C_\mathrm{ax}\!(h/s)\ M\right) a_\mathrm{fx} - C_\mathrm{ax}\!(h/s)\ M\ a_\mathrm{Lx}$$

> **Note:** Data must cover at least two values of $h/s$, with minimum $h/s=-1$ (cylinder entering water) having $C_\mathrm{a}=0$. Data is truncated at both ends.

#### Variable added mass coefficient (close to seabed)
Uses height above seabed normalised by outer diameter $z_\mathrm{b}/OD$. Reference mass is instantaneous displaced mass $\Delta$.

For $C_\mathrm{mx}{\neq}\sim$:
$$f_\mathrm{Ax} = C_\mathrm{mx}\Delta\ a_\mathrm{fx} - C_\mathrm{ax}\!(z_\mathrm{b}/OD)\ \Delta\ a_\mathrm{Lx}$$

> **Note:** Data must cover at least two values of $z_\mathrm{b}/OD$, with no negative values allowed. Data is truncated at both ends.

### Fluid flow
If mass flow rate is non-zero, centrifugal and Coriolis effects are included. Pressure effects of flow rate are **not** included.

### Slamming
Slam loads follow the slamming on circular cylinders model. Calculated for both water entry and exit. Uses line half-segments (same as variable added mass). Slam force per half-segment is added to the associated node load.

Relative velocity $v_\mathrm{n}$ is measured at the node associated with the cylinder. Slam force on each half-segment is applied at the associated line node.

## Cross-References
- [[Morison'sequation.md|Morison's equation]] — foundational equation
- [[Slammingtheory.md|Slamming theory]] — slam force model
- [[Linetheory,Interactionwiththeseasurface.md|Interaction with sea surface]] — proportion wet/dry
- [[Variabledata.md|Variable data]] — variable coefficient specification
- [[Linetypes,Dragliftdata.md|Line types: Drag/lift data]] — drag/lift diameters and coefficients
- [[Environment,Winddata.md|Environment: Wind data]] — wind loads inclusion
