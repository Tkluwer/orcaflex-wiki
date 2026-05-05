---
title: "Line types: Contact data"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetypes,Contactdata.htm"
toc_path: "Modelling, data and results|Lines|Line types"
source_hash: "pages/f3c7e70d75b1d7a1de73466a98eadfd38aa7c19e.html"
topics: [contact data, line types, outer contact diameter, inner contact diameter, clash stiffness, clash damping, line contact, seabed contact]
entities_referenced: [LineType, Line]
concepts_referenced: [contact-diameter, clashing, line-contact, seabed-contact, elastic-solids, shaded-graphics, explicit-integration]
related_pages: ["Linetypes,Data.md", "Linetypes,Geometry,massexpansiondata.md", "Linetypes,Coatingsliningsdata.md"]
last_ingested: "2026-05-05"
---
# Line types: Contact data

## Summary
This page documents the contact-related data on the line type data form: outer contact diameter, inner contact diameter, clash stiffness, and clash damping. The outer contact diameter governs contact with the seabed, elastic solids, and line-to-line clashing, defaulting to the outer diameter when set to `~`. The inner contact diameter describes the bore for inside/around line contact models, defaulting to the inner diameter. Clash stiffness and damping control the clashing algorithm, with damping only active under explicit integration.

## Key Content

### Outer contact diameter

Contact between lines and the seabed, elastic solids or clashing with other lines takes full account of the diameter of the line: this value gives the diameter to be used in these contact calculations. If the value is '~', then the value given for the line outer diameter is used.

Contact diameter is also used in the calculation of line contact clearance results and as the drawing diameter for shaded graphics views.

| | |
|---|---|
| **Note:** | For contact between lines and the seabed or elastic solids, contact is modelled between a node and the contact surface. For a node at a line section boundary, we choose the contact diameter to be the *larger* of the contact diameters of the line types either side of the node. For line-to-line contact, the contact is between pairs of segments: since each segment has a single well-defined line type, there is no ambiguity over contact diameter. |

### Inner contact diameter

The inside or around types of line contact both represent the placement of one line *within* another. For this contact model, an inner contact diameter is therefore required to describe the bore of the outermost line in the contact relationship. If the value is '~', then the value given for the line inner diameter is used.

At a line section boundary, for a node of the penetrating line in a line contact relationship, we choose the inner contact diameter to be the smaller of the contact diameters of the line types either side of the node.

| | |
|---|---|
| **Note:** | Although the contact diameters cannot be directly specified for homogeneous pipe category line types, both the inner and outer contact diameter presented for these line types will account for any coatings or linings applied to the homogeneous pipe line type. |

### Clash stiffness and clash damping

The stiffness and damping values used by the clashing algorithm. Damping is only included when using the explicit integration scheme.

## Cross-References
- [[Linetypes,Data.md|Line types: Data]] -- parent line types data form and line type categories
- [[Linetypes,Geometry,massexpansiondata.md|Line types: Geometry, mass & expansion data]] -- outer and inner diameter defaults
- [[Linetypes,Coatingsliningsdata.md|Line types: Coatings & linings data]] -- coatings/linings effect on contact diameters
- Environment, seabed data: references `Environment,Seabeddata.htm`
- Elastic solids (shapes): references `Shapes.htm`
- Line clashing theory: references `Linetheory,Clashing.htm`
- Line contact modelling: references `Linecontact,Modelling.htm`
- Line contact data (penetrating and splined lines): references `Linecontact,Data.htm`
- Shaded graphics views (3D views): references `3Dviews.htm`
- Line results, contact clearance: references `Lineresults,Contact.htm`
- Explicit integration (general data, dynamics): references `Generaldata,Dynamics.htm`
