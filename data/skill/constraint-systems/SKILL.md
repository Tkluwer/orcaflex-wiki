---
name: constraint-systems
description: Complete constraint model taxonomy and stiffness matrices for all model types - from basic FloaterFlex to advanced Mode 9 polynomial physics
---

# Constraint Systems Skill

Complete reference for all constraint models (9, 9B, 10, 11, 12, 13) with stiffness matrices, damping configurations, and physics descriptions. This skill eliminates repeated reads of constraint_systems.py (29×), mode9_constraints.py (12×), and mode9_config.py (7×).

> **Cross-references**: For OrcFxAPI method signatures (CreateObject, ObjectType.ConstraintTranslationalStiffness, etc.), see the `orcfxapi-reference` skill. For farm creation workflows using these constraints, see the `floaterflex-farm-creator` skill.

## Constraint Model Taxonomy

### Model Types and Physics

| Model | Name | Physics Description | Status |
|-------|------|-------------------|--------|
| **Basic** | FloaterFlex Basic | Linear 6×6 stiffness matrices, Rx DOF free | ✅ Production |
| **9** | Mode 9 Polynomial | FEM-calibrated polynomial coefficients, rotation-force coupling | ✅ Production |
| **9B** | Mode 9 + Velocity | Mode 9 + velocity-dependent damping (cz=5.0 vertical) | ✅ Production |
| **E** | Mode E Full 6-DOF | FEM-fitted Fx/Fz (29 polynomial terms, R^2=0.9999) + Mode 9B fallback | ✅ Production |
| **10** | Refined Stiffness | Calibrated stiffness study with enhanced matrices | 🔬 Research |
| **11** | Advanced Damping | Custom damping matrices study | 🔬 Research |
| **12** | Frequency Domain | Frequency-dependent constraint behavior | 🔬 Research |
| **13** | Ultimate Limit | Extreme condition constraint physics | 🔬 Research |

## Stiffness Matrix Configurations

### Default FloaterFlex Matrices

**Function**: `get_default_floaterflex_stiffness_matrices()`

```python
matrices = {
    'stiffness_ps_sb': 6x6_matrix,      # PS-SB connection stiffness
    'stiffness_fr_af': 6x6_matrix,      # FR-AF connection stiffness  
    'stiffness_floater': 6x6_matrix,    # Floater Rx flexibility
    'damping_matrix': 6x6_matrix,       # Proxy damping
    'damping_matrix_floater': 6x6_matrix  # Floater damping
}

# Key values
matrices['stiffness_floater'][3,3]  # Rx stiffness = 60 kNm/rad (typical)
matrices['stiffness_ps_sb'][0,0]    # X stiffness (PS-SB)
matrices['stiffness_fr_af'][1,1]    # Y stiffness (FR-AF)
```

**Matrix Dimensions**: All 6×6 (6-DOF: X, Y, Z, Rx, Ry, Rz)

### Enhanced 5xx Damping Configuration

**Function**: `get_custom_5xx_damping_matrices()`

```python
# Enhanced damping for 5xx series studies
enhanced_damping = {
    'RX_AF_FR': 15.0,      # Enhanced rotational damping
    'constraint_z': 5.0,    # Enhanced Z-direction damping [2,2]
    'others': 1.0          # Standard damping for other DOFs
}

# Usage
matrices = get_custom_5xx_damping_matrices()
# RX_AF/RX_FR damping: 15.0 diagonal
# Constraint [2,2] damping: 5.0 (Z-direction)
# All other damping: 1.0
```

**When to Use**: Case patterns xx5 with `custom_damping_5xx=True` parameter

## Mode 9 Polynomial Constraint Physics

### Mode 9 Mathematical Model

**Core Equations**:
```python
# Mode 9 full 6DOF coupling
Fx = ux·kx(ux) + uz·kxz(uz) + ury·kxry(ury)  
Fz = uz·kz(uz) + ury·kzry(ury)  # [kzx ≈ 0]
My = ury·kry(ury)
```

### Polynomial Modes

#### "up_to_3rd_order" (Default)
**Active Functions with Optimal Orders**:
```python
polynomial_functions = {
    '3rd_order': {
        'kz': [-15717.0, 6661.7, 33.2, 581.7],  # R² = 0.9994
    },
    '2nd_order': {
        'kry': [0.0, -2.546, -0.007, 3.051],    # R² = 1.0000
        'kzry': [0.0, 32.12, 0.574, 0.063]     # R² = 0.9997
    },
    '1st_order': {
        'kx': [0.0, 0.0, -16272.89, 3504.18],   # R² = 0.9997
        'kxry': [0.0, 0.0, 0.0, 0.0]           # To be calibrated
    },
    'constant': {
        'ky': 765.45,    # Constant lateral-Y stiffness [kN/m]
        'krx': 6.02,     # Constant torsional stiffness [kNm/rad]
        'krz': 39.8      # Constant bending-Z stiffness [kNm/rad]
    }
}
```

#### "2nd_order_max" (Faster)
**All polynomials limited to 2nd order**:
```python
# Faster computation with reduced complexity
active_functions = {
    '2nd_order': ['kz', 'kry', 'kzry'],
    '1st_order': ['kx', 'kxry'],
    'constant': ['ky', 'krx', 'krz']
}
```

### Variable Data Sources (VDS)

**Mode 9 VDS Creation**:
```python
# FR-AF Direction VDS
vds_fr_af = create_python_variable_data_source(
    model, "Variable_Data_Source_FR_AF_Mode9",
    equation_script=sympy_script_fr_af,
    constants_dict=polynomial_coefficients,
    calculation_type="SymPy",  # Analytical derivatives
    evaluate_derivatives="Yes"
)

# PS-SB Direction VDS  
vds_ps_sb = create_python_variable_data_source(
    model, "Variable_Data_Source_PS_SB_Mode9",
    equation_script=sympy_script_ps_sb,
    constants_dict=polynomial_coefficients,
    calculation_type="SymPy",
    evaluate_derivatives="Yes"
)
```

**SymPy Script Generation**:
```python
def generate_mode9_sympy_script(polynomial_mode, direction):
    """
    Generate SymPy equation script for Mode 9.
    
    Args:
        polynomial_mode: "2nd_order_max" or "up_to_3rd_order"
        direction: "FR_AF" or "PS_SB"
    
    Returns:
        str: SymPy equation script for OrcaFlex VDS
    """
    # FR-AF direction coordinates
    # p[0]=axial, p[1]=lateral, p[2]=transverse
    # R[0]=torsion, R[1]=bending-Y, R[2]=bending-Z
```

## Mode 9B Velocity-Dependent Damping

### Velocity Damping Coefficients
```python
VELOCITY_DAMPING_COEFFICIENTS = {
    'cx': 0.0,    # X-direction velocity damping (N·s/m)
    'cy': 0.0,    # Y-direction velocity damping (N·s/m) 
    'cz': 5.0     # Z-direction velocity damping (N·s/m) - [2,2] element
}

# Integration in SymPy script
F = (-p[0] * kx - p[2] * kxz - R[1] * kxry - v[0] * cx,
     -p[1] * ky - p[2] * kyz - v[1] * cy,
     -p[2] * kz - R[1] * kzry - v[2] * cz)  # cz = 5 for vertical damping
```

**Case Patterns**: xx6, 6yz for Model 9B studies

## Model E — Full 6-DOF FEM-Fitted

Model E (`E_FxFz_directPoly`) provides the highest-fidelity constraint physics, with FEM-fitted Fx and Fz achieving R^2=0.9999 on a 1331-point grid covering 3 DOFs (ux, uz, ry). The remaining 3 DOFs (Fy, Mx, Mz) and My fall back to Mode 9B.

### Polynomial Structure
```python
# FX: 18 polynomial terms (joint symmetry: q+r even, units kN, m, rad)
# FZ: 11 polynomial terms (joint symmetry: q+r odd)
# FY: Constant lateral (KY = 765.45 kN/m)
# MX: Constant torsion (KRX = 6.02 kNm/rad)
# MZ: Constant bending-Z (KRZ = 39.8 kNm/rad)
# MY: Mode 9B polynomial placeholder (KRY_A0=3.051, KRY_A1=-0.007, KRY_A2=-2.546)
```

### Module
`C:\Coding\constraint fitting\modeE_fxfz_vds.py`

```python
from modeE_fxfz_vds import get_constants, generate_sympy_script, create_vds

constants = get_constants(damping_override=None)  # configurable runtime parameters
sympy_script = generate_sympy_script()              # hardcoded coefficient SymPy string
vds = create_vds(model, "Variable_Data_Source_ModelE", damping_override=None)
```

### Key Functions
| Function | Description |
|----------|-------------|
| `get_constants(damping_override=None)` | Returns configurable runtime parameters |
| `generate_sympy_script()` | SymPy equation string with hardcoded coefficients |
| `create_vds(model, vds_name, damping_override=None)` | Creates the OrcaFlex VDS object |

## Constraint System Components

### Basic Constraint Creation Functions

#### `create_constraint_connector()`
```python
# Standard constraint connector between two bodies
conn = create_constraint_connector(
    model, name, in_frame, out_frame, in_pos, out_pos, azimuth,
    stiffness_matrix=6x6_matrix,
    damping_matrix=6x6_matrix,
    stiffness_method="Matrices"  # or "Python" for VDS
)

# Python VDS method
conn = create_constraint_connector(
    model, name, in_frame, out_frame, in_pos, out_pos, azimuth,
    stiffness_method="Python",
    python_vds_name="Variable_Data_Source_FR_AF_Mode9"
)
```

#### `create_proxy_connector()`
```python
# Proxy constraint (Direct method, all DOFs locked)
proxy = create_proxy_connector(
    model, name, in_frame, in_pos, azimuth,
    stiffness_matrix=matrix,  # Optional - proxies are rigid
    damping_matrix=matrix
)

# Properties: SolutionMethod="Direct", DOFFree=['No']*6
```

#### `create_floater_flex_constraint()`
```python
# FloaterFlex rotational constraint (Rx DOF only)
flex_conn = create_floater_flex_constraint(
    model, name, in_frame, in_pos,
    stiffness_matrix, damping_matrix
)

# Properties: SolutionMethod="Indirect", DOFFree=[No,No,No,Yes,No,No]
```

### Complex Constraint Systems

#### `double_constraint_connectors_floaterflex()`
```python
# Complete floater flexibility constraint system
double_constraint_connectors_floaterflex(
    model, n_floaters_x, n_floaters_y,
    IC_x_short, IC_y_short, IC_x_long, IC_y_long, gap_size,
    stiffness_ps_sb, stiffness_fr_af, stiffness_floater, 
    damping_matrix, damping_matrix_floater, 
    verbose=True
)

# Creates for 23×8 farm:
# - 368 FloaterFlex constraints (Rx_FR, Rx_AF per floater)
# - 368 Proxy buoys (1 per flex constraint)  
# - 1,288 Constraint connectors (PS, FR, SB, AF connections)
# Total: 2,024 constraint objects
```

#### `create_mode9_floaterflex_farm()`
```python
# Mode 9 polynomial constraint system with VDS
mode9_info = create_mode9_floaterflex_farm(
    model, polynomial_mode, n_floaters_x, n_floaters_y,
    IC_x_short, IC_y_short, IC_x_long, IC_y_long, gap_size,
    stiffness_matrices, damping_matrices
)

# Returns mode9_info
{
    'vds_fr_af': 'Variable_Data_Source_FR_AF_Mode9',
    'vds_ps_sb': 'Variable_Data_Source_PS_SB_Mode9',
    'grid_size': '23x8',
    'total_floaters': 184,
    'polynomial_mode': 'up_to_3rd_order'
}
```

## Damping Values Reference

### RX_AF and RX_FR Damping Sources

**Question**: "Where do damping values for RX_AF and RX_FR come from?"

**Answer**: From `constraint_systems.get_default_floaterflex_stiffness_matrices()`

```python
# Standard damping
matrices = get_default_floaterflex_stiffness_matrices()
rx_af_damping = matrices['damping_matrix_floater'][3,3]  # Diagonal element [3,3]
rx_fr_damping = matrices['damping_matrix_floater'][3,3]  # Same value for both

# Enhanced 5xx damping
matrices_5xx = get_custom_5xx_damping_matrices() 
rx_enhanced = matrices_5xx['damping_matrix_floater'][3,3]  # = 15.0

# Values
standard_rx_damping = 1.0    # Default value
enhanced_rx_damping = 15.0   # 5xx series value

# Production damping (used in create_project_batch.py)
production_cx = 50.0    # X-direction velocity damping (N*s/m)
production_cy = 50.0    # Y-direction velocity damping (N*s/m)  
production_cz = 125.0   # Z-direction velocity damping (N*s/m)
```

### Calibration Workflow

**Mode 9 Calibration Sources**:
1. **FEM Data**: From `02_Pre_Processing/Constraint model fitting/`
2. **Polynomial Coefficients**: In `mode9_config.py`
3. **Validation**: R² values for each polynomial function
4. **Surface Analysis**: `mode9_surface_vs_fem.py` comparison plots

**Calibration Plans**: Located in constraint system markdown documentation
- Mode 10: Refined stiffness calibration
- Mode 11: Advanced damping matrices
- Mode 12: Frequency-dependent behavior
- Mode 13: Ultimate limit state physics

## IC Connection Point Configuration

### Standard Farm Geometry (23×8)
```python
# From farm_config.py
IC_X_SHORT = 4.97         # FR-AF connection X (m) = FLOATER_LENGTH/2
IC_Y_SHORT = 0.93         # FR-AF connection Y (m) = FLOATER_WIDTH/2 - 0.24
IC_X_LONG = 4.73          # PS-SB connection X (m) = FLOATER_LENGTH/2 - 0.24  
IC_Y_LONG = 1.17          # PS-SB connection Y (m) = FLOATER_WIDTH/2

# Derived from
FLOATER_LENGTH = 9.94     # m
FLOATER_WIDTH = 2.34      # m  
IC_CORNER_OFFSET = 0.24   # m (distance from corner to IC point)
GAP_SIZE = 0.3           # m (between floaters)
```

### Connection Types and Positions
```python
# PS-SB connections (long side, port-starboard)
ps_sb_connections = {
    'direction': 'X-direction (longitudinal)',
    'positions': [(-IC_X_LONG, ±IC_Y_LONG, 0)],  # ± for dual connections
    'stiffness_matrix': 'stiffness_ps_sb',
    'count_per_connection': 2  # PS_1, PS_2, SB_1, SB_2
}

# FR-AF connections (short side, fore-aft)  
fr_af_connections = {
    'direction': 'Y-direction (transverse)',
    'positions': [(±IC_X_SHORT, -IC_Y_SHORT, 0)], # ± for dual connections
    'stiffness_matrix': 'stiffness_fr_af', 
    'count_per_connection': 2  # FR_1, FR_2, AF_1, AF_2
}

# FloaterFlex connections (rotational)
floater_flex = {
    'dof_free': [False, False, False, True, False, False],  # Rx only
    'positions': 'Floater connection points',
    'stiffness_matrix': 'stiffness_floater'
}
```

## Model Availability and Validation

### Mode 9 Availability Check
```python
# Check if Mode 9 is available
from constraint_systems import is_mode9_available
if is_mode9_available():
    # Mode 9 and 9B functionality is available
    available_modes = get_mode9_polynomial_modes()
    # Returns: ["2nd_order_max", "up_to_3rd_order"]
else:
    # Fall back to basic constraints
    print("Mode 9 not available - use basic FloaterFlex constraints")
```

### Constraint Model Validation
```python
# Validate Mode 9 polynomial coefficients
from mode9_config import validate_coefficients
is_valid, warnings = validate_coefficients("up_to_3rd_order")
if not is_valid:
    for warning in warnings:
        print(f"Warning: {warning}")

# Validate specific function
is_valid, warnings = validate_coefficients("up_to_3rd_order", "kz")
```

## Common Error Solutions

### "Model creation failed with spring/constraint conflict"
**Solution**: Use `remove_existing_springs=True` 
```python
# Clean existing springs before creating constraints
created_files = create_floaterflex_constraint_farm(
    input_dat_file=noic_file,
    output_folder=output_dir,
    remove_existing_springs=True  # Removes Link objects
)
```

### "Mode 9 not available"
**Check**: 
1. `mode9_config.py` in `01_Utility_functions/`
2. `mode9_constraints.py` in `02_Pre_Processing/Orcaflex_API_modelcreator/`
3. Import errors in constraint_systems.py

### "Invalid polynomial mode"
**Available modes**: `["2nd_order_max", "up_to_3rd_order"]`
```python
# Check available modes
from mode9_config import AVAILABLE_POLYNOMIAL_MODES
print(f"Available: {AVAILABLE_POLYNOMIAL_MODES}")
```

## Constraint Physics Summary

### Basic FloaterFlex
- **Matrix Type**: Linear 6×6 stiffness and damping
- **DOF**: Rx free, all others constrained
- **Coupling**: None (linear superposition)
- **Performance**: Fast, stable, suitable for most studies

### Mode 9 Polynomial  
- **Matrix Type**: Polynomial functions with cross-coupling
- **DOF**: Full 6-DOF nonlinear behavior
- **Coupling**: Rotation-force, displacement coupling
- **Performance**: High-fidelity, computationally intensive

### Mode 9B Velocity
- **Matrix Type**: Mode 9 + velocity damping terms
- **DOF**: Full 6-DOF + velocity-dependent damping
- **Coupling**: Mode 9 + velocity terms (cz=5.0 vertical)
- **Performance**: Enhanced damping for dynamic stability

### Enhanced 5xx Damping
- **Matrix Type**: Basic matrices + enhanced damping
- **DOF**: Rx free with enhanced rotational damping
- **Coupling**: Linear + enhanced damping coefficients  
- **Performance**: Improved stability for specific studies

## Integration with Calibration System

### FEM-OrcaFlex Validation Pipeline
1. **FEM Analysis**: Generate displacement-force data
2. **Polynomial Fitting**: Fit coefficients with R² validation  
3. **Surface Comparison**: `mode9_surface_vs_fem.py` validation
4. **OrcaFlex VDS**: Generate SymPy scripts for constraint creation
5. **Farm Integration**: Use in `create_mode9_floaterflex_farm()`

### Performance Data
- **kz function**: R² = 0.9994 (3rd order optimal)
- **kry function**: R² = 1.0000 (2nd order optimal)
- **kzry coupling**: R² = 0.9997 (2nd order optimal)
- **kx function**: R² = 0.9997 (1st order by requirement)

## Constraint Solution Methods

OrcaFlex provides two mathematically distinct ways to solve constraint equations:

### Direct Method
- Constraint equations enforced explicitly via coordinate mappings — satisfied exactly (up to machine precision)
- Compatible with explicit time domain integration and modal analysis
- Supports **rotational winding** for single free rotational DOF
- Can be slow when many constraints are chained (widespread Jacobian couplings)
- **Double-sided connections are NOT possible**

### Indirect Method (Lagrange Multipliers)
- Constraint equations solved implicitly via Lagrange multipliers — satisfied up to solver tolerance
- Generally more computationally efficient, especially for chained constraints
- **Enables double-sided connections** (required for closing circular connection loops)
- More prone to convergence problems; indeterminate systems may need Jacobian perturbation factor
- Incompatible with explicit integration, modal analysis, and rotational winding

### Farm Usage
| Connection Type | Solution Method | Why |
|----------------|-----------------|-----|
| Proxy connectors | Direct | Rigid connections, double-sided not needed |
| FloaterFlex constraints | Indirect | Rx DOF free, rotational flexibility |
| Mode 9/9B/E constraints | Indirect + Python VDS | Polynomial physics via SymPy scripts |

## Quick Reference

**For basic constraints** → `get_default_floaterflex_stiffness_matrices()`

**For enhanced damping** → `get_custom_5xx_damping_matrices()` + `custom_damping_5xx=True`

**For Mode 9 physics** → `create_mode9_floaterflex_farm()` with polynomial_mode

**For Mode 9B velocity** → Mode 9 + case_pattern "xx6" or "6yz"

**For RX damping values** → `matrices['damping_matrix_floater'][3,3]`

## Cross-References

- [[synthesis/constraint-systems.md|Wiki: Constraint Systems]] — full model taxonomy, FEM-OrcaFlex validation pipeline
- [[orcaflex/entities/Constraint.md|Wiki: Constraint Entity]] — Direct vs Indirect solution methods, double-sided connections, stiffness specification
- Skill: `floaterflex-farm-creator` — farm creation workflows using these constraint systems
- Skill: `orcfxapi-reference` — OrcFxAPI method signatures for Constraint objects
- Skill: `orcfxapi-udr` — UDRs measuring constraint forces and displacements