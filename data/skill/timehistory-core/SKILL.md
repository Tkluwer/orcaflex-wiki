---
name: timehistory-core
description: High-performance time history extraction engine for OrcaFlex models with static variable catalogs and optimized bulk operations
triggers:
  - time history
  - TimeHistory
  - bulk extraction
  - GetMultipleTimeHistories
  - variable catalog
---

# Time History Core Extraction Skill

High-performance, token-efficient time history extraction engine for OrcaFlex offshore wind simulations. Optimized for speed with static variable catalogs, lazy loading, and bulk operations.

## Key Features

- **🚀 10x Faster**: Static variable catalogs eliminate Excel parsing overhead
- **📊 Bulk Extraction**: Uses `GetMultipleTimeHistories` for maximum efficiency  
- **🧠 Smart Caching**: LRU cache for objects and time periods
- **⚡ Lazy Loading**: Models loaded only when needed
- **🔧 Memory Efficient**: Chunked extraction for large arrays
- **📁 Integration Ready**: Works with existing `simulation-naming` and `organized-output-storage` skills

## Supported Object Types & Variables

### Vessels
- **Motion**: X, Y, Z, Rotation 1-3
- **Dynamics**: Dynamic X/Y/Z, Dynamic Rx/Ry/Rz
- **Forces**: Total hydro forces and moments
- **Loads**: Bending moment/stress governing, Bending stress incl Mx governing, Total Hydro Load Lz
- **Acceleration**: Linear and angular accelerations

### Constraints
- **Forces**: Global/Local connection forces (GX/GY/GZ, Lx/Ly/Lz)
- **Moments**: Global/Local connection moments
- **Displacements**: In-frame dynamic X/Y/Z

### Lines
- **Tension**: Effective tension, Total tension, Wall tension
- **Geometry**: Curvature, Declination, Azimuth, Touchdown X, Touchdown Y, Touchdown Z
- **Forces**: Shear forces, Axial force
- **Moments**: Bending moments, Torque
- **Stress**: Bending stress, Torsion stress, Von Mises Combined Stress

### Buoys
- **Motion**: Position and rotation
- **Forces**: Applied forces and moments

### Structural/Von Mises Variables (Case 5xx extraction set)
These five variables are extracted together for structural assessment:
1. **Von Mises Combined Stress** (MPa)
2. **Bending stress incl Mx governing** (MPa)
3. **Total Hydro Load Lz** (kN)
4. **Torsion moment** (kNm)
5. **Torsion Stress** (MPa)

## Completeness Checking

When extracting time histories for batch campaigns, validate completeness using:

### Time Duration Check
```python
# Standard simulation: t_end should be >= 3600 s (1 hour)
# Extended simulation: t_end >= 10800 s (3 hours)
# If t_end < expected → extraction is incomplete

# CSV column "Time" or sample times from model
t_end = df['Time'].iloc[-1]
if t_end < 3600:
    print(f"WARNING: Incomplete extraction, t_end={t_end}s < 3600s")
```

### Variable Extraction Status Pattern
```python
# check_variable_extraction_status.py pattern
# For each case/seastate combination, verify:
# 1. All 5 multi-variable specs have corresponding CSV files
# 2. Each CSV has t_end >= 3600 s
# 3. Max values are non-zero (sanity check)

# Seastate mapping (used in Case5xx campaigns)
SEASTATE_MAP = {
    2: (1.37, 3.75), 3: (1.67, 4.25), 4: (2.00, 4.75),
    5: (2.37, 5.25), 6: (2.37, 5.75), 7: (2.74, 6.25),
    8: (2.37, 5.75), 9: (2.74, 6.25)
}  # {seastate_num: (Hs, Tp)}
```

## Quick Start Examples

### Basic Extraction
```python
from timehistory_core import TimeHistoryExtractor

# Extract all vessel motions
extractor = TimeHistoryExtractor("model.sim")
data = extractor.quick_vessel_motion()  # All vessels, full motion

# Extract specific vessels  
data = extractor.quick_vessel_motion(['139', '140', '162'])

# Extract constraint forces
forces = extractor.quick_constraint_forces()  # Global coordinates
forces = extractor.quick_constraint_forces(coordinate_system='local')  # Local coordinates
```

### One-Line Extractions
```python
from timehistory_core import quick_extract, extract_array_motion

# Using predefined profiles
quick_extract("model.sim", "array_motion", output_folder="./results")
quick_extract("model.sim", "constraint_analysis", ["Constraint1", "Constraint2"])

# Convenience functions
extract_array_motion("model.sim", ["139", "140"], "./results")
extract_constraint_forces("model.sim", output_folder="./results") 
```

### Bulk Operations
```python
from timehistory_core import TimeHistoryExtractor

extractor = TimeHistoryExtractor("model.sim")

# Bulk extraction with custom variables
data = extractor.extract_bulk(
    obj_type='vessel',
    variables=['X', 'Y', 'Bending moment governing'],
    obj_names=['139', '140', '162']
)

# Extract with spatial specifications (vessel positions)
data = extractor.extract_bulk(
    obj_type='vessel', 
    variables=['X', 'Y', 'Z'],
    obj_names=['139'],
    obj_extra=OrcFxAPI.oeVessel(10, 5, 0)  # Specific vessel position
)
```

## Predefined Extraction Profiles

### Available Profiles
- **`array_motion`**: Full vessel motion analysis (X,Y,Z,Rot1-3)
- **`constraint_analysis`**: Constraint force analysis (GX,GY,GZ forces)
- **`line_loads`**: Line tension analysis
- **`equilibrium_check`**: Basic position analysis (X,Y,Z)
- **`loads_analysis`**: Structural loads and bending analysis

### Using Profiles
```python
# Extract using profile
data = extractor.extract_profile('array_motion', ['139', '140'])

# Batch extraction with profiles
from timehistory_core import batch_extract_motion

model_paths = ["case1.sim", "case2.sim", "case3.sim"] 
results = batch_extract_motion(model_paths, ['139', '140'], "./results")
```

## Advanced Features

### Memory Management
```python
from timehistory_core.bulk_operations import memory_efficient_extraction

# For large arrays - extract in chunks
data = memory_efficient_extraction(
    model, 'vessel', ['X', 'Y', 'Z'], chunk_size=25
)
```

### Spatial Extraction Patterns
```python
from timehistory_core.bulk_operations import constraint_delta_analysis

# Relative motion analysis between floater pairs
floater_pairs = [('139', '140'), ('140', '141')]
IC_positions = [
    {'pos1': [10, 5, 0], 'pos2': [-10, 5, 0]},
    {'pos1': [10, -5, 0], 'pos2': [-10, -5, 0]}
]

deltas = constraint_delta_analysis(model, floater_pairs, IC_positions)
```

### Line Tension at Multiple Positions
```python
from timehistory_core.bulk_operations import line_tension_all_positions

# Extract tensions at start, middle, end of lines
tensions = line_tension_all_positions(
    model, ['Line1', 'Line2'], arc_positions=[0.0, 0.5, 1.0]
)
```

## Variable Catalog System

### Fast Variable Lookup
```python
from timehistory_core.variable_catalog import (
    get_variables_by_object_type, get_common_variables, validate_variables
)

# Get all vessel variables
vessel_vars = get_variables_by_object_type('vessel')

# Get specific category
motion_vars = get_variables_by_object_type('vessel', 'motion')
force_vars = get_variables_by_object_type('constraint', 'forces_global')

# Common variable groups
basic_motion = get_common_variables('basic_motion')  # X, Y, Z
full_motion = get_common_variables('full_motion')    # X,Y,Z,Rot1-3

# Validate variables for object type
valid = validate_variables('vessel', ['X', 'Y', 'InvalidVar'])
# Returns: {'X': True, 'Y': True, 'InvalidVar': False}
```

### Available Categories
```python
from timehistory_core.variable_catalog import get_categories_for_object_type

# See available categories for vessels
categories = get_categories_for_object_type('vessel')
# Returns: ['motion', 'dynamics', 'forces', 'loads', 'acceleration']
```

## Integration with Existing Skills

### Simulation Naming Integration
```python
# Auto-detects simulation parameters for organized output
from simulation_naming import parse_simulation_filename

model_path = "Case103_WD23.8_Hs1.67_Tp4.25_Wdir000_constraint_floaterflex.sim"
params = parse_simulation_filename(model_path)
# Uses wave height/period for organized folder structure
```

### Organized Output Storage
```python
# Automatically organizes results by wave conditions
from organized_output_storage import create_organized_output_folder

model_paths = ["case1.sim", "case2.sim"]
output_folders = create_organized_output_folder(model_paths, "time_series")
# Creates: results/time_series/Hs_X.X_Tp_X.X/ structure
```

## Performance Optimizations

### Static vs Dynamic Variable Loading
```python
# ❌ SLOW - Excel parsing every time
variables = parse_excel_variables("Orcaflex_objects_and_varnames.xlsx")

# ✅ FAST - Static catalog lookup
variables = get_variables_by_object_type('vessel', 'motion')
```

### Bulk vs Individual Extraction  
```python
# ❌ INEFFICIENT - Individual calls
for vessel in vessels:
    x_data = vessel.TimeHistory('X', period)
    y_data = vessel.TimeHistory('Y', period)

# ✅ EFFICIENT - Bulk extraction
data = extractor.extract_bulk('vessel', ['X', 'Y'], vessel_names)
```

### Memory Management for Large Arrays
```python
# ✅ MEMORY EFFICIENT - Chunked processing
data = memory_efficient_extraction(model, 'vessel', variables, chunk_size=25)

# ✅ LAZY LOADING - Model loaded only when needed
extractor = TimeHistoryExtractor("model.sim")  # No model loading yet
data = extractor.extract_bulk(...)  # Model loaded here
```

## Export and Output

### CSV Export with Metadata
```python
# Export with automatic metadata
output_path = extractor.export_csv(data, "vessel_motion.csv", "./results")

# CSV includes:
# - Timestamp
# - Model path  
# - Simulation range
# - Variable descriptions
```

### Peak Analysis
```python
# Fast vectorized peak extraction
peaks = extractor.extract_peaks(data)
# Returns: Max, Min, Max_Abs, Range, Mean, Std for each variable
```

## Commands

When working with time history extraction, I will:

1. **Use static catalogs** for variable lookup (10x faster than Excel)
2. **Apply bulk operations** with `GetMultipleTimeHistories` for efficiency
3. **Organize outputs** using existing `organized-output-storage` skill
4. **Parse filenames** using existing `simulation-naming` skill  
5. **Cache frequently used** objects and time periods
6. **Provide quick workflows** for common extraction patterns

## Migration from Existing Code

### From Individual TimeHistory Calls
```python
# Old approach
x_data = vessel.TimeHistory('X', period)
y_data = vessel.TimeHistory('Y', period) 

# New approach - much faster
data = extractor.quick_vessel_motion([vessel.Name])
```

### From Manual Variable Lists
```python
# Old - hardcoded variables
variables = ['X', 'Y', 'Z', 'Rotation 1', 'Rotation 2', 'Rotation 3']

# New - catalog lookup
variables = get_common_variables('full_motion')
```

### From Excel-Based Variable Management  
```python
# Old - Excel parsing
vars_df = pd.read_excel("Orcaflex_objects_and_varnames.xlsx")

# New - static catalog
variables = get_variables_by_object_type('vessel', 'motion')
```

## Files Structure

```
.claude/skills/timehistory-core/
├── SKILL.md                 # This documentation
├── variable_catalog.py      # Static variable definitions and lookup
├── core_extractor.py        # Main extraction engine with caching
└── bulk_operations.py       # Advanced bulk extraction patterns
```

## Integration with Other Skills

- **`orcfxapi-reference`**: For OrcFxAPI method signatures (TimeHistory, GetMultipleTimeHistories, SpecifiedPeriod, ObjectExtra constructors). See that skill for API details.
- **`simulation-naming`**: Parses filenames to extract Hs, Tp, Wdir for organized output.
- **`organized-output-storage`**: Creates `results/[type]/Hs_X.X_Tp_X.X/` folder hierarchy.
- **`orcaflex-visualization`**: Consumes CSV output for contour plots and polar plots.

## Implementation Notes

- **Based on Final_library analysis**: Patterns from `constraint_method_postprocess.py`, `check_variable_extraction_status.py`, etc.
- **Optimized for offshore wind**: Variable catalogs tailored for marine engineering
- **OrcFxAPI v11.6.1**: Variable names validated against current OrcaFlex version
- **Backward compatible**: Works alongside existing extraction scripts
- **Memory conscious**: Designed for large arrays and long simulations

Module: `E:\Coding\timehistory_core\`

This skill provides the foundation for efficient time history extraction across all Final_library workflows while maintaining compatibility with existing code patterns.

## Cross-References

- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — Stage 2/3 PCA scripts that use bulk TimeHistory extraction
- [[synthesis/udr-system.md|Wiki: UDR System]] — UDR calculation patterns using TimeHistory and GetMultipleTimeHistories
- [[orcaflex/concepts/line-structural-model.md|Wiki: Line Structural Model]] — physical model behind line result variables
- Skill: `orcfxapi-reference` — OrcFxAPI method signatures (TimeHistory, GetMultipleTimeHistories, SpecifiedPeriod)
- Skill: `orcaflex-visualization` — consumes CSV output for contour/polar plots
- Skill: `simulation-naming` — parameter extraction for organized extraction workflows