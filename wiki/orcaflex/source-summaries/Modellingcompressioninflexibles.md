---
title: "Modelling compression in flexibles"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingcompressioninflexibles.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "3c82590b837a80f05cdaca5e0212a825a7bc0aac.html"
topics: [modelling, compression, buckling, euler-load, discretisation, convergence, lines, flexible]
entities_referenced: ["Line"]
concepts_referenced: ["compression", "euler-buckling", "segmentation", "segment-euler-load", "bend-stiffness", "discretisation"]
related_pages: ["Linetheory,Structuralmodeldetails.md", "Linetheory,Treatmentofcompression.md"]
last_ingested: "2026-05-05"
---
# Modelling compression in flexibles

## Summary
This page explains how OrcaFlex models compression in flexible lines, starting from Euler buckling theory and connecting it to the practical issue of model discretisation. It introduces the concept of segment Euler load as a diagnostic tool and provides practical guidance on when to accept or address Euler load infringements during simulations.

## Key Content

### Euler Buckling Theory
When a flexible line experiences compression, it responds by deflecting transversely; the magnitude of the deflection is controlled by bend stiffness. Under static conditions, the behaviour of an initially straight section of line under pure axial loading is described by classic Euler buckling theory. The Euler load is the maximum compressive load which a particular length of line can withstand before transverse deflection occurs. It is a function of the length of the straight section, the bend stiffness, and the end conditions.

For a simple stick of length $l$, bend stiffness $EI$, with pin joints at each end, the Euler load is $\pi^2 EI / l^2$.

**Important:** The Euler load is derived from a stability analysis: it tells us the value of axial load at which transverse deflection will occur, but nothing about the post-buckling behaviour.

### Dynamic Loading and Discretisation
Under dynamic loading conditions, transverse deflection is resisted by a combination of inertia and bending. OrcaFlex is fully capable of modelling this behaviour provided the discretisation of the model is sufficient -- i.e., provided the segments are short enough to model the deflected shape properly. Equivalently: **the compressive load in any segment of the line should never exceed the Euler load for the segment.**

#### Why These Statements Are Equivalent
OrcaFlex models the line as a series of rigid sticks connected by rotational springs at the joints. Under compression, the line deflects: the sticks remain straight and the joints rotate. Provided the wavelength of the deflection is longer than the length of individual sticks, the rigid stick model can approximate it; shorter sticks give a better approximation.

If the compressive load reaches the Euler load for an individual stick, then the real line which the stick represents will start to deform at a shorter wavelength, and deflections within the stick length become significant. The stick model is no longer adequate. By replacing each long stick by several short ones, the Euler load for each stick can be made greater than the applied compressive load.

### Segment Euler Load as a Diagnostic
OrcaFlex compares the compressive load in each segment against the Euler load for that segment automatically and reports any infringements in the statistics tables. The segment Euler load is also drawn on tension range graphs (as a negative value -- compression is negative) so that infringements are clearly visible.

### Handling Euler Load Infringements
If the segment Euler load is infringed during a simulation:

- **During build-up period only** (perhaps as a result of a starting transient): can safely be ignored.
- **During the main part of the simulation**: examine time histories of tension in the affected areas. Where infringements are severe and repeated or of long duration, the analysis should be repeated with shorter segments in the affected area.

However, it may be acceptable to disregard occasional minor infringements of short duration on the grounds that:
1. Transverse deflection caused by compression takes some time to occur because of inertia.
2. The segment Euler load used in OrcaFlex as a basis for comparison is the lowest of the various alternatives, and assumes pinned joints with no bend stiffness at each end of the segment -- this is a conservative assumption.

**Whether or not to disregard an infringement is a decision which can only be taken by the analyst in the context of the task in hand.**

## Cross-References
- [[Linetheory,Structuralmodeldetails.md]] -- How OrcaFlex models the line structurally
- [[Results,Statistics.md]] -- Statistics tables (not yet ingested)
- [[Results,Rangegraphs.md]] -- Range graphs (not yet ingested)
- [[Results,TimehistoryandXYgraphs.md]] -- Time histories (not yet ingested)
- [[Linetheory,Treatmentofcompression.md]] -- Treatment of compression theory (not yet ingested)
