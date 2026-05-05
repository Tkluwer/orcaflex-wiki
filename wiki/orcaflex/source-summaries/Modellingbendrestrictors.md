---
title: "Modelling bend restrictors"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Modellingbendrestrictors.htm"
toc_path: "Modelling, data and results|Lines"
source_hash: "2efd0c36368093eaedd2f2ea4d57d10667eac1d3.html"
topics: [modelling, bend-restrictors, bellmouth, bend-limiter, bend-stiffener, lines, curvature, design]
entities_referenced: ["Line", "Line Type", "Shape", "Attachment", "Stiffener"]
concepts_referenced: ["bend-restrictor", "bellmouth", "bend-limiter", "bend-stiffener", "nonlinear-bend-stiffness", "curvature", "end-force-angle", "bend-restrictor-load", "OrcaBend"]
related_pages: ["Modellingstressjoints.md", "Linedata,Attachments.md", "Attachments,Stiffeners.md", "Linetypes,Structuredata.md", "Linetypes,Geometry,massexpansiondata.md", "Linetypes,Data.md", "Shapes,Curvedplates.htm"]
last_ingested: "2026-05-05"
---
# Modelling bend restrictors

## Summary
This page covers the modelling of bend restrictors in OrcaFlex -- devices that control, restrict, or limit bending on a line. It defines three sub-types (bellmouths, bend limiters, and bend stiffeners), and provides detailed guidance on how to model each one using OrcaFlex's features including curved plates, nonlinear bend stiffness, and attachment-based stiffener lines. The page also covers bend stiffener design workflows using both OrcaFlex and the separate OrcaBend program.

## Key Content

### Terminology
- **Bend restrictor**: Any device that controls, restricts or limits bending on a line.
- **Bellmouth**: A bend restrictor in the form of a curved surface which provides support and limits curvature.
- **Bend limiter**: A bend restrictor that has no effect below a certain curvature, but prevents curvature from exceeding that value.
- **Bend stiffener**: A bend restrictor that provides increased bend stiffness in order to distribute the bending more widely.

### Modelling a Bellmouth
A bellmouth is represented in OrcaFlex by a curved plate.

The principal design requirement is that the bellmouth angle should be greater than the maximum value of end force Ez angle. For cases where the bellmouth is not radially symmetrical, OrcaFlex reports components of end force angle in the local $xz$ and $yz$ planes. End force Ezx angle is the component in the local $xz$ plane; end force Ezy angle is that in the local $yz$ plane.

### Modelling Bend Limiters
Bend limiters can be represented by nonlinear bend stiffness with:
1. Low stiffness for curvature below the lock-out curvature
2. High stiffness for curvature above the lock-out curvature

Typically the low stiffness value will be close to zero and the high value one or two orders of magnitude greater than the stiffness of the protected line. To avoid numerical instability, try to avoid using too large a stiffness value and aim for a smooth transition between low and high stiffness.

Commonly, bend limiters are modelled by a single combined line type object to represent both the protected line and the limiter. The bend stiffness for this combined line type must account for both the protected line and the limiter. You may also choose to account for mass, displacement and hydrodynamic properties.

An alternative is to represent the limiter as a separate object using the bend stiffener attachment, with the attachment line type being of the general category and having the requisite nonlinear bend stiffness. This method maintains the separation of protected line data and limiter data, so may be more helpful for QA purposes.

#### Bend Limiter Design
Two design requirements:
1. The limiter length must be not less than $\theta r$, where $\theta$ is the end force Ez angle and $r$ the limiter locking radius.
2. The limiter must be capable of withstanding the maximum bend moment $m$ given by $m = r\,p$ where $p$ is the bend restrictor load, sometimes called the pseudo-curvature.

### Modelling Bend Stiffeners
Bend stiffeners are modelled by two separate lines, one representing the *stiffener* and the other the *protected line*. The region of the protected line covered by the stiffener is called the *protected region*.

Using separate lines facilitates reporting of separate results for the protected line and stiffener. In particular, fatigue analysis of the protected line is straightforward since reported loads and stresses do not include contributions of the stiffener.

The bend stiffness of the protected line may take linear, nonlinear elastic, or hysteretic form. The stiffener is modelled as a profiled homogeneous pipe, and may have linear or nonlinear elastic material properties.

#### Data Setup Procedure
Although the stiffener is modelled as a separate line, you do not create this line explicitly: OrcaFlex creates it automatically as an attachment. The procedure is:
1. Create a line type which defines the material, structural and hydrodynamic properties of the stiffener. Usually this will be a profiled homogeneous pipe.
2. Create a stiffener type of this line type.
3. Create a line attachment of this stiffener type.
4. Set the line attachment position and the stiffener type connection arc length and relative to so that the stiffener is attached at the desired location.

The stiffener profile uses the convention that profile arc length increases from end A towards end B of the stiffener. If you have a bend stiffener connected at end B of a line, then you will need to define the profile so that arc length 0 refers to the tip. **We strongly recommend that you use the profile graph, available from the line data form, to check that the stiffener is connected at the correct location with the profile defined as intended.**

If you have multiple protected lines using identical bend stiffeners, you can create a single stiffener type which can be re-used on each protected line.

#### Segmentation
The stiffener line is modelled with uniform segment length, determined by the segment length of the protected line in the protected region. Each node on the stiffener line is associated with a node on the protected line. Implications for the protected line segmentation:
1. The protected region must have uniform segment length.
2. The stiffener length must be an exact multiple of the segment length.

One simple way to satisfy these requirements is to model the protected region as a single section with length equal to the stiffener length. Note: it is not essential for the protected region to be a single section -- it could comprise multiple sections each using different line types, so long as the two rules above are satisfied.

#### Drawing and Results
The stiffener line is drawn using the drawing data of the protected line to which it is attached. Results are available for the stiffener line exactly as they are for any other OrcaFlex line.

OrcaFlex reports results separately for protected line and stiffener line. Considering bend moment at a particular location with linear bend stiffnesses $EI_\mathrm{p}$ and $EI_\mathrm{s}$:

$$B\!M_\textrm{total} = c(EI_\mathrm{p}+EI_\mathrm{s})$$

where $c$ is the curvature. For the protected line OrcaFlex reports $B\!M_\mathrm{p} = c\,EI_\mathrm{p}$; for the stiffener line $B\!M_\mathrm{s} = c\,EI_\mathrm{s}$. So $B\!M_\textrm{total} = B\!M_\mathrm{p} + B\!M_\mathrm{s}$.

The total load is also split into separate protected line and stiffener loads for effective tension, wall tension, shear force, torque, and stress results.

#### Modelling Details
The stiffener line inherits properties from its protected line:
1. Include torsion
2. Segment length
3. Statics friction data
4. Apply contact forces at centreline
5. Drag formulation and wake interference data
6. VIV data
7. Drawing data
8. Results data

OrcaFlex calculates loads and inertia on the stiffener line, then transfers them to the protected line. Components *normal* to the stiffener are transferred directly from each stiffener node to its associated protected node. Transfer of *axial* components depends on the axial load/inertia transfer data:

- **Transfer at connection point**: Components of axial load/inertia are transferred to the protected node at the connection point. Other stiffener nodes have one free translational degree of freedom (sliding axially along the protected line) and, if torsion is included, one free rotational degree of freedom (twisting relative to the protected line). Axial friction is neglected.
- **Transfer over full length**: Axial load/inertia are transferred directly from each stiffener node to its associated protected node. Each stiffener node is effectively clamped; the stiffener line has no free degrees of freedom. Axial contact friction is assumed sufficient that there is no axial slipping. Axial load is shared between protected line and stiffener as determined by their relative axial stiffnesses.

#### Fluid Loading
Because the protected line is shielded from the fluid by the stiffener, OrcaFlex suppresses fluid loading on the protected line. The protected line sees no drag, lift, added mass, or fluid inertia loads. Buoyancy forces are applied to both lines. The protected line has displacement calculated from its outer diameter; the stiffener line has displacement determined by its annulus.

### Bend Stiffener Design Using OrcaFlex
When the stiffener design does not yet exist and analysis is needed to define design loads, run a preliminary analysis without a bend stiffener, modelling the line with a pinned end (zero bending stiffness at the line end connection).

The load information required consists of paired values of force and angle at the pinned end, obtained as an X-Y graph showing end force against end force Ez angle for the first segment. In practice, it is often sufficient to consider just three points on this graph, corresponding to maximum tension, maximum angle, and maximum bend restrictor load -- these can be extracted as linked statistics.

**Important:** End force Ez angle is an absolute magnitude and therefore always takes a positive value. If a signed value is required (e.g., to define out-to-out load cycles for fatigue analysis), use the end force Ezx or end force Ezy angle as appropriate.

It is usually necessary to combine results from several analyses to fully define the design loading. This is most conveniently done by exporting end force vs end force Ez angle results as a table of values for each analysis case, combining them in Excel, and generating a single plot with all results superimposed. The export can be done manually or automated through the results spreadsheet or OrcFxAPI.

### Bend Stiffener Design Using OrcaBend
The task of bend stiffener design is usually left to the manufacturer. The Orcina program OrcaBend has been developed to assist this process.

## Cross-References
- [[Modellingstressjoints.md]] -- Stress joints are also profiled homogeneous pipes; profile direction discussion applies equally
- [[Linetypes,Structuredata.md]] -- Nonlinear bend stiffness data
- [[Linetypes,Data.md]] -- Line type data
- [[Linetypes,Geometry,massexpansiondata.md]] -- Profiled line types
- [[Linedata,Attachments.md]] -- Line attachment data (not yet ingested)
- [[Attachments,Stiffeners.md]] -- Stiffener type data (not yet ingested)
- [[Linedata,Structure.md]] -- Line structure/segmentation data
- [[Linedata,Drawing.md]] -- Line drawing data
- [[Lineresults,Positions.md]] -- Position results
- [[Linedata,Endconnections.md]] -- Line end connections
- [[Linedata,Fluidloads.md]] -- Line fluid loads
- [[Linetheory,Structuralmodeldetails.md]] -- Line structural model
- Links to pages not yet ingested: Shapes,Curvedplates.htm; Lineresults,Endloads.htm; Lineresults,Forces.htm; Lineresults,Moments.htm; Lineresults,Stressstrain.htm; Lineresults,Angles.htm; Results,Linkedstatistics.htm; Results,TimehistoryandXYgraphs.htm; Post-processing,OrcaFlexspreadsheet.htm; Automation,Introduction.htm
