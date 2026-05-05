---
title: "Line theory: Line end conditions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Lineendconditions.htm"
toc_path: "Theory|Line theory"
source_hash: "52cc15a9608a4772c518724910aba35017e86c9f.html"
topics: ["line theory", "end conditions", "ball-joint", "rotational stiffness", "end force"]
entities_referenced: ["Line"]
concepts_referenced: ["end conditions", "ball-joint", "rotational stiffness", "no-moment direction", "end force", "Ez angle", "bend stiffeners", "curvature", "bending moment"]
related_pages: ["Linetheory,Overview.md", "Linedata,Endconnections.md", "Lineresults,Endloads.md"]
last_ingested: "2026-05-05"
---
# Line theory: Line end conditions

## Summary
This page describes how OrcaFlex models the connections at line ends. Except for free ends, all connections are modelled as isotropic ball-joints with a rotational stiffness and a preferred no-moment direction. The page explains how rotational stiffness affects curvature and bending moment calculations, and how end force and Ez angle results are used for end fitting design such as bend stiffeners.

## Key Content

Except for free ends, the connection at the line end is modelled as an isotropic *ball-joint* with a rotational stiffness and a preferred [[Linedata,Endconnections.md#NoMomentDirection|no-moment direction]]. A rotational stiffness value of zero represents a freely rotating end; a value of infinity, a clamped end.

The inclusion of end stiffness allows OrcaFlex to calculate the curvature and bending moment at the termination. If the curvature is large, the calculated value will be accurate only if sufficiently short segments have been used to model the line near its end.

OrcaFlex reports results for [[Lineresults,Endloads.md#LineEndLoadsOtherComponents|end force and end force Ez angle]]. These are, respectively, the magnitude of the end force and the magnitude of the angle between the end force vector and the [[Linedata,Endconnections.md#NoMomentDirection|no-moment direction]]. These end force and angle values provide a basis for the design of end fittings such as bend stiffeners.

## Cross-References

**Pages existing in the wiki:**
- [[Linetheory,Overview.md|Line theory overview]] -- parent theory section
- [[Linedata,Endconnections.md|Line data: End connections]] -- end connection settings including free ends and no-moment direction
- [[Lineresults,Endloads.md|Line results: End loads]] -- end force and Ez angle results

**Pages not yet ingested (original URLs noted):**
- `Modellingbendrestrictors.htm` -- bend stiffener design information, referenced via anchor `#BendStiffenerDesign`
