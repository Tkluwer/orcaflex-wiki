---
title: "Line data: Mid-line connections"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Linedata,Mid-lineconnections.htm"
toc_path: "Modelling, data and results|Lines|Line data"
source_hash: "85f395565bd61285558e866cd4531a687d1f61a6.html"
topics: ["line", "mid-line connections", "connections", "nodes", "line data", "constraints"]
entities_referenced: ["Line"]
concepts_referenced: ["mid-line connections", "end connections", "line feeding", "torsion", "reference arc length", "actual arc length", "connection release", "constraints", "node axes", "azimuth", "declination", "gamma"]
related_pages: ["Linedata,Endconnections.md", "Linedata.md", "Lineresults,Positions.md", "Objectconnections.md", "Constraints.md", "Modellinglinefeeding.md", "Linedata,Statics.md", "Supports,Data.md", "Linecontact,Data.md", "Linestatics,Spline.md", "Linestatics,Prescribed.md"]
last_ingested: "2026-05-05"
---
# Line data: Mid-line connections

## Summary
This page documents mid-line connections, which connect child mid-line nodes (nodes other than end nodes) to parent objects. The data required for each connection includes arc length, connection target and position, orientation, and optional release stage. The page highlights key differences from end connections: multiple connections per line are allowed, each node may have at most one connection, connections are rigid (no stiffness/damping), constraints are recommended for flexibility, and torsion affects rotational degrees of freedom. Important restrictions are noted regarding line length calculation, step 1 statics methods, and line contact/supported line compatibility.

## Key Content

Mid-line connections are those from child mid-line nodes (i.e. nodes other than end nodes) to other (parent) objects. Mid-line connections are broadly similar to end connections, with a few differences:

1. Multiple mid-line connections can be made along the line.
2. Mid-line connections cannot be defined at the end nodes: line end connections are defined separately by the end connections data.
3. Each node may have at most one mid-line connection.
4. Mid-line nodes are rigidly connected to the parent object, whereas end connections allow finite values of connection stiffness and damping. To introduce degrees of freedom, stiffness, damping etc. between a mid-line node and its parent object, use intermediate constraints.
5. When torsion is included on the line, all rotational degrees of freedom are determined by the parent object. When torsion is *not* included, only the bending degrees of freedom are determined by the parent, and it is assumed that there is no twist along the line, even in the presence of mid-line connections.

> **Notes:**
> - It is not possible to use mid-line connections when the line's length and end orientations are **calculated from end positions**.
> - It is not possible to use the spline and prescribed step 1 statics methods for a line which has mid-line connections.
> - A line with mid-line connections can only be a supported line or a splined line in a line contact relationship if the line includes torsion.

The mid-line connection data are given in a table, each row of which defines a node on the line and that node's connection data.

### Arc length, relative to
The connection is made from the node whose reference arc length is closest to the specified arc length, measured relative to either end A or end B, as specified.

> **Warning:** If a line uses line feeding or is partly inactive, then the actual arc length of the node where the connection is made may vary as this node approaches a line end at which feeding occurs.

### Node arc length
The reference arc length of the node where the connection is made.

### Connection
The parent object to which the mid-line node is connected.

### Position, z relative to
The position of the centre of the node. The precise meaning of this item depends on the nature of the connection:

1. If the node is connected to another object, then the position is that of the connection point relative to that other object's local axes.
2. If the node is connected to another line, in particular, then the position $z$ coordinate represents the arc length along the parent line, measured relative to end A or end B of that parent line, as given by **z relative to**. The child node will be connected to the nearest node to this arc length on the parent line, with an offset relative to the parent node's axes given by $(x,y,0)$. $x$ and $y$ may only be non-zero if the parent line includes torsion.
3. If the node is **fixed**, the position is that of the fixed point relative to global axes.
4. If the node is **anchored**, the position gives the $x$ and $y$ coordinates of the anchor relative to global axes and the $z$-coordinate relative to the seabed level at that $(x,y)$ position.

### Orientation
When a mid-line node is connected to an object, it is rigidly connected to that object and rotates with it. You define the orientation of this connection by giving the child node's **azimuth**, **declination** and **gamma** angles relative to the parent object axes. For **fixed** or **anchored** connections, this orientation is given relative to global axes.

The orientation angles are defined and interpreted in exactly the same way as the end connections orientation angles.

### Release at start of stage
If desired, the node can be disconnected at the start of a given stage of the simulation. For no disconnection, set this item to '~'.

## Cross-References
- [[Linedata,Endconnections.md|Line data: End connections]] -- end connection data and orientation angles
- [[Lineresults,Positions.md|Line results: Positions]] -- reference arc length and actual arc length definitions
- [[Objectconnections.md|Object connections]] -- general connection system
- [[Constraints.md|Constraints]] -- for introducing flexibility at mid-line connections
- [[Modellinglinefeeding.md|Modelling line feeding]] -- line feeding and inactive line parts
- [[Linestatics,Spline.md|Spline statics]] -- spline method (not compatible with mid-line connections)
- [[Linestatics,Prescribed.md|Prescribed statics]] -- prescribed method (not compatible with mid-line connections)
- [[Linedata,Statics.md|Line data: Statics]] -- step 1 statics methods
