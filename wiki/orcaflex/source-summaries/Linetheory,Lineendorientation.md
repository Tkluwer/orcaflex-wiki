---
title: "Line theory: Line end orientation"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linetheory,Lineendorientation.htm"
toc_path: "Theory|Line theory"
source_hash: "08a5f36cd65b03ede2f07c336d196295d0838cb9.html"
topics: ["line theory", "end orientation", "azimuth", "declination", "gamma", "end axes", "frame of reference"]
entities_referenced: ["Line"]
concepts_referenced: ["end orientation", "azimuth", "declination", "gamma", "end axes", "frame of reference", "twist orientation", "Ez angle", "Ezx angle", "Ezy angle", "Exy angle"]
related_pages: ["Linetheory,Overview.md", "Linedata,Endconnections.md", "Linetheory,Linelocalorientation.md"]
last_ingested: "2026-05-05"
---
# Line theory: Line end orientation

## Summary
This page explains how OrcaFlex defines the rotational orientation of line end fittings using three angles: azimuth, declination, and gamma. Together these fully determine the end axes frame of reference $Exyz$. The page also describes the end direction results (Ez, Ezx, Ezy, Exy angles) that OrcaFlex provides for any vector expressed relative to these axes.

## Key Content

At line ends, we usually need to define not only the axial direction of the end fitting but also the twist orientation about that axial direction. This is done by first specifying the azimuth and declination of the axial direction and then specifying the twist orientation by giving a third angle called [[Linedata,Endconnections.md#LineDataEndOrientation|gamma]].

Together, the three angles azimuth, declination and gamma fully determine the rotational orientation of the end fitting. To define how this is done we need a frame of reference $Exyz$ for the end fitting, where

- $E$ is at the connection point
- $E\urm{z}$ is the axial direction of the fitting, using the "A to B" convention -- i.e. $E\urm{z}$ is *into* the line at end A, but *out of* the line at end B
- $E\urm{x}$ and $E\urm{y}$ are perpendicular to $E\urm{z}$.

The azimuth, declination and gamma angles then define the orientation of $Exyz$ relative to the local axes $Lxyz$ of the object to which the end is connected, as follows:

1. start with $Exyz$ aligned with $Lxyz$
2. rotate $Exyz$ by azimuth degrees about $E\urm{z}$ ($= L\urm{z}$ at this stage)
3. rotate by declination degrees about the resulting $E\urm{y}$ direction
4. finally, rotate by gamma degrees about the resulting (and final) $E\urm{z}$ direction.

For all these rotations, a positive angle means rotation clockwise about the positive direction along the axis of rotation, and a negative angle means anti-clockwise.

If the line end is not connected to another object, then it must be either fixed, anchored or free. In all of these cases, the three angles define $Exyz$ relative to the *global* axes $GXYZ$.

Three-dimensional rotations are notoriously difficult to describe and visualise. When setting the azimuth, declination and gamma, it can be helpful to check that the resulting $Exyz$ directions are correct by drawing the local axes on the 3D view.

Here are some examples of the effect of various values of (azimuth, declination, gamma) for a fixed end. For ends connected to other objects, replace $GXYZ$ by $Lxyz$ in these examples.

- (0,0,0) sets $Exyz$ to be aligned with $GXYZ$
- (0,30,0) sets $E\urm{x}$ at 30deg below $G\urm{X}$ (in the $G\urm{XZ}$ plane), $E\urm{y}$ along $G\urm{Y}$, $E\urm{z}$ at 30deg to $G\urm{Z}$, towards $G\urm{X}$
- (0,180,0) sets $E\urm{x}$ along $-G\urm{X}$, $E\urm{y}$ along $G\urm{Y}$, $E\urm{z}$ along $-G\urm{Z}$.
- (90,90,0) sets $E\urm{x}$ along $-G\urm{Z}$, $E\urm{y}$ along $-G\urm{X}$, $E\urm{z}$ along $G\urm{Y}$
- (90,90,90) sets $E\urm{x}$ along $-G\urm{X}$, $E\urm{y}$ along $G\urm{Z}$, $E\urm{z}$ along $G\urm{Y}$.

### End direction results

If the end orientation $Exyz$ is defined, then OrcaFlex offers various results with respect to those axes. For a given vector $\vec{v}$ (such as the end-force, for instance), these include the components of $\vec{v}$ with respect to $Exyz$, and the angles that $\vec{v}$ makes with the various axes of $Exyz$. The angles offered are

- **Ez angle**, between $\vec{v}$ and the $E\urm{z}$ (axial) direction. This measures how far $\vec{v}$ is away from the end fitting axial direction.
- **Ezx angle**, from $E\urm{z}$ to the projection of $\vec{v}$ onto the $E\urm{zx}$ plane (measured positive from $E\urm{z}$ towards $E\urm{x}$). This is the angle $\vec{v}$ makes with $E\urm{z}$ when viewing the $zx$-plane.
- **Ezy angle**, from $E\urm{z}$ to the projection of $\vec{v}$ onto the $E\urm{zy}$ plane (measured positive from $E\urm{z}$ towards $E\urm{y}$). This is the angle $\vec{v}$ makes with $E\urm{z}$ when viewing the $zy$-plane.
- **Exy angle**, between the $E\urm{x}$ direction and the projection of $\vec{v}$ onto the $E\urm{xy}$ plane (measured positive from $E\urm{x}$ towards $E\urm{y}$). This is the angle $\vec{v}$ makes with $E\urm{x}$ when viewing the $xy$-plane.

## Cross-References

**Pages existing in the wiki:**
- [[Linetheory,Overview.md|Line theory overview]] -- parent theory section
- [[Linedata,Endconnections.md|Line data: End connections]] -- end orientation angles data form
- [[Linetheory,Linelocalorientation.md|Line local orientation]] -- how local axes relate to end axes

**Pages not yet ingested (original URLs noted):**
- `Directionconventions.htm` -- azimuth and declination conventions
- `Coordinatesystems.htm` -- coordinate systems and frames of reference
- `Viewmenu.htm` -- 3D view axes display
- `Lineresults,Angles.htm` -- line results angles (azimuth and declination)
