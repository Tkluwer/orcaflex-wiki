---
title: "Line theory: Treatment of compression"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Treatmentofcompression.htm"
toc_path: "Theory|Line theory"
source_hash: "de07288fa43466752790aba5e34002dc9e868b64.html"
topics: ["line theory", "compression", "Euler strut", "Euler load", "bending stiffness", "segmentation"]
entities_referenced: ["Line", "Line Type"]
concepts_referenced: ["compression", "effective tension", "Euler strut", "Euler load", "bending stiffness", "segmentation", "lateral deformation"]
related_pages: ["Linetheory,Overview.md"]
last_ingested: "2026-05-05"
---
# Line theory: Treatment of compression

## Summary
This page explains how OrcaFlex handles compressive loads on line segments when the effective tension becomes negative. Two modes are available depending on the "compression is limited" setting on the line types form. The page describes the Euler strut model used when compression is limited, the significance of the segment Euler load for assessing result reliability, and practical guidance on when to re-run with shorter segments.

## Key Content

A segment is said to experience compression if the *effective* tension is negative. OrcaFlex has two modes for handling this, depending on the setting of the compression is limited data item on the line types form.

### Compression is limited: No

The segment is treated as a strut which can support unlimited elastic compression. This is the preferred model if the bend stiffness is significant.

### Compression is limited: Yes

The segment is treated as an elastic Euler strut; the compression is limited to the segment Euler load value for the segment $\pi^2 EI / l_0^2$, where $EI$ is the bending stiffness of the segment and $l_0$ the unstretched length. This correctly models a chain or very flexible rope, which can support little or no compression. In the case of a chain, the bending stiffness is set to zero, and the segment Euler load limit is also zero.

The segment Euler load provides a check on the ability of the model to represent compressive loads and the deformations which result. Compression causes the line to deform laterally, the deformation being controlled by bending. Given adequate segmentation, OrcaFlex will correctly represent this deformation. If compression exceeds the segment Euler load of an individual segment, this indicates that the wavelength of deformation is shorter than can be represented by the chosen segmentation and the results may be unreliable. The model should be re-run with shorter segments in the affected area. The segment Euler load is shown on effective tension range graphs and infringement warnings are given on the results form and in the statistics tables.

For more details see the page on modelling compression in flexibles (not yet ingested: `Modellingcompressioninflexibles.htm`).

## Cross-References

**Pages existing in the wiki:**
- [[Linetheory,Overview.md|Line theory overview]] -- parent theory section

**Pages not yet ingested (original URLs noted):**
- `Linetypes,Limitsdata.htm` -- compression is limited setting on line types form
- `Modellingcompressioninflexibles.htm` -- detailed guidance on modelling compression in flexibles
