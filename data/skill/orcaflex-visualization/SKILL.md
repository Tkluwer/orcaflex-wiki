---
name: orcaflex-visualization
description: Professional visualization system for offshore wind engineering — contour plots, polar plots, multi-line comparisons with publication-ready styling presets
triggers:
  - visualization
  - contour plot
  - polar plot
  - plot styling
  - orcaflex_visualization
---

# OrcaFlex Visualization Skill

Module: `E:\Coding\orcaflex_visualization\`

A comprehensive professional visualization system for offshore wind engineering analysis, providing standardized, publication-ready plots and visualizations.

## Overview

This skill consolidates and enhances visualization capabilities from multiple existing scripts (`contour_plot.py`, `polar_max_from_csv.py`, `orcaflex_visualization_styling_skill.py`) into a unified, professional system optimized for offshore wind engineering workflows.

## Key Features

### 🎨 Professional Styling
- **Multiple Presets**: word_compatible, presentation, publication, poster
- **Word Document Compatibility**: 7.5cm standard width with 300 DPI
- **Consistent Typography**: Professional font sizing and spacing
- **Publication Ready**: High-quality output suitable for technical reports

### 📊 Visualization Types
- **Contour Plots**: Spatial array visualization with proper 4:1 aspect ratios
- **Polar Plots**: Directional data with offshore wind conventions (0° North, clockwise)
- **Multi-line Comparisons**: Professional polar comparisons with distinct styling
- **Coordinated Plots**: Consistent styling across multiple visualization types

### 🔧 Data Integration
- **CSV Processing**: Automated extraction and validation from result files
- **OrcaFlex Models**: Direct .sim file integration (requires OrcFxAPI)
- **Batch Processing**: Handle entire simulation campaigns efficiently
- **Organized Output**: Automatic folder structure aligned with project standards

### 🏗️ Workflow Integration
- **Simulation Naming**: Integration with `simulation-naming` skill for metadata
- **Output Organization**: Integration with `organized-output-storage` patterns
- **Project Detection**: Auto-detect Load assessment, COB_2026, Complete farm projects
- **Wave Condition Grouping**: Automatic Hs_X.X_Tp_X.X folder organization

## Installation & Usage

### Basic Import

```python
from orcaflex_visualization import (
    VisualizationManager,
    ContourPlotStyler, 
    PolarPlotStyler,
    quick_styled_contour,
    quick_styled_polar
)
```

### Quick Functions

```python
# Quick contour plot from CSV
plot_path = quick_styled_contour('bending_stress_results.csv')

# Quick polar plot
wave_dirs = [0, 15, 30, 45, 60, 75, 90]
values = [120, 135, 150, 145, 140, 130, 125]
plot_path = quick_styled_polar(wave_dirs, values, title="Max Hydro Load")
```

## Core Classes

### SharedStyleConfig
Central configuration and utilities for consistent styling across all plots.

**Key Methods:**
- `extract_case_info()` - Parse case information from filenames
- `detect_project_from_paths()` - Auto-detect project folders
- `create_organized_output_folder()` - Create standardized folder structure

**Style Presets:**
- `word_compatible`: 7.5cm, 300 DPI, optimized for Word documents
- `presentation`: 10cm, 150 DPI, larger fonts for presentations  
- `publication`: 8.5cm, 300 DPI, balanced for technical papers
- `poster`: 15cm, 200 DPI, large fonts for poster presentations

### ContourPlotStyler
Professional styling for spatial contour plots of offshore wind arrays.

**Key Features:**
- Proper 4:1 aspect ratio for rectangular floater arrays (8×23 standard)
- Custom title positioning in top-left corner
- Smart colorbar scaling and tick formatting
- Word document compatibility

**Usage:**
```python
styler = ContourPlotStyler('word_compatible')

# From data matrix
fig, ax = styler.create_styled_contour_plot(
    data_matrix=stress_data,
    title="Bending Stress Distribution",
    subtitle="Case001_Hs4.0_Tp6.25_Wdir000", 
    colorbar_label="Stress [MPa]"
)

# From CSV file
fig, ax, matrix = styler.create_contour_from_csv(
    csv_path='stress_results.csv',
    value_column='Max_Bending_Stress_MPa'
)
```

### PolarPlotStyler
Professional styling for directional data visualization with offshore wind conventions.

**Key Features:**
- 0° at top (North), clockwise direction
- 0-90° quadrant limitation for offshore wind analysis
- Multi-line comparison support with distinct colors
- Professional legend and grid formatting

**Usage:**
```python
styler = PolarPlotStyler('presentation')

# Single line
fig, ax = styler.create_styled_polar_plot(
    wave_directions=[0, 30, 60, 90],
    values=[120, 135, 150, 140],
    title="Directional Response"
)

# Multi-line comparison  
values_multi = [hkn_values, cob_values, mbd_values]
labels = ["HKN", "COB", "MBD"]
fig, ax = styler.create_styled_polar_plot(
    wave_directions=wave_dirs,
    values=values_multi,
    line_labels=labels,
    colormap='multi_line'
)
```

### CSVDataProcessor
Enhanced data processing for CSV-based visualization workflows.

**Key Methods:**
- `extract_wave_direction_from_csv_path()` - Parse wave direction from filenames
- `extract_max_from_csv()` - Extract maximum values from CSV columns
- `create_polar_data_from_csvs()` - Process multiple CSV files for polar plots

**Usage:**
```python
processor = CSVDataProcessor()

# Extract polar data from CSV files
polar_data = processor.create_polar_data_from_csvs(
    csv_paths=csv_file_list,
    value_column="Max_Total_Hydro_Load_Lz_kN"
)
```

### VisualizationManager
High-level coordinator for complex visualization workflows.

**Key Capabilities:**
- Coordinated multi-plot creation with consistent styling
- Batch processing of simulation campaigns
- Polar comparison plots from multiple CSV datasets
- Integration with project organization standards

**Usage:**
```python
manager = VisualizationManager('word_compatible')

# Coordinated visualization
results = manager.create_coordinated_visualization(
    contour_data={'csv_path': 'stress.csv'},
    polar_data={'csv_paths': polar_csv_list},
    title_prefix="Study Results - "
)

# Polar comparison
fig, ax = manager.create_polar_comparison_plot(
    csv_paths_lines=[csv_hkn, csv_cob, csv_mbd],
    line_labels=["HKN", "COB", "MBD"],
    value_column="Max_Total_Hydro_Load_Lz_kN"
)

# Batch processing
results = manager.batch_process_csv_files(
    csv_paths=all_csv_files,
    plot_type='contour'
)
```

## OrcaFlex Integration

### OrcaFlexIntegration
Direct integration with OrcaFlex .sim files (requires OrcFxAPI installation).

**Usage:**
```python
from orcaflex_visualization import OrcaFlexIntegration, ORCAFLEX_AVAILABLE

if ORCAFLEX_AVAILABLE:
    result = OrcaFlexIntegration.process_model_for_visualization(
        model_path='simulation.sim',
        m=8, n=23,  # Array dimensions
        t_start=0, t_end=800
    )
```

## Common Workflows

### 1. Single Case Visualization

```python
# Quick contour plot
plot_path = quick_styled_contour(
    'Case003_bending_stress_results.csv',
    preset='word_compatible'
)

# Extract and plot polar data
csv_files = [f'Case{i:03d}_results.csv' for i in [3, 13, 23, 33, 43, 53, 63]]
manager = VisualizationManager()
fig, ax = manager.create_polar_comparison_plot(
    csv_paths_lines=[csv_files],
    line_labels=["Configuration A"],
    title="Directional Response Analysis"
)
```

### 2. Multi-Configuration Comparison

```python
# Compare HKN vs COB configurations
csv_hkn = ['Case003_hkn.csv', 'Case013_hkn.csv', ...]
csv_cob = ['Case003_cob.csv', 'Case013_cob.csv', ...]

manager = VisualizationManager('presentation')
fig, ax = manager.create_polar_comparison_plot(
    csv_paths_lines=[csv_hkn, csv_cob],
    line_labels=["HKN Configuration", "COB Configuration"],
    value_column="Max_Total_Hydro_Load_Lz_kN",
    title="Configuration Comparison Study"
)
```

### 3. Batch Campaign Processing

```python
# Process entire simulation campaign
all_stress_csvs = glob.glob('**/bending_stress_results.csv', recursive=True)

manager = VisualizationManager('publication')
results = manager.batch_process_csv_files(
    csv_paths=all_stress_csvs,
    plot_type='contour',
    value_column='Max_Bending_Stress_MPa'
)

print(f"Processed {len(results)} contour plots")
```

### 4. Coordinated Analysis

```python
# Create both contour and polar for comprehensive analysis
manager = VisualizationManager('word_compatible')

contour_data = {'csv_path': 'Case003_stress.csv'}
polar_data = {'csv_paths': directional_csv_list}

results = manager.create_coordinated_visualization(
    contour_data=contour_data,
    polar_data=polar_data,
    title_prefix="Hs4.0_Tp6.25 Analysis - ",
    output_folder="coordinated_results"
)
```

## Output Organization

The skill automatically creates organized output folders following project standards:

```
C:\01_Simulations\[Project]\results\[result_type]\Hs_X.X_Tp_X.X\
├── contour_plots/
├── polar_plots/  
└── coordinated_plots/
```

**Project Auto-Detection:**
- `Load assesment` → `C:\01_Simulations\Load assesment\results\`
- `COB_2026` → `C:\01_Simulations\COB_2026\results\`  
- `Complete farm diffraction analysis` → `C:\01_Simulations\Complete farm diffraction analysis\results\`

**Wave Condition Grouping:**
- Files are automatically grouped by Hs and Tp values
- Folder naming: `Hs_4.0_Tp_6.25`, `Hs_3.14_Tp_5.75`, etc.

## Style Presets Comparison

| Preset | Width | DPI | Title | Subtitle | Best For |
|--------|-------|-----|--------|----------|----------|
| `word_compatible` | 7.5cm | 300 | 14pt | 10pt | Technical reports |
| `presentation` | 10cm | 150 | 18pt | 14pt | Slide presentations |
| `publication` | 8.5cm | 300 | 16pt | 12pt | Journal papers |
| `poster` | 15cm | 200 | 24pt | 18pt | Conference posters |

## Integration Points

### With Existing Skills
- **`simulation-naming`**: Automatic parameter extraction from filenames
- **`organized-output-storage`**: Consistent folder structure and naming
- **`timehistory-core`**: Future time history visualization integration
- **`codebase-navigation`**: Skill discovery and workflow patterns

### With Existing Scripts
- **`constraint_method_postprocess.py`**: Uses functions for OrcaFlex processing
- **CSV result files**: Direct processing of generated result files
- **Batch workflows**: Integrates with existing simulation campaign patterns

## Error Handling

The skill includes comprehensive error handling:

- **Missing Files**: Graceful degradation with informative messages
- **Invalid Data**: Data validation and fallback processing  
- **OrcaFlex Unavailable**: Optional integration with clear status messages
- **Path Issues**: Robust path handling across Windows systems

## Examples

See `examples.py` for comprehensive usage examples including:

1. **Quick Functions**: Rapid prototyping and simple visualizations
2. **Advanced Styling**: Custom configurations and multiple presets
3. **Polar Comparisons**: Multi-line analysis and CSV processing
4. **Batch Processing**: Campaign-level automation
5. **Coordinated Visualization**: Multi-plot workflows
6. **OrcaFlex Integration**: Direct model processing

## Performance

- **Efficient Processing**: Optimized for large simulation campaigns
- **Memory Management**: Handles multiple large datasets efficiently  
- **Parallel Friendly**: Designed for batch processing workflows
- **Caching**: Smart reuse of processed data where possible

## Multi-Variable Polar Plots from Directory

The `multi_variable_polar_plots_from_csv.py` script creates polar plots comparing 1-hour vs 3-hour simulations across multiple variables. This pattern is used for structural assessment campaigns.

### Key Features
- **Directory scanning**: Discovers CSV files by case pattern and seastate from folder structure
- **1h vs 3h comparison**: Dashed lines (square markers) for 1h, solid lines (circle markers) for 3h
- **Viridis colormap**: Color gradient normalized by Tp value
- **Multi-variable**: Creates separate polar plots for each of the 5 structural variables
- **Auto-grouping**: Groups by seastate where both 1h and 3h data exist

### Variable Name to CSV Mapping
```python
# Display name → CSV filename pattern
VARIABLE_CSV_MAP = {
    "Von Mises Combined Stress": "Von_Mises_Combined_Stress",
    "Bending stress incl Mx governing": "Bending_stress_incl_Mx_governing",
    "Total Hydro Load Lz": "Total_Hydro_Load_Lz",
    "Torsion moment": "Torsion_moment",
    "Torsion Stress": "Torsion_Stress"
}
```

### Usage Pattern
```python
# Scan results directory for CSV files matching pattern
base_1h = Path(r"C:\01_Simulations\Load assesment\results\spatial_contours")
base_3h = Path(r"C:\01_Simulations\Load assesment\results\spatial_contours_3h")

# For each variable, find matching CSVs across seastates
# Extract Max_ column values, group by wave direction
# Plot polar comparison with Tp-based coloring
```

### Folder Structure Expected
```
results/spatial_contours/
├── Hs_1.37_Tp_3.75/    # Seastate 2
│   ├── Case502_..._Von_Mises_Combined_Stress.csv
│   ├── Case512_..._Von_Mises_Combined_Stress.csv  (Wdir=015)
│   └── ...
├── Hs_1.67_Tp_4.25/    # Seastate 3
└── ...
```

## Future Enhancements

- **Interactive Plots**: Plotly integration for dynamic visualization
- **Animation Support**: Time-series visualization capabilities
- **Advanced Statistics**: Statistical analysis and uncertainty quantification
- **Web Interface**: Browser-based visualization dashboard
- **Export Formats**: Additional output formats (SVG, PDF, interactive HTML)

## Dependencies

### Required
- `matplotlib` - Core plotting functionality
- `numpy` - Numerical computations
- `pandas` - Data processing and CSV handling
- `pathlib` - Cross-platform path handling

### Optional
- `OrcFxAPI` - Direct OrcaFlex model integration
- Existing skills: `simulation-naming`, `organized-output-storage`

## Version History

- **v1.0**: Initial consolidation from existing scripts
- **Enhanced styling system** with multiple presets
- **Comprehensive CSV processing** capabilities
- **Professional polar plot** conventions
- **Batch processing** and workflow integration
- **OrcaFlex integration** support

## Author

AI Assistant based on analysis and consolidation of Final_library visualization capabilities.

Date: March 2026

## Cross-References

- [[synthesis/ooe-package.md|Wiki: ooe Package]] — `ooe.viz` subpackage for plot styling and visualization manager
- [[synthesis/udr-system.md|Wiki: UDR System]] — the UDR results visualized in contour/polar plots
- Skill: `timehistory-core` — time history extraction engine producing CSV data consumed by these plots
- Skill: `organized-output-storage` — output folder organization for generated plots
- Skill: `simulation-naming` — parameter extraction for wave condition grouping in plot filenames