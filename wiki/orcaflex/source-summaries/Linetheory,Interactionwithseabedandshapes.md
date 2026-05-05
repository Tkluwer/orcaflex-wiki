---
title: "Line theory: Interaction with seabed and shapes"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Interactionwithseabedandshapes.htm"
toc_path: "Theory|Line theory"
source_hash: "9bb0d122ef1cc7902d18e72096ade0f1e10683bf.html"
topics: ["theory", "line", "seabed", "shapes", "contact", "penetration", "friction"]
entities_referenced: ["Line"]
concepts_referenced: ["seabed-contact", "shape-contact", "penetration-force", "friction"]
related_pages: ["orcflex/source-summaries/Seabedtheory.md", "orcflex/source-summaries/Shapetheory.md", "orcflex/source-summaries/Frictiontheory.md"]
last_ingested: "2026-05-05"
---
# Line theory: Interaction with seabed and shapes

## Summary
Describes how line nodes experience reaction forces from the seabed and elastic solids (shapes) through contact at the outer edge of the line (outer contact diameter). Covers penetration reaction forces, damping forces, and friction forces.

## Key Content

### Penetration reaction force
Nodes experience reaction forces from the seabed and any elastic solids when contact occurs at the outer contact diameter:

\begin{equation}
\vec{f}_\mathrm{R} = r(d)\ a\ \vec{n}
\end{equation}

Where:
- $d=$ depth of penetration (allowing for outer contact diameter)
- $r(d)=$ reaction force per unit contact area at penetration $d$
- $a=$ contact area = outer contact diameter × length of line represented by the node
- $\vec{n}=$ unit vector in the reaction force direction (for seabed or shapes)

### Damping during explicit integration
If explicit integration is used for dynamic analysis, nodes may also experience a damping force. See [[Seabedtheory.md|seabed theory]] and [[Shapetheory.md|shape theory]] for full details.

### Friction forces
When contact occurs, frictional forces are modelled using:
- Seabed friction coefficient (from line type friction data)
- Friction coefficient data

Following the friction theory model described in [[Frictiontheory.md|friction theory]].

## Cross-References
- [[Seabedtheory.md|Seabed theory]] — seabed stiffness and damping
- [[Shapetheory.md|Shape theory]] — elastic solid penetration model and damping
- [[Frictiontheory.md|Friction theory]] — friction force model
- [[Linetypes,Contactdata.md|Line types: Contact data]] — outer contact diameter
- [[Linetypes,Frictiondata.md|Line types: Friction data]] — seabed friction coefficients
