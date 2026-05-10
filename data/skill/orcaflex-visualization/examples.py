#!/usr/bin/env python3
"""
OrcaFlex Visualization Skill - Usage Examples

This file demonstrates the various capabilities of the orcaflex-visualization skill
with practical examples based on the existing codebase workflows.

Examples include:
1. Quick visualization functions
2. Contour plot creation and styling
3. Polar plot comparisons
4. Batch processing workflows
5. Coordinated visualization
6. OrcaFlex model integration

Author: AI Assistant
Date: March 2026
"""

import sys
from pathlib import Path

# Add skill to path
current_dir = Path(__file__).parent
sys.path.append(str(current_dir))

from orcaflex_visualization import (
    VisualizationManager,
    ContourPlotStyler,
    PolarPlotStyler,
    SharedStyleConfig,
    quick_styled_contour,
    quick_styled_polar,
    quick_polar_comparison_from_csvs
)

# =============================================================================
# EXAMPLE 1: QUICK VISUALIZATION FUNCTIONS
# =============================================================================

def example_quick_functions():
    """Demonstrate quick visualization functions for rapid prototyping."""
    print("="*60)
    print("EXAMPLE 1: Quick Visualization Functions")
    print("="*60)
    
    # Example CSV path (adjust to your actual data)
    csv_path = r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case003_WD23.8_Hs4_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex_bending_stress_results.csv"
    
    print("\n1.1 Quick Styled Contour Plot:")
    print("-" * 30)
    try:
        plot_path = quick_styled_contour(csv_path, preset='word_compatible')
        print(f"Contour plot saved to: {plot_path}")
    except FileNotFoundError:
        print("CSV file not found - adjust path for your system")
    
    print("\n1.2 Quick Styled Polar Plot:")
    print("-" * 30)
    wave_directions = [0, 15, 30, 45, 60, 75, 90]
    values = [120.5, 135.2, 150.1, 145.8, 140.3, 130.7, 125.9]
    
    plot_path = quick_styled_polar(
        wave_directions=wave_directions,
        values=values,
        title="Max Total Hydro Load",
        preset='presentation'
    )
    print(f"Polar plot saved to: {plot_path}")


# =============================================================================
# EXAMPLE 2: CONTOUR PLOT STYLING
# =============================================================================

def example_contour_styling():
    """Demonstrate advanced contour plot styling capabilities."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Contour Plot Styling")
    print("="*60)
    
    import numpy as np
    
    print("\n2.1 Custom Contour Plot from Matrix:")
    print("-" * 35)
    
    # Create sample data matrix (8 rows x 23 columns for offshore wind array)
    np.random.seed(42)
    m, n = 8, 23
    data_matrix = np.random.rand(m, n) * 150 + 50  # Bending stress range
    
    # Different presets
    presets = ['word_compatible', 'presentation', 'publication']
    
    for preset in presets:
        styler = ContourPlotStyler(preset)
        
        fig, ax = styler.create_styled_contour_plot(
            data_matrix=data_matrix,
            title="Bending Stress Distribution",
            subtitle="Case001_Hs4.0_Tp6.25_Wdir000",
            colorbar_label="Stress [MPa]",
            output_path=f"example_contour_{preset}.png"
        )
        print(f"Created {preset} contour plot")
    
    print("\n2.2 CSV-based Contour Plot:")
    print("-" * 30)
    
    # Example with CSV processing
    csv_path = r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case003_WD23.8_Hs4_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex_bending_stress_results.csv"
    
    try:
        styler = ContourPlotStyler('word_compatible')
        fig, ax, matrix = styler.create_contour_from_csv(
            csv_path=csv_path,
            value_column="Max_Bending_Stress_MPa",
            title="Bending Stress from CSV"
        )
        print(f"CSV contour plot created with matrix shape: {matrix.shape}")
    except FileNotFoundError:
        print("CSV file not found - adjust path for your system")


# =============================================================================
# EXAMPLE 3: POLAR PLOT COMPARISONS
# =============================================================================

def example_polar_comparisons():
    """Demonstrate multi-line polar plot comparisons."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Polar Plot Comparisons")
    print("="*60)
    
    print("\n3.1 Multi-line Polar Comparison:")
    print("-" * 32)
    
    # Sample data for multiple configurations
    wave_directions = [0, 15, 30, 45, 60, 75, 90]
    
    # Different configuration values
    hkn_values = [120.5, 135.2, 150.1, 145.8, 140.3, 130.7, 125.9]
    cob_1h_values = [115.2, 128.9, 144.3, 139.5, 134.1, 124.8, 119.6]
    cob_3h_values = [118.8, 132.1, 147.9, 142.7, 137.2, 127.9, 122.3]
    
    values_multi = [hkn_values, cob_1h_values, cob_3h_values]
    line_labels = ["HKN Configuration", "COB 1h", "COB 3h"]
    
    styler = PolarPlotStyler('presentation')
    fig, ax = styler.create_styled_polar_plot(
        wave_directions=wave_directions,
        values=values_multi,
        line_labels=line_labels,
        title="Configuration Comparison",
        subtitle="Hs4.0_Tp6.25 - Max Total Hydro Load",
        radial_label="Load [kN]",
        colormap='multi_line',
        output_path="example_polar_comparison.png"
    )
    print("Multi-line polar comparison created")
    
    print("\n3.2 CSV-based Polar Comparison:")
    print("-" * 32)
    
    # Example CSV paths (adjust for your system)
    csv_paths_hkn = [
        r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case003_WD23.8_Hs4_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex_Total_Hydro_Load_Lz_results.csv",
        r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case013_WD23.8_Hs4_Tp6.25_Wdir015_Cdir000_Cspeed000_constraint_floaterflex_Total_Hydro_Load_Lz_results.csv",
        r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case023_WD23.8_Hs4_Tp6.25_Wdir030_Cdir000_Cspeed000_constraint_floaterflex_Total_Hydro_Load_Lz_results.csv",
    ]
    
    csv_paths_cob = [
        r"C:\01_Simulations\COB_2026\results\spatial_contours\Hs4.0_Tp6.25\Case003_sbd_WD23.8_Hs4.0_Tp6.25_Wdir000_Cdir000_Cspeed000_Total_Hydro_Load_Lz_results.csv",
        r"C:\01_Simulations\COB_2026\results\spatial_contours\Hs4.0_Tp6.25\Case013_sbd_WD23.8_Hs4.0_Tp6.25_Wdir015_Cdir000_Cspeed000_Total_Hydro_Load_Lz_results.csv",
        r"C:\01_Simulations\COB_2026\results\spatial_contours\Hs4.0_Tp6.25\Case023_sbd_WD23.8_Hs4.0_Tp6.25_Wdir030_Cdir000_Cspeed000_Total_Hydro_Load_Lz_results.csv",
    ]
    
    try:
        csv_lines = [csv_paths_hkn, csv_paths_cob]
        labels = ["HKN Configuration", "COB Configuration"]
        
        quick_polar_comparison_from_csvs(
            csv_paths_lines=csv_lines,
            line_labels=labels,
            value_column="Max_Total_Hydro_Load_Lz_kN",
            title="CSV-based Configuration Comparison"
        )
        print("CSV-based polar comparison created")
    except Exception as e:
        print(f"CSV polar comparison failed: {e}")
        print("Adjust CSV paths for your system")


# =============================================================================
# EXAMPLE 4: BATCH PROCESSING WORKFLOWS
# =============================================================================

def example_batch_processing():
    """Demonstrate batch processing capabilities."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Batch Processing Workflows")
    print("="*60)
    
    print("\n4.1 Batch Contour Processing:")
    print("-" * 30)
    
    # Example CSV files for batch processing
    csv_files = [
        r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case003_WD23.8_Hs4_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex_bending_stress_results.csv",
        r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case013_WD23.8_Hs4_Tp6.25_Wdir015_Cdir000_Cspeed000_constraint_floaterflex_bending_stress_results.csv",
        r"C:\01_Simulations\Load assesment\results\spatial_contours\Hs4.0_Tp6.25\Case023_WD23.8_Hs4_Tp6.25_Wdir030_Cdir000_Cspeed000_constraint_floaterflex_bending_stress_results.csv",
    ]
    
    try:
        manager = VisualizationManager('word_compatible')
        results = manager.batch_process_csv_files(
            csv_paths=csv_files,
            plot_type='contour',
            value_column='Max_Bending_Stress_MPa'
        )
        
        print(f"Batch processed {len(results)} files")
        for result in results:
            if 'error' not in result:
                print(f"  Success: {Path(result['csv_path']).name}")
            else:
                print(f"  Failed: {Path(result['csv_path']).name} - {result['error']}")
                
    except Exception as e:
        print(f"Batch processing failed: {e}")
        print("Adjust CSV paths for your system")


# =============================================================================
# EXAMPLE 5: COORDINATED VISUALIZATION
# =============================================================================

def example_coordinated_visualization():
    """Demonstrate coordinated contour and polar plot creation."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Coordinated Visualization")
    print("="*60)
    
    import numpy as np
    
    print("\n5.1 Coordinated Contour and Polar Plots:")
    print("-" * 40)
    
    # Sample data
    np.random.seed(42)
    data_matrix = np.random.rand(8, 23) * 150 + 50
    wave_directions = [0, 15, 30, 45, 60, 75, 90]
    values = [120.5, 135.2, 150.1, 145.8, 140.3, 130.7, 125.9]
    
    manager = VisualizationManager('word_compatible')
    
    contour_data = {
        'matrix': data_matrix,
        'title': 'Bending Stress Contour',
        'subtitle': 'Case001_Hs4.0_Tp6.25_Wdir000',
        'colorbar_label': 'Stress [MPa]'
    }
    
    polar_data = {
        'wave_directions': wave_directions,
        'values': values,
        'line_labels': ['Configuration A'],
        'title': 'Directional Response',
        'subtitle': 'Hs4.0_Tp6.25'
    }
    
    results = manager.create_coordinated_visualization(
        contour_data=contour_data,
        polar_data=polar_data,
        title_prefix="Study Results - ",
        output_folder="coordinated_plots"
    )
    
    print("Coordinated visualization created:")
    if 'contour' in results:
        print("  - Contour plot generated")
    if 'polar' in results:
        print("  - Polar plot generated")


# =============================================================================
# EXAMPLE 6: ORCAFLEX MODEL INTEGRATION
# =============================================================================

def example_orcaflex_integration():
    """Demonstrate OrcaFlex model integration (requires OrcFxAPI)."""
    print("\n" + "="*60)
    print("EXAMPLE 6: OrcaFlex Model Integration")
    print("="*60)
    
    from orcaflex_visualization import OrcaFlexIntegration, ORCAFLEX_AVAILABLE
    
    if not ORCAFLEX_AVAILABLE:
        print("OrcaFlex integration not available - OrcFxAPI not installed")
        return
    
    print("\n6.1 OrcaFlex Model Processing:")
    print("-" * 32)
    
    # Example model path (adjust for your system)
    model_path = r"C:\01_Simulations\Load assesment\Case003_WD23.8_Hs4_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.sim"
    
    try:
        result = OrcaFlexIntegration.process_model_for_visualization(
            model_path=model_path,
            m=8, n=23,  # Floater array dimensions
            t_start=0, t_end=800
        )
        
        print(f"OrcaFlex model processed: {result['case_name']}")
        print(f"Output folder: {result['output_folder']}")
        print(f"Grid dimensions: {result['grid_dimensions']}")
        print(f"Time range: {result['time_range']}")
        
    except FileNotFoundError:
        print("OrcaFlex model file not found - adjust path for your system")
    except Exception as e:
        print(f"OrcaFlex processing failed: {e}")


# =============================================================================
# EXAMPLE 7: ADVANCED STYLING AND PRESETS
# =============================================================================

def example_advanced_styling():
    """Demonstrate advanced styling options and presets."""
    print("\n" + "="*60)
    print("EXAMPLE 7: Advanced Styling and Presets")
    print("="*60)
    
    import numpy as np
    
    print("\n7.1 Different Style Presets:")
    print("-" * 28)
    
    # Sample data
    np.random.seed(42)
    wave_directions = [0, 15, 30, 45, 60, 75, 90]
    values = [120.5, 135.2, 150.1, 145.8, 140.3, 130.7, 125.9]
    
    presets = ['word_compatible', 'presentation', 'publication', 'poster']
    
    for preset in presets:
        print(f"\nCreating {preset} preset polar plot:")
        config = SharedStyleConfig.PRESETS[preset]
        print(f"  Figure size: {config['figsize_cm']}cm")
        print(f"  DPI: {config['dpi']}")
        print(f"  Title font: {config['title_fontsize']}pt")
        
        styler = PolarPlotStyler(preset)
        fig, ax = styler.create_styled_polar_plot(
            wave_directions=wave_directions,
            values=values,
            title=f"{preset.title()} Style Plot",
            output_path=f"example_{preset}_polar.png"
        )
    
    print("\n7.2 Custom Configuration:")
    print("-" * 24)
    
    custom_config = {
        'title_fontsize': 20,
        'colormap': 'plasma',
        'dpi': 200
    }
    
    styler = ContourPlotStyler('word_compatible')
    data_matrix = np.random.rand(8, 23) * 150 + 50
    
    fig, ax = styler.create_styled_contour_plot(
        data_matrix=data_matrix,
        title="Custom Styled Contour",
        custom_config=custom_config,
        output_path="example_custom_contour.png"
    )
    print("Custom styled contour plot created")


# =============================================================================
# MAIN EXECUTION
# =============================================================================

def run_all_examples():
    """Run all examples in sequence."""
    print("OrcaFlex Visualization Skill - Examples")
    print("=" * 70)
    print("Running comprehensive examples...")
    
    try:
        example_quick_functions()
        example_contour_styling()
        example_polar_comparisons()
        example_batch_processing()
        example_coordinated_visualization()
        example_orcaflex_integration()
        example_advanced_styling()
        
        print("\n" + "="*70)
        print("All examples completed successfully!")
        print("Check the current directory for generated plot files.")
        print("="*70)
        
    except Exception as e:
        print(f"\nExample execution failed: {e}")
        print("Adjust file paths and ensure required data files exist.")


if __name__ == "__main__":
    # Run individual examples or all examples
    import sys
    
    if len(sys.argv) > 1:
        example_name = sys.argv[1]
        if example_name == "quick":
            example_quick_functions()
        elif example_name == "contour":
            example_contour_styling()
        elif example_name == "polar":
            example_polar_comparisons()
        elif example_name == "batch":
            example_batch_processing()
        elif example_name == "coordinated":
            example_coordinated_visualization()
        elif example_name == "orcaflex":
            example_orcaflex_integration()
        elif example_name == "styling":
            example_advanced_styling()
        else:
            print(f"Unknown example: {example_name}")
            print("Available examples: quick, contour, polar, batch, coordinated, orcaflex, styling")
    else:
        run_all_examples()