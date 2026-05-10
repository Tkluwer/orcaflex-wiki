---
name: organized-output-storage
description: Intelligent output folder organization system for simulation results with project auto-detection and wave condition grouping
triggers:
  - output folder
  - organize results
  - output storage
  - result organization
  - folder structure
---

# Organized Output Storage Skill

This skill provides an intelligent, automated system for organizing simulation output files into a structured folder hierarchy. It auto-detects project types, extracts wave parameters from simulation names, and creates organized result directories following a consistent pattern.

## Key Features

- **🎯 Project Auto-Detection**: Automatically identifies project type from simulation paths
- **📁 Structured Organization**: Creates consistent `results/[type]/Hs_X.X_Tp_X.X/` folder structure
- **🌊 Wave Parameter Extraction**: Uses simulation-naming skill for robust parameter parsing
- **🔧 Flexible Result Types**: Supports multiple analysis output types
- **🛡️ Error Handling**: Graceful fallbacks for edge cases and missing parameters
- **📊 Integration Ready**: Seamlessly works with existing simulation processing workflows

## Supported Result Types

- `spatial_contours` - Contour plots and spatial analysis results
- `polar` - Polar plots and directional analysis 
- `summary_data` - Summary statistics and tabular data
- `time_series` - Time domain analysis results
- `frequency_domain` - Frequency domain analysis results
- `statistical_analysis` - Statistical analysis outputs
- `comparison_plots` - Comparison and overlay plots
- `raw_data` - Raw simulation output data

## Supported Projects

The skill auto-detects these project types:

- **Load assesment** → `C:\01_Simulations\Load assesment\results\`
- **COB_2026** → `C:\01_Simulations\COB_2026\results\`
- **Complete farm diffraction analysis** → `C:\01_Simulations\Complete farm diffraction analysis\results\`

Custom project mappings can be added programmatically.

## Output Folder Structure

```
C:\01_Simulations\[Project]\
└── results\
    └── [result_type]\
        ├── Hs_3.14_Tp_6.25\      # Wave condition grouping
        │   ├── plots\
        │   └── data\
        ├── Hs_4.0_Tp_6.25\
        │   ├── plots\ 
        │   └── data\
        └── unorganized\           # Fallback for unparseable files
```

## Usage Examples

### Basic Usage

```python
from organized_storage import OrganizedOutputStorage

# Create storage instance
storage = OrganizedOutputStorage()

# Organize simulation outputs
model_paths = [
    r"C:\01_Simulations\COB_2026\Case003_WD23.8_Hs4.0_Tp6.25_Wdir000_Cdir000_Cspeed000_sbd_3h.sim",
    r"C:\01_Simulations\COB_2026\Case043_WD23.8_Hs4.0_Tp6.25_Wdir060_Cdir000_Cspeed000_sbd_3h.sim"
]

# Create organized folders
output_mapping = storage.create_organized_output_folder(
    model_paths, 
    result_type="spatial_contours"
)

# Returns: {simulation_path: organized_output_folder}
```

### Advanced Usage

```python
# Custom project mappings
storage = OrganizedOutputStorage()
storage.add_project_mapping("New_Project_2026", r"C:\01_Simulations\New_Project_2026")

# Specify custom project path
output_mapping = storage.create_organized_output_folder(
    model_paths,
    result_type="polar", 
    project_path=r"C:\01_Simulations\Custom_Project"
)

# Use custom subfolder instead of wave conditions
output_mapping = storage.create_organized_output_folder(
    model_paths,
    result_type="summary_data",
    custom_subfolder="all_cases_combined"
)
```

### Backward Compatibility

```python
# Compatible with original contour_plot.py function signature
from organized_storage import create_organized_output_folder

output_folders = create_organized_output_folder(model_paths, result_type="spatial_contours")
```

## Integration with Existing Code

### Replace in existing scripts:

**Before:**
```python
# Old auto_output_folder_helper usage
from auto_output_folder_helper import create_auto_output_folder
output_folder = create_auto_output_folder(model_paths, "RAO_polar_contour")
```

**After:**
```python
# New organized storage
from organized_storage import create_organized_output_folder
output_mapping = create_organized_output_folder(model_paths, "polar")
```

### Update contour plotting workflow:

```python
from organized_storage import OrganizedOutputStorage

# Create storage system
storage = OrganizedOutputStorage()

# Organize outputs by wave conditions  
output_folders = storage.create_organized_output_folder(mbd_model_paths, "spatial_contours")

# Process each simulation
for i, model_path in enumerate(mbd_model_paths):
    caseName = Path(model_path).name
    output_folder = Path(output_folders[model_path])
    
    # Run your analysis functions
    new_Bendingstress_contourplot(model, m, n, t_start, t_end, output_folder, caseName)
    variable_contourplot(model, m, n, t_start, t_end, output_folder, caseName, 
                        "Total Hydro Load Lz", "kN")
```

## Key Methods

### OrganizedOutputStorage Class

- **`create_organized_output_folder()`** - Main organization function
- **`detect_project_from_paths()`** - Auto-detect project type
- **`add_project_mapping()`** - Add custom project mappings
- **`get_result_types()`** - List supported result types
- **`create_result_summary()`** - Generate organization summary

### Convenience Functions

- **`create_organized_output_folder()`** - Backward compatibility wrapper
- **`detect_project_from_paths()`** - Standalone project detection

## Error Handling

The skill provides robust error handling:

- **Missing wave parameters**: Files go to "unorganized" folder
- **Unknown projects**: Uses default project mapping with warning
- **Permission errors**: Validates write permissions before use
- **Parsing failures**: Graceful fallback to basic regex parsing
- **Invalid result types**: Validation with helpful error messages

## Dependencies

- **Required**: `pathlib`, `os`, `sys`, `logging` (standard library)
- **Optional**: `simulation-naming` skill for enhanced parameter parsing
- **Fallback**: Basic regex parsing when simulation-naming unavailable

## Best Practices

### 1. Consistent Result Types
```python
# Use consistent result type names across your workflow
RESULT_TYPES = {
    'contours': 'spatial_contours',
    'polar': 'polar', 
    'summary': 'summary_data'
}
```

### 2. Error Logging
```python
# Set up logging to track organization issues
import logging
logging.basicConfig(level=logging.INFO)

storage = OrganizedOutputStorage()
# Will automatically log project detection and folder creation
```

### 3. Path Validation
```python
# Always check the returned mapping
output_mapping = storage.create_organized_output_folder(model_paths, "polar")
for sim_path, output_folder in output_mapping.items():
    print(f"✓ {Path(sim_path).name} → {output_folder}")
```

### 4. Result Summary
```python
# Generate summary for documentation
output_mapping = storage.create_organized_output_folder(model_paths, "spatial_contours") 
summary = storage.create_result_summary(output_mapping)
print(summary)
# Saves to log or documentation
```

## Migration Guide

### From auto_output_folder_helper.py:

1. **Replace imports:**
   ```python
   # Old
   from auto_output_folder_helper import create_auto_output_folder
   
   # New  
   from organized_storage import create_organized_output_folder
   ```

2. **Update function calls:**
   ```python
   # Old
   output_folder = create_auto_output_folder(model_paths, "RAO_polar")
   
   # New - returns mapping instead of single folder
   output_mapping = create_organized_output_folder(model_paths, "polar")
   ```

3. **Handle multiple outputs:**
   ```python
   # Update loops to use mapping
   for model_path in model_paths:
       output_folder = output_mapping[model_path]
       # Process with specific output folder
   ```

### From contour_plot.py functions:

The skill is designed to be a **drop-in replacement** for the functions in `contour_plot.py`. Simply import and use the same function signatures.

## Commands

When working with simulation outputs, I will automatically:

1. **Organize outputs** by wave conditions using this skill
2. **Detect projects** and create appropriate folder structure  
3. **Validate paths** and handle errors gracefully
4. **Generate summaries** of the organization structure
5. **Integrate seamlessly** with simulation processing workflows

## Implementation Notes

Module: `E:\Coding\.claude\skills\organized-output-storage\organized_storage.py`

- Extracted and enhanced from `contour_plot.py:58-109`
- Maintains backward compatibility with existing workflows
- Integrates with `simulation-naming` skill for parameter extraction
- Follows established project folder conventions
- Designed for extensibility and customization

## Cross-References

- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — project directory structure (`csv_FLO/`, `plt_FLO/`) that output storage mirrors
- [[synthesis/ooe-package.md|Wiki: ooe Package]] — `ooe.io.output_folder` module
- Skill: `simulation-naming` — parameter extraction for wave condition grouping
- Skill: `orcaflex-visualization` — plot generation consuming organized output paths