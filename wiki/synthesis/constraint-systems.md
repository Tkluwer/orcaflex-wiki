# Constraint Systems

Complete reference for the constraint model taxonomy used in FloaterFlex farms — from basic linear 6x6 stiffness matrices to high-fidelity FEM-calibrated polynomial physics.

## Model Taxonomy

| Model | Name | Physics | Status |
|-------|------|---------|--------|
| **Basic** | FloaterFlex Basic | Linear 6x6 stiffness matrices, Rx DOF free | Production |
| **9** | Mode 9 Polynomial | FEM-calibrated polynomial coefficients, rotation-force coupling | Production |
| **9B** | Mode 9 + Velocity | Mode 9 + velocity-dependent damping (cz=5.0 vertical) | Production |
| **E** | Mode E Full 6-DOF | FEM-fitted Fx/Fz (29 polynomial terms, R^2=0.9999) + Mode 9B fallback | Production |
| **10** | Refined Stiffness | Calibrated stiffness study with enhanced matrices | Research |
| **11** | Advanced Damping | Custom damping matrices study | Research |
| **12** | Frequency Domain | Frequency-dependent constraint behavior | Research |
| **13** | Ultimate Limit | Extreme condition constraint physics | Research |

## Basic FloaterFlex

Linear 6x6 stiffness and damping matrices. Rx DOF free, all others constrained. No coupling — linear superposition only. Fast, stable, suitable for most studies.

**Function**: `get_default_floaterflex_stiffness_matrices()` returns five 6x6 matrices:
- `stiffness_ps_sb` — PS-SB connection stiffness
- `stiffness_fr_af` — FR-AF connection stiffness
- `stiffness_floater` — Floater Rx flexibility (Rx stiffness = 60 kNm/rad typical)
- `damping_matrix` — Proxy damping
- `damping_matrix_floater` — Floater damping

## Mode 9 Polynomial Physics

### Core Equations

```python
Fx = ux * kx(ux) + uz * kxz(uz) + ury * kxry(ury)
Fz = uz * kz(uz) + ury * kzry(ury)     # [kzx ≈ 0]
My = ury * kry(ury)
Fy = -p[1] * ky       # constant lateral-Y (765.45 kN/m)
Mx = -R[0] * krx      # constant torsion (6.02 kNm/rad)
Mz = -R[2] * krz      # constant bending-Z (39.8 kNm/rad)
```

### Polynomial Functions — "up_to_3rd_order" (Default)

| Order | Functions | Best R^2 |
|-------|-----------|----------|
| 3rd order | `kz` | R^2 = 0.9994 |
| 2nd order | `kry`, `kzry` | R^2 = 1.0000, 0.9997 |
| 1st order | `kx`, `kxry` | R^2 = 0.9997 |
| Constant | `ky`, `krx`, `krz` | — |

### Polynomial Modes

- `"up_to_3rd_order"` — Full FEM-calibrated physics, highest fidelity
- `"2nd_order_max"` — All polynomials limited to 2nd order, faster computation

## Mode 9B — Velocity-Dependent Damping

Mode 9 physics with velocity damping terms added:

```python
VELOCITY_DAMPING_COEFFICIENTS = {
    'cx': 0.0,    # X-direction
    'cy': 0.0,    # Y-direction
    'cz': 5.0     # Z-direction (vertical shear [2,2])
}

# Integrated into SymPy script:
F = (-p[0]*kx - p[2]*kxz - R[1]*kxry - v[0]*cx,
     -p[1]*ky - p[2]*kyz - v[1]*cy,
     -p[2]*kz - R[1]*kzry - v[2]*cz)
```

**Case patterns**: xx6, 6yz for Mode 9B studies.

## Model E — Full 6-DOF FEM-Fitted

Model E (`E_FxFz_directPoly`) provides FEM-fitted Fx and Fz with R^2=0.9999 on a 1331-point grid covering 3 DOFs (ux, uz, ry). The remaining 3 DOFs (Fy, Mx, Mz) and My fall back to Mode 9B.

- **FX**: 18 polynomial terms (joint symmetry: q+r even, units kN, m, rad)
- **FZ**: 11 polynomial terms (joint symmetry: q+r odd)
- **FY**: Constant lateral (KY = 765.45 kN/m)
- **MX**: Constant torsion (KRX = 6.02 kNm/rad)
- **MZ**: Constant bending-Z (KRZ = 39.8 kNm/rad)
- **MY**: Mode 9B polynomial placeholder (KRY_A0=3.051, KRY_A1=-0.007, KRY_A2=-2.546)

**Module**: `C:\Coding\constraint fitting\modeE_fxfz_vds.py`
- `get_constants(damping_override=None)` — returns configurable runtime parameters
- `generate_sympy_script()` — SymPy equation string with hardcoded coefficients
- `create_vds(model, vds_name, damping_override=None)` — creates the OrcaFlex VDS object

## Variable Data Sources (VDS)

Constraint stiffness is applied via OrcaFlex Python Variable Data Sources using SymPy equation scripts:

```python
from ooe.model.variable_data_source import create_python_variable_data_source

vds = create_python_variable_data_source(
    model, "Variable_Data_Source_FR_AF_Mode9",
    equation_script=sympy_script,
    constants_dict=polynomial_coefficients,
    calculation_type="SymPy",
    evaluate_derivatives="Yes",   # OrcaFlex computes tangent stiffness K analytically
)
```

OrcaFlex inputs (constraint relative DOFs):
- `p[0..2]` = translational displacements [m]
- `R[0..2]` = rotational displacements [rad]
- `v[0..2]` = translational velocities [m/s]

Two VDS objects per model: one for FR-AF direction, one for PS-SB direction.

## Damping Configurations

### Standard Damping
```python
matrices['damping_matrix_floater'][3,3]  # RX_AF/RX_FR standard = 1.0
```

### Enhanced 5xx Damping
```python
# Case pattern xx5, custom_damping_5xx=True
RX_AF/RX_FR damping = 15.0
Constraint [2,2] damping = 5.0 (Z-direction)
All other damping = 1.0
```

### Production Damping (from create_project_batch.py)
```python
cx=50, cy=50, cz=125    # Used in production batch creation
```

## Farm Constraint Architecture

For a 23x8 farm (184 floaters):

| Component | Count | Description |
|-----------|-------|-------------|
| FloaterFlex constraints | 368 | 2 per floater (Rx_FR, Rx_AF) |
| Proxy buoys | 368 | 1 per flex constraint |
| PS proxy constraints | 322 | All except first column x2 |
| FR proxy constraints | 322 | All except first row x2 |
| SB constraint connectors | 322 | All except last column x2 |
| AF constraint connectors | 322 | All except last row x2 |
| **Total** | **2,024** | |

### Connection Types

- **PS-SB** (long side, port-starboard): Uses `stiffness_ps_sb`, positions at `(+/-IC_X_LONG, +/-IC_Y_LONG, 0)`
- **FR-AF** (short side, fore-aft): Uses `stiffness_fr_af`, positions at `(+/-IC_X_SHORT, -IC_Y_SHORT, 0)`
- **FloaterFlex** (rotational): Rx DOF only free, uses `stiffness_floater`

### IC Connection Point Geometry
```python
IC_X_SHORT = 4.97   # = FLOATER_LENGTH/2 = 9.94/2
IC_Y_SHORT = 0.93   # = FLOATER_WIDTH/2 - 0.24 = 2.34/2 - 0.24
IC_X_LONG  = 4.73   # = FLOATER_LENGTH/2 - 0.24
IC_Y_LONG  = 1.17   # = FLOATER_WIDTH/2
GAP_SIZE   = 0.30
```

## Case Numbering Patterns

| Pattern | Model | Description |
|---------|-------|-------------|
| xx2, xx3, xx4 | Basic FloaterFlex | Standard constraint studies |
| xx5 | Basic + Enhanced Damping | RX=15.0, [2,2]=5.0 custom damping |
| xx6, 6yz | Mode 9B | Mode 9 + velocity damping |
| xx7, xx8, xx9 | Mode 9 | Polynomial constraint studies |
| 1x5, 2x7 | Multi-project | Cross-project campaign studies |

## FEM-OrcaFlex Validation Pipeline

1. **FEM Analysis**: Generate displacement-force data
2. **Polynomial Fitting**: Fit coefficients with R^2 validation at `C:\Coding\constraint fitting\`
3. **Surface Comparison**: `mode9_surface_vs_fem.py` validation plots
4. **OrcaFlex VDS**: Generate SymPy scripts for constraint creation
5. **Farm Integration**: Use in `create_mode9_floaterflex_farm()`

## Cross-References

- [[synthesis/workflow-overview.md|Workflow Overview]] — how constraints fit into the 3-stage pipeline
- [[synthesis/ooe-package.md|ooe Package]] — `ooe.model.constraint_systems`, `ooe.model.mode9_constraints`
- [[synthesis/udr-system.md|UDR System]] — UDRs that measure constraint forces/displacements
- Skills: `constraint-systems`, `floaterflex-farm-creator` at `E:\Coding\.claude\skills\`
- OrcaFlex entities: [[orcaflex/entities/Constraint.md|Constraint]], [[orcaflex/entities/6DBuoy.md|6D Buoy]]
