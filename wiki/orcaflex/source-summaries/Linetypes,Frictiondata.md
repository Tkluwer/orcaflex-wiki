---
title: "Line types: Friction data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetypes,Frictiondata.htm"
toc_path: "Modelling, data and results|Lines|Line types"
source_hash: "pages/3c8ecd58f5330cc0d872ec8bdb844c87365bd0d8.html"
topics: [line types, friction coefficients, seabed friction, Coulomb friction, axial friction, lateral friction, chain friction, wire rope friction]
entities_referenced: [LineType]
concepts_referenced: [Coulomb friction, seabed friction, axial friction coefficient, lateral friction coefficient, starting friction, sliding friction, friction interpolation]
related_pages: ["Linetypes,Data.md", "Linetypes,Contactdata.md"]
last_ingested: "2026-05-05"
---
# Line types: Friction data

## Summary
This page describes the seabed friction coefficients defined for line types in OrcaFlex. OrcaFlex applies Coulomb friction between the line and the seabed, with separate coefficients for lateral and axial motion. The axial friction coefficient may be set to '~' to use the lateral value for all directions. The page includes a table of typical friction coefficient values from Taylor and Valent (1984) for both chain and wire rope on different seabed types, distinguishing between starting and sliding friction.

## Key Content

### Seabed friction coefficients

OrcaFlex applies Coulomb friction between the line and the seabed. The friction force applied never exceeds $\mu R$, where $\mu$ is the friction coefficient and $R$ the seabed reaction force.

Lines lying on the seabed often move axially more readily than they move laterally. This is represented by having different friction coefficients for motion in the lateral and axial directions. For intermediate directions, OrcaFlex interpolates between these two values. The axial friction coefficient may be set to '~', meaning that the lateral friction coefficient is used for all directions of motion.

> **Note:** These friction coefficients apply to seabed contact only. The friction coefficient for contact with elastic solids is specified on the friction coefficients data form.

### Typical values

Published data are sparse. Some information is given in Puech (1984) and Taylor and Valent (1984), both of which distinguish between *starting* friction and *sliding* friction: starting friction is greater, to represent the "breakout" force. OrcaFlex does not, however, support this distinction. Instead, in most cases, the sliding friction coefficient should be used; this will usually be conservative. The context of both of these references is the contribution of chains and cables to anchor holding power, so we assume the friction values given are axial. Transverse values will be greater, perhaps by 50% to 100%.

The values given below are recommendations from Taylor and Valent.

| Line type | Seabed type | Starting friction coefficient | Sliding friction coefficient |
|-----------|-------------|-------------------------------|------------------------------|
| Chain | Sand | 0.98 | 0.74 |
|  | Mud with sand | 0.92 | 0.69 |
|  | Mud/clay | 0.90 | 0.56 |
| Wire rope | Sand | 0.98 | 0.25 |
|  | Mud with sand | 0.69 | 0.23 |
|  | Mud/clay | 0.45 | 0.18 |

## Cross-References
- Coulomb friction theory: references `Frictiontheory.htm`
- Friction coefficients data form (elastic solids): references `Frictioncoefficientsdata.htm`
- References (Puech, Taylor and Valent): references `Referencesandlinks.htm`
- Line types data form: references [[Linetypes,Data.md]]
- Contact data: references [[Linetypes,Contactdata.md]]
