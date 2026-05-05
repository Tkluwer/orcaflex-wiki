---
title: "Chain: Axial and bending stiffness"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Chain,Axialandbendingstiffness.htm"
toc_path: "Modelling, data and results|Lines|Chain"
source_hash: "pages/76cb4ae362521e799cf3dfe639395aefb3646862.html"
topics: [chain, axial stiffness, bending stiffness, compression limited, Young's modulus, studlink, studless, cross sectional area]
entities_referenced: [Chain, LineType]
concepts_referenced: [axial stiffness, bending stiffness, compression is limited, cross sectional area, Young's modulus]
related_pages: ["Chain.md", "Chain,Mechanicalproperties.md", "Linetypewizard.md"]
last_ingested: "2026-05-05"
---
# Chain: Axial and bending stiffness

## Summary
This page describes how the line type wizard sets up the axial stiffness, bending stiffness, and compression-is-limited setting for chain in OrcaFlex. The axial stiffness is derived from the Young's modulus (obtained from catalogue data for both studless and studlink chains) combined with the cross-sectional area of two bars. Bending stiffness is set to zero for all chains, and compression is limited -- consistent with the zero bending stiffness.

## Key Content

### Axial Stiffness

We have values for the Young's modulus, for both studlink and studless chains, from catalogue data (see [[Chain,Mechanicalproperties.md]]). Taking $A$ to be the combined cross sectional area of two bars, that is

\begin{equation}
    A = 2 (\pi\,d^2/4) \text{ m$^2$}
\end{equation}

we obtain, for the axial stiffness:

\begin{equation}
    EA =
        \begin{cases}
            0.854{\times}10^8 d^2 \text{ kN} & \text{(studless)} \\
            1.010{\times}10^8 d^2 \text{ kN} & \text{(studlink)}
        \end{cases}
\end{equation}

### Bending Stiffness

For both studlink and studless chains the bending stiffness is set to zero.

### Compression is Limited

Consistent with a zero value for bend stiffness, compression is limited for chains.

## Cross-References
- Line type wizard: references [[Linetypewizard.md|line type wizard]]
- Axial stiffness on line types form: references `Linetypes,Structuredata.htm#LineTypeAxialStiffness`
- Compression is limited on line types form: references `Linetypes,Limitsdata.htm#LineTypeLimitCompression`
- Chain mechanical properties (Young's modulus source): references [[Chain,Mechanicalproperties.md]]
