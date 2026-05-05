---
title: "Object connections"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Objectconnections.htm"
toc_path: "Theory"
source_hash: "9ffbad4e83f58947248deb0497285a367a9b8e70.html"
topics: [object-connections, parent-child, connection-coordinates, connection-axes, solution-method, direct, indirect, constraints]
entities_referenced: ["Vessel", "3D Buoy", "6D Buoy", "Line", "Link", "Winch", "Shape", "Constraint", "Turbine"]
concepts_referenced: ["object-connections", "parent-child", "connection-coordinates", "connection-axes", "direct-solution", "indirect-solution", "chaining", "torsion"]
related_pages: ["Constraints,Solutionmethod.md", "Connectingobjects.md", "Linedata,Endconnections.md", "Generaldata,Analysis.md", "Modellinglinefeeding.md"]
last_ingested: "2026-05-05"
---
# Object connections

## Summary
This page defines the connection system in OrcaFlex, where model objects can be free, fixed, anchored, or connected as a child to a parent object. It explains connection coordinates and axes for each connection type, documents which objects can be parents and which can be children (and which can be both), describes chaining connections, and covers the two mathematically distinct solution methods (direct and indirect) for enforcing rigid connections.

## Key Content

### Connection Types
OrcaFlex model objects can be:
- **Fixed**: Remain fixed relative to global axes at all times.
- **Anchored**: Remain fixed relative to global axes; thought of as connected to the seabed.
- **Free**: Can move independently of other objects in response to loads.
- **Connected as a child**: Motion controlled by its parent (child loads influence the parent).

Two objects where one is connected to another are referred to as child and parent. Each child has one or more connection points, drawn as a small blob.

### Connection Availability by Object Type
| Object | Free | Fixed | Anchored | To Parent |
|--------|------|-------|----------|-----------|
| Vessels, 3D buoys, 6D buoys, Constraints | Yes | Yes | Yes | Yes |
| Shapes, Turbines, Turbine tower ends | No | Yes | Yes | Yes |
| Links, Winches (each end; winches also intermediate) | No | Yes | Yes | Yes |
| Lines (each end; also mid-line nodes) | Ends only | Yes | Yes | Yes |

**Note:** A child line can be connected to another parent line, but not to itself.

### Parent and Child Roles
- **Parent objects**: Vessels, 3D buoys, 6D buoys, line nodes, constraints, turbines, turbine blades.
- **Child objects**: Vessels, 3D buoys, 6D buoys, line ends, mid-line nodes, constraints, links, winches, shapes, turbines, turbine tower ends.

Parent objects can have multiple children (e.g., a 6D buoy with several child lines).

### Connection Coordinates and Axes
Connections are made by specifying initial position (connection coordinates $x$, $y$, $z$) and orientation data.

- **Free, Fixed**: Connection coordinates = global coordinates; connection axes = global axes.
- **Anchored**: $x$, $y$ are global coordinates; $z$ is vertical distance above the seabed at that $(x,y)$. $z{=}0$ means exactly on the seabed; $z{=}1$ means 1 unit above. This avoids needing to calculate seabed $z$ level for non-horizontal seabeds. Connection axes = global axes.
- **Connected to another object**: Connection coordinates are normally relative to the parent's local axes. If the parent is a turbine blade or a line, $z$ represents arc length along the parent, relative to end A or end B (**z relative to**).
  - For a turbine blade parent: child connected at the blade node with nearest arc length, offset relative to the blade node structural frame by $(x,y,0)$.
  - For a line parent: child connected at the node with nearest reference arc length, offset relative to that node's axes by $(x,y,0)$. $x$ and $y$ may only be non-zero if the parent line includes torsion. If the parent line uses line feeding or is partly inactive, the connection arc length is along the full line.

**Notes on torsion and connections to lines:**
- If a child object is connected to a parent line, it is recommended that the parent line includes torsion. A warning is issued if not. The reason: the child might apply moments to the parent line; without torsion, these moments are neglected.
- Contrast with a pinned connection (zero connection stiffness): no moment is applied by the child line to the parent, so the parent does not need torsion.
- A workaround for connecting two line ends with non-zero stiffness without torsion on either: connect both as children to an intermediate 6D buoy.
- For a child with rotational degrees of freedom (e.g., 6D buoy) connected to a line without torsion, angular velocity/acceleration are calculated assuming they depend purely on bending properties, with unphysical twist contributions ignored. If rotational properties are important, model the line with torsion included.

### Chaining Connections
Chains of connections are possible: one object is child to a parent which is child to another parent, etc. The chain terminates at an ultimate parent with free, fixed, or anchored degrees of freedom. The order of connections does not affect the solution to equations of motion, but chaining to mimic the physical system can be useful for determining connection forces.

**OrcaFlex will not allow cycles** (an object being an indirect child of itself). An error is reported if attempted. However, by changing connection order, it is always possible to construct an equivalent acyclic system.

### Solution Method
Rigid connections between objects can be enforced in two mathematically distinct ways: **direct** and **indirect**.

The indirect solution method was made available for constraint internal degrees of freedom in OrcaFlex 11.4 and for general object connections in OrcaFlex 11.5, via an option on the general data form. The theory for indirect rigid connections is analogous to that for indirectly solved constraints.

Indirect connections can lead to improved performance for models with long chains of nested connections. For chains of fully rigid connections, the benefit is less pronounced than for constraints with additional degrees of freedom; the direct method may even perform better in some cases. **Best to experiment on a model-by-model basis.**

#### Solution Method Availability
- **Both direct and indirect allowed**: Vessels, 3D buoys, 6D buoys, line ends, mid-line nodes, constraints, turbines.
- **Only direct allowed**: Links, winches, shapes, turbine tower ends.

The reason for not allowing indirect connections for the latter group is that there is little benefit for objects that cannot be midway along a chain (i.e., cannot be connection parents). These objects are very unlikely to be performance bottlenecks; connecting them indirectly would require characteristic scale data which they lack.

## Cross-References
- [[Connectingobjects.md]] -- Connecting objects
- [[Linedata,Endconnections.md]] -- Line end connections
- [[Modellinglinefeeding.md]] -- Line feeding (affects connection arc length on lines)
- Links to pages not yet ingested: Constraints,Solutionmethod.md; Generaldata,Analysis.md; Howobjectsaredrawn.htm; Linedata,Mid-lineconnections.htm; Coordinatesystems.htm; Environment,Seadata.htm; Turbinedata,Blades.htm; Turbinetheory,Blades.htm
