---
title: "Modelling line feeding"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellinglinefeeding.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "fc18af24303fd63c337472b35169160155a557e3.html"
topics: [modelling, line-feeding, pay-out, haul-in, active-line, segmentation, growth-model, smooth-growth]
entities_referenced: ["Line"]
concepts_referenced: ["line-feeding", "active-line", "full-line", "inactive-line", "arc-length", "payout-rate", "smooth-growth", "shortest-viable-segment-factor", "Rayleigh-damping"]
related_pages: ["Linedata,Structure.md", "Linedata,Feeding.md", "Linedata,Endconnections.md", "Linedata,Attachments.md", "Objectconnections.md", "Rayleighdamping.htm"]
last_ingested: "2026-05-05"
---
# Modelling line feeding

## Summary
This page comprehensively documents OrcaFlex's line feeding facility, which allows new line to be introduced or existing line to be removed during a simulation. It defines the terminology (full line, active line, inactive line, arc length types), explains the growth model for paying out and hauling in (with and without smooth growth), covers modelling issues and incompatible features, and provides special cases and caveats. This is an essential reference for anyone modelling installation operations involving line deployment.

## Key Content

### Terminology
Line feeding is used to introduce new line, or remove existing line, during an OrcaFlex simulation. Feeding occurs at line ends, and may occur at both ends simultaneously.

**Analogy:** A flexible hose being fed into water from a rotating drum. The drum unwinds the hose at a constant rate -- *paying out*. Running in reverse removes the hose and winds it back up -- *hauling in*. The line paid out into the water is *active*; that hauled in onto the drum is *inactive*.

Line feeding in OrcaFlex is analogous but the inactive line plays no part in the model whatsoever and effectively does not exist for simulation purposes. The inactive line is, for instance, massless.

#### Full Line vs Active Line
- **Full line**: The 'usual' OrcaFlex line, defined by the section lengths and properties on the structure page. Corresponds to the entire physical line, including undeployed portions.
- **Active line**: At any time, the instantaneous part of the full line included in the simulation. Defined at simulation start by initial arc length data; may grow or shrink as line is paid out or hauled in. What OrcaFlex shows on the 3D view.
- **Inactive line**: The remainder of the full line which is not active. May be at one or both ends. If all line has been paid out, there is no inactive line. At that point, any attempt to pay out further will fail with an error.

#### Node Arc Lengths
The full line is discretised into nodes, each assigned a nominal **reference arc length** on the full line. Corresponding segment lengths are **reference unstretched lengths**. These remain unchanged throughout.

Active line segments grow and shrink as line is paid out or hauled in, so the arc length of a given node measured from end A of the full line can vary -- this is the **actual arc length**.

Arc length of a node measured from end A of the active line is the **active arc length**. The node at active line end A has an active arc length of zero, even though its actual arc length corresponds to its position on the full line.

#### Line Ends
Ends are referred to as end A and end B for both full and active lines. Where confusing, context clarifies which is meant. End connection stiffness data naturally apply to the active line ends; it makes more sense to place attachments by referencing a fixed arc length relative to the full line.

Only the end node (and, if smooth growth is enabled, its immediate neighbour) on the active line is allowed to deviate from its reference arc length. All other active nodes remain at their reference arc lengths.

#### Example
Consider a 100 m long, single-section, full line of 10 segments (11 nodes at reference arc lengths 0, 10, 20, ..., 100 m). With initial arc length for end A of 55 m and end B as '~', the active line spans reference arc length range 55-100 m; inactive spans 0-55 m. The initial active line has 5 segments: first is 5 m long, the other four 10 m each.

With a constant positive payout rate of 0.2 m/s at end A, over 240 s, 48 m is paid out, moving active arc length from 55 m to 7 m. At that point all nodes are active. If payout continues, only 7 m of inactive line remains; end A of active line will coincide with end A of full line -- the ultimate extent.

The two ends of the active line correspond to fixed physical points in space. Each end may be **free**, **fixed**, **anchored** or connected as a child to another object. If fixed, the active line length increases or decreases according to payout rate.

### Growth Model
Described for the paying out case (reversed when hauling in).

When paying out, existing segments close to the line end grow until an inactive node needs to be introduced. The new active node is placed at arc length relative to the feeding end calculated as the product of the shortest viable segment factor $r$ and the reference unstretched segment length $l_0$.

**Smooth growth disabled:** The first segment adjacent to the end grows to length $(1{+}r)l_0$. It then splits into one segment of length $r l_0$ and one of length $l_0$. The newly active node is emitted at the full payout rate relative to the line end's motion.

**Smooth growth enabled:** The first two segments adjacent to the end grow simultaneously. The first grows to $(0.5{+}r)l_0$, the second to $l_0$. The first splits into length $r l_0$ and $0.5 l_0$. The new node is introduced stationary relative to the line end; the continuing growth rate is distributed between the first two segments so the new node transitions smoothly from stationary to moving at the payout rate. This minimises noise by giving the solver a chance to gradually transition to a new dynamic equilibrium.

#### Special Cases
1. **Simulation start-up**: The feeding algorithm can behave differently near the start to settle the line into the regular repeating growth cycle.
2. **Short lines**: Behaviour is more complicated for lines with very few segments. A line feeding at both ends must be at least two segments long. This does not apply for single-end feeding.
3. **Section boundaries**: Algorithm is modified near section boundaries to ensure each section is fully paid out/hauled in before feeding proceeds in a neighbouring section, avoiding segments straddling a boundary.
4. **Children and attachments**: Nodes with children/attachments must remain at their specified reference arc lengths in all circumstances.

### Modelling Issues
Introducing a new node cannot be done with a shortest viable segment factor of zero (the segment would have zero length and infinite stiffness). Introducing a new node at a finite distance while maintaining dynamic equilibrium in both tension and bending simultaneously is impossible. This causes transitional noise/spikes or oscillations.

- Increasing the shortest viable segment factor exacerbates noise; decreasing it towards zero causes stiffer segments requiring smaller time steps.
- **Feeding from ends with significant bending** (e.g., horizontally oriented encastre end): reduce shortest viable segment factor as much as possible and use smooth growth.
- **Feeding from ends connected to rapidly moving parents**, or **high bend stiffness lines**: may need to increase shortest viable segment factor and/or turn off smooth growth.

Discontinuous changes in payout rate can introduce noise. OrcaFlex defaults to ramping the payout rate from zero during build-up. Suppressing the ramp may introduce undesirable noise.

#### Incompatible Features
Line feeding is currently incompatible with:
1. Child objects or attachments on inactive line segments
2. Paying out or hauling in child objects or attachments
3. P-y modelling
4. Slug flow
5. Nonlinear Young's modulus
6. Wake interference
7. Dynamics VIV
8. Sea state disturbance for vessels with 2D-interpolated sea state RAOs
9. The static position (interpolated) wave calculation method
10. Hysteretic or externally calculated bend stiffness
11. Bend stiffness external results
12. Hysteretic or externally calculated axial stiffness
13. Axial static-dynamic stiffness

Line feeding can currently only be used with the implicit time domain dynamics solution method.

**Note:** Rayleigh damping **is** compatible with line feeding but is not applied to any line segment whose unstretched length is actively varying. This is because Rayleigh damping tends to work against the feeding and can cause instability. Rayleigh damping will be applied to all line segments once they are fully grown to their reference unstretched lengths.

## Cross-References
- [[Linedata,Structure.md]] -- Line structure and segmentation
- [[Linedata,Endconnections.md]] -- Line end connections
- [[Objectconnections.md]] -- Object connections
- Links to pages not yet ingested: Linedata,Feeding.htm; Linedata,Contents.htm; Linedata,Attachments.htm; Linedata,Fluidloads.htm; Linetypes,Structuredata.htm; Lineresults,Positions.htm; 3Dviews.htm; Rayleighdamping.htm
