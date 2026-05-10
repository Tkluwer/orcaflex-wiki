---
name: floaterflex-farm-creator
description: Complete API for creating OrcaFlex constraint farms with floater flexibility - all model types (9, 9B, 10, 11, 12, 13) and configuration patterns
---

# FloaterFlex Farm Creator Skill

Complete API reference and workflow patterns for creating OrcaFlex constraint farms with floater flexibility. This skill covers all constraint models (basic, Model 9, 9B, and parametric studies) with pre-encoded APIs, parameter matrices, and usage patterns.

> **Cross-references**: For OrcFxAPI method signatures (Model, CreateObject, ObjectType, etc.), see the `orcfxapi-reference` skill. For stiffness matrices and constraint physics, see the `constraint-systems` skill.

## Core Farm Creation Functions

### Basic FloaterFlex Constraints

**Main Function**: `create_floaterflex_constraint_farm()`

```python
# Standard wave direction study (most common usage)
created_files = create_floaterflex_constraint_farm(
    input_dat_file=r"C:\...\Case002_WD23.8_Hs2.5_Tp3.75_Wdir000_Cdir000_Cspeed000_dt0.02_NoIC.dat",
    output_folder=r"C:\01_Simulations\Load assesment",
    wave_directions=[0, 15, 30, 45, 60, 75, 90],  # Default if None
    case_pattern="xx3",                             # Case numbering pattern
    extension="constraint_floaterflex",             # File extension
    hs=4.0, tp=6.25, wd=23.8,                     # Wave parameters
    remove_existing_springs=True,                   # Clean model first
    verbose=True                                   # Progress output
)
```

**Key Parameters**:
- `case_pattern`: "xx2", "xx3", "xx4", "xx5", "1x5", "2x7" (determines case numbers)
- `extension`: "constraint_floaterflex", "mbd", "sbd", "constraint", "basic"
- `wave_directions`: Default [0, 15, 30, 45, 60, 75, 90]

### Model 9 Polynomial Constraints

**Main Function**: `create_floaterflex_constraint_farm_mode9()`

```python
# Model 9 polynomial constraint study
created_files, mode9_info = create_floaterflex_constraint_farm_mode9(
    input_dat_file=base_dat_file,
    output_folder=output_dir,
    polynomial_mode="up_to_3rd_order",             # or "2nd_order_max"
    wave_directions=[0, 30, 60, 90],
    case_pattern="xx9",                            # Model 9 pattern
    extension="_model9_sbd",                       # Model 9 extension
    hs=4.0, tp=6.25, wd=23.8,
    remove_existing_springs=True,
    verbose=True
)
```

**Polynomial Modes**:
- `"up_to_3rd_order"`: Full FEM-calibrated physics (kz R²=0.9994, rotation-force coupling)
- `"2nd_order_max"`: Faster computation with 2nd order limit

**Model 9 Info Returned**:
```python
mode9_info = {
    'vds_fr_af': 'Variable_Data_Source_FR_AF_Mode9',
    'vds_ps_sb': 'Variable_Data_Source_PS_SB_Mode9', 
    'grid_size': '23x8',
    'total_floaters': 184,
    'polynomial_mode': 'up_to_3rd_order'
}
```

### Parameter Studies

**Function**: `create_tp_hs_cases()`

```python
# Tp/Hs parameter study with custom combinations
tp_values = [3.75, 4.25, 4.75, 5.25, 5.75, 6.25]
hs_values = [1.37, 1.67, 2.00, 2.36, 2.74, 3.14]
wdir_values = [0] * len(tp_values)

tp_out, hs_out, wdir_out, created_files = create_tp_hs_cases(
    input_dat_file=base_file,
    tp_values=tp_values,
    hs_values=hs_values,
    wdir_values=wdir_values,
    output_folder=output_dir,
    case_pattern="xx1",                            # Different from wave studies
    extension="constraint_floaterflex",
    remove_existing_springs=True,
    verbose=True
)
```

## Model Type Support Matrix

### Available Constraint Models

| Model Type | Function | Case Pattern | Extension | Physics |
|------------|----------|--------------|-----------|---------|
| **Basic FloaterFlex** | `create_floaterflex_constraint_farm()` | xx2, xx3, xx4 | `constraint_floaterflex` | Linear 6x6 matrices, Rx DOF free |
| **Model 9** | `create_floaterflex_constraint_farm_mode9()` | xx9, xx8, xx7 | `_model9_sbd` | Polynomial constraints, rotation-force coupling |
| **Model 9B** | Mode 9 with velocity damping | xx6, 6yz | `_model9b_sbd` | Model 9 + velocity-dependent damping |
| **Model E** | Full 6-DOF FEM-fitted | — | `_modelE` | Fx/Fz polynomial (29 terms, R^2=0.9999) + Mode 9B fallback |
| **Model 10** | Calibrated stiffness study | 1x0 | `_model10` | Refined stiffness calibration |
| **Model 11** | Advanced damping study | 1x1 | `_model11` | Custom damping matrices |
| **Model 12** | Frequency domain | 1x2 | `_model12` | Frequency-dependent behavior |
| **Model 13** | Ultimate limit states | 1x3 | `_model13` | Extreme condition physics |

### Case Numbering Patterns

**Wave Direction Mapping**:
```python
# Standard patterns (xx3 example)
{0: '003', 15: '013', 30: '023', 45: '033', 60: '043', 75: '053', 90: '063'}

# New patterns (1x5 example) 
{0: '105', 15: '115', 30: '125', 45: '135', 60: '145', 75: '155', 90: '165'}

# Custom studies (3xy for Model 9 Tp/Hs)
{0: '302', 30: '332', 60: '362', 90: '392'}  # where 'y' = seastate number
```

**Pattern Selection Guide**:
- `xx2, xx3, xx4`: Basic constraint studies
- `xx5`: Custom damping studies (RX=15.0, [2,2]=5.0)
- `xx9, xx8, xx7`: Model 9 polynomial studies
- `xx6, 6yz`: Model 9B with velocity damping
- `1x5, 2x7`: Multi-project campaign studies

## Farm Configuration

### Standard Farm Geometry
```python
# 23x8 = 184 floaters (Load Assessment standard)
N_FLOATERS_X = 23          # X-direction count
N_FLOATERS_Y = 8           # Y-direction count
FLOATER_LENGTH = 9.94      # m
FLOATER_WIDTH = 2.34       # m
GAP_SIZE = 0.3            # m between floaters
```

### IC Connection Points
```python
IC_X_SHORT = 4.97         # FR-AF connection X (m)
IC_Y_SHORT = 0.93         # FR-AF connection Y (m)
IC_X_LONG = 4.73          # PS-SB connection X (m)
IC_Y_LONG = 1.17          # PS-SB connection Y (m)
```

### Constraint System Components

**Per 184-floater farm**:
- **FloaterFlex constraints**: 368 (2 per floater: Rx_FR, Rx_AF)
- **Proxy buoys**: 368 (1 per flex constraint)
- **PS proxy constraints**: 322 (all except first column × 2)
- **FR proxy constraints**: 322 (all except first row × 2)
- **SB constraint connectors**: 322 (all except last column × 2)
- **AF constraint connectors**: 322 (all except last row × 2)
- **Total constraint objects**: 2,024

## Stiffness Matrix Configurations

### Default FloaterFlex Matrices

```python
# Get from constraint_systems.get_default_floaterflex_stiffness_matrices()
matrices = {
    'stiffness_ps_sb': 6x6_matrix,     # PS-SB connection stiffness
    'stiffness_fr_af': 6x6_matrix,     # FR-AF connection stiffness  
    'stiffness_floater': 6x6_matrix,   # Floater Rx flexibility
    'damping_matrix': 6x6_matrix,      # Proxy damping
    'damping_matrix_floater': 6x6_matrix  # Floater damping
}

# Key values
matrices['stiffness_floater'][3,3]  # Rx stiffness = 60 kNm/rad (typical)
matrices['stiffness_ps_sb'][0,0]    # X stiffness (PS-SB)
matrices['stiffness_fr_af'][1,1]    # Y stiffness (FR-AF)
```

### Custom 5xx Damping Configuration

```python
# For 5xx series with enhanced damping
matrices = get_custom_5xx_damping_matrices()
# RX_AF/RX_FR damping: 15.0 diagonal
# Constraint [2,2] damping: 5.0 (Z-direction)
# All other damping: 1.0
```

### Production Damping Configuration

Used in `create_project_batch.py` for full batch runs:

```python
# Production velocity damping
production_damping = {
    'cx': 50.0,    # X-direction velocity damping (N*s/m)
    'cy': 50.0,    # Y-direction velocity damping (N*s/m)
    'cz': 125.0    # Z-direction velocity damping (N*s/m)
}
```

This is significantly higher than the Mode 9B defaults (cx=0, cy=0, cz=5.0) and is applied to all constraint connectors in the farm.

### Model 9 Polynomial Stiffness

**Mode 9 Active Functions**:
```python
# "up_to_3rd_order" mode
active_functions = {
    '3rd_order': ['kz'],                    # R² = 0.9994
    '2nd_order': ['kry', 'kzry'],          # Rotation-Y, coupling
    '1st_order': ['kx', 'kxry'],          # Axial, coupling
    'constant': ['ky', 'krx', 'krz']       # From Model 7b
}

# "2nd_order_max" mode (faster computation)
active_functions = {
    '2nd_order': ['kz', 'kry', 'kzry'],
    '1st_order': ['kx', 'kxry'],
    'constant': ['ky', 'krx', 'krz']
}
```

## Common Workflows

### 1. Basic Wave Direction Study
```python
# Most common usage - standard basic constraints
created_files = create_floaterflex_constraint_farm(
    input_dat_file=r"C:\01_Simulations\Load assesment\Case002_WD23.8_Hs2.5_Tp3.75_Wdir000_Cdir000_Cspeed000_dt0.02_NoIC.dat",
    output_folder=r"C:\01_Simulations\Load assesment",
    case_pattern="xx3",
    extension="constraint_floaterflex"
    # All other parameters use defaults
)
```

### 2. Model 9 Advanced Physics Study
```python
# High-fidelity polynomial constraint physics
created_files, mode9_info = create_floaterflex_constraint_farm_mode9(
    input_dat_file=base_file,
    output_folder=output_dir,
    polynomial_mode="up_to_3rd_order",
    case_pattern="xx9",
    extension="_model9_sbd"
)
```

### 3. Custom Seastate Parameter Study
```python
# Model 9 with specific Tp/Hs combinations (24 cases)
created_files = create_custom_tp_hs_study(
    input_dat_file=base_file,
    output_folder=output_dir
)
# Creates 3XY numbering: 302, 332, 362, 392, 303, 333... for 6 seastates × 4 directions
```

### 4. Basic Constraint Parameter Study  
```python
# Basic FloaterFlex with specific Tp/Hs combinations
created_files = create_custom_tp_hs_study_basic(
    input_dat_file=base_file,
    output_folder=output_dir
)
# Creates 4XY numbering: 402, 432, 462, 492, 403, 433... for 8 seastates × 4 directions
```

### 5. Enhanced Damping Study (5xx Series)
```python
# Custom damping with RX=15.0, [2,2]=5.0
created_files = create_floaterflex_constraint_farm(
    input_dat_file=base_file,
    output_folder=output_dir,
    case_pattern="xx5",
    extension="constraint_floaterflex",
    custom_damping_5xx=True  # Enables enhanced damping
)
```

## File Extensions and Output Naming

### Standard Extensions
```python
EXTENSIONS = {
    'constraint_floaterflex': '_constraint_floaterflex',
    'mbd': '_mbd',                          # Multi-body diffraction
    'sbd': '_sbd',                          # Single-body diffraction  
    '_model9_sbd': '_model9_sbd',          # Model 9 polynomial
    '_model9': '_model9',                   # Generic Model 9
    'constraint': '_constraint',            # Generic constraint
    'basic': '',                           # No extension
    'dat': ''                              # Raw .dat files
}
```

### Generated Filename Pattern
```python
# Example output filename
"Case003_WD23.8_Hs4.0_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.dat"

# Components
"Case{case_number}_WD{wd}_Hs{hs}_Tp{tp}_Wdir{wdir:03d}_Cdir{cdir:03d}_Cspeed{cspeed:03d}{extension}.dat"
```

## Error Handling and Validation

### Common Issues and Solutions

**1. "Is there a function for model 9B?"**
```python
# Check Mode 9 availability
from constraint_systems import is_mode9_available
if is_mode9_available():
    # Model 9B uses Mode 9 + velocity damping
    # Use case_pattern="xx6" or "6yz" for Model 9B studies
```

**2. "Where do damping values for RX_AF and RX_FR come from?"**
```python
# Default damping
matrices = get_default_floaterflex_stiffness_matrices()
rx_damping = matrices['damping_matrix_floater'][3,3]  # Standard value

# Enhanced 5xx damping  
matrices = get_custom_5xx_damping_matrices()
rx_damping = matrices['damping_matrix_floater'][3,3]  # = 15.0
```

**3. "What case pattern should I use for [specific study]?"**
- New constraint studies: xx3 (or xx2, xx4 if xx3 used)
- Model 9 studies: xx9 (or xx8, xx7 for comparisons)
- Enhanced damping: xx5
- Model 9B velocity: xx6 or 6yz
- Multi-project campaigns: 1x5, 2x7, etc.

### Wave Parameter Validation
```python
# Built-in validation
valid, warnings = validate_wave_parameters(hs=4.0, tp=6.25)
# Checks: 0.1 ≤ Hs ≤ 20.0, 1.0 ≤ Tp ≤ 25.0, reasonable Tp/Hs ratio
```

## Integration Points

### With Existing Skills
- **`simulation-naming`**: Automatic filename parameter extraction
- **`organized-output-storage`**: Structured result organization by wave conditions
- **`constraint-systems`**: Stiffness matrix and constraint physics
- **`codebase-navigation`**: Skill discovery and module status

### With Analysis Workflows
- **Time History Extraction**: Created .dat files ready for `timehistory-core` processing
- **Visualization**: Output files compatible with `orcaflex-visualization` contour/polar plotting
- **Post-Processing**: Integration with constraint analysis and Von Mises stress calculations

## Command Line Interface

### Quick Execution Examples
```bash
# Default Model 9 study
python floaterflex_constraint_farm_creator.py --input base.dat --output ./results

# Basic constraint study  
python floaterflex_constraint_farm_creator.py --mode wave_directions --input base.dat --output ./results

# Custom parameter study
python floaterflex_constraint_farm_creator.py --mode custom_tp_hs_study --input base.dat --output ./results

# Preview only
python floaterflex_constraint_farm_creator.py --input base.dat --output ./results --preview-only
```

## Performance Notes

- **Model Loading**: Base model loaded once, constraint system created once, then wave parameters modified for each direction
- **Token Efficiency**: This skill eliminates 77 redundant file reads of `floaterflex_constraint_farm_creator.py`
- **Memory Management**: Efficient for large 23×8 farms with 2,024 constraint objects
- **File Generation**: Typical 7-direction study creates ~7 files in 2-5 minutes depending on model complexity

## Quick Reference

**For "I want a 9B farm"** → `create_floaterflex_constraint_farm_mode9()` with `case_pattern="xx6"`

**For "Standard wave study"** → `create_floaterflex_constraint_farm()` with `case_pattern="xx3"`

**For "Enhanced damping study"** → `create_floaterflex_constraint_farm()` with `custom_damping_5xx=True`, `case_pattern="xx5"`

**For "Parameter study with custom Tp/Hs"** → `create_custom_tp_hs_study()` (Model 9) or `create_custom_tp_hs_study_basic()`

## Cross-References

- [[synthesis/constraint-systems.md|Wiki: Constraint Systems]] — complete model taxonomy including Model E, damping configurations, case patterns
- [[orcaflex/entities/Constraint.md|Wiki: Constraint Entity]] — Direct vs Indirect solution methods (proxy=Direct, FloaterFlex=Indirect)
- Skill: `constraint-systems` — stiffness matrices, polynomial physics, constraint solution methods
- Skill: `simulation-naming` — case numbering patterns and filename parsing
- Skill: `workflow-overview` — the 3-stage pipeline that consumes generated farm files