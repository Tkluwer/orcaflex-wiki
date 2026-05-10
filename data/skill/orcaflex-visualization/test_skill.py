#!/usr/bin/env python3
"""
Test Script for OrcaFlex Visualization Skill

This script tests the core functionality of the orcaflex-visualization skill
with synthetic data to ensure all components work correctly.

Author: AI Assistant  
Date: March 2026
"""

import sys
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import tempfile
import os

# Add skill to path
current_dir = Path(__file__).parent
sys.path.append(str(current_dir))

def test_imports():
    """Test that all skill components can be imported successfully."""
    print("Testing imports...")
    
    try:
        from orcaflex_visualization import (
            SharedStyleConfig,
            ContourPlotStyler,
            PolarPlotStyler,
            CSVDataProcessor,
            VisualizationManager,
            quick_styled_contour,
            quick_styled_polar,
            ORCAFLEX_AVAILABLE
        )
        print("[PASS] All imports successful")
        return True
    except ImportError as e:
        print(f"[FAIL] Import failed: {e}")
        return False

def test_shared_config():
    """Test SharedStyleConfig functionality."""
    print("\nTesting SharedStyleConfig...")
    
    from orcaflex_visualization import SharedStyleConfig
    
    # Test presets exist
    assert 'word_compatible' in SharedStyleConfig.PRESETS
    assert 'presentation' in SharedStyleConfig.PRESETS
    assert 'publication' in SharedStyleConfig.PRESETS
    assert 'poster' in SharedStyleConfig.PRESETS
    print("[PASS] All presets available")
    
    # Test case info extraction
    case_info = SharedStyleConfig.extract_case_info("Case003_WD23.8_Hs4.0_Tp6.25_Wdir000_test.csv")
    assert "Case003" in case_info
    print("[PASS] Case info extraction working")
    
    # Test safe filename
    safe_name = SharedStyleConfig.safe_filename("Test/File\\Name-With:Special*Chars")
    assert "/" not in safe_name and "\\" not in safe_name
    print("[PASS] Safe filename generation working")
    
    return True

def test_contour_styler():
    """Test ContourPlotStyler functionality."""
    print("\nTesting ContourPlotStyler...")
    
    from orcaflex_visualization import ContourPlotStyler
    
    # Create synthetic data
    np.random.seed(42)
    m, n = 8, 23  # Standard offshore wind array
    data_matrix = np.random.rand(m, n) * 150 + 50  # Bending stress range
    
    with tempfile.TemporaryDirectory() as temp_dir:
        # Test different presets
        for preset in ['word_compatible', 'presentation']:
            styler = ContourPlotStyler(preset)
            
            output_path = Path(temp_dir) / f"test_contour_{preset}.png"
            fig, ax = styler.create_styled_contour_plot(
                data_matrix=data_matrix,
                title=f"Test Contour ({preset})",
                subtitle="Test Case",
                colorbar_label="Test [Units]",
                output_path=str(output_path)
            )
            
            assert output_path.exists()
            print(f"[PASS] {preset} contour plot created")
            
            plt.close(fig)  # Clean up
    
    return True

def test_polar_styler():
    """Test PolarPlotStyler functionality."""
    print("\nTesting PolarPlotStyler...")
    
    from orcaflex_visualization import PolarPlotStyler
    
    # Create synthetic data
    wave_directions = [0, 15, 30, 45, 60, 75, 90]
    values_single = [120.5, 135.2, 150.1, 145.8, 140.3, 130.7, 125.9]
    values_multi = [
        [120.5, 135.2, 150.1, 145.8, 140.3, 130.7, 125.9],
        [115.2, 128.9, 144.3, 139.5, 134.1, 124.8, 119.6],
        [118.8, 132.1, 147.9, 142.7, 137.2, 127.9, 122.3]
    ]
    line_labels = ["Config A", "Config B", "Config C"]
    
    with tempfile.TemporaryDirectory() as temp_dir:
        styler = PolarPlotStyler('word_compatible')
        
        # Test single line
        output_path = Path(temp_dir) / "test_polar_single.png"
        fig, ax = styler.create_styled_polar_plot(
            wave_directions=wave_directions,
            values=values_single,
            title="Test Single Line Polar",
            output_path=str(output_path)
        )
        
        assert output_path.exists()
        print("[PASS] Single line polar plot created")
        plt.close(fig)
        
        # Test multi-line
        output_path = Path(temp_dir) / "test_polar_multi.png"
        fig, ax = styler.create_styled_polar_plot(
            wave_directions=wave_directions,
            values=values_multi,
            line_labels=line_labels,
            title="Test Multi-Line Polar",
            colormap='multi_line',
            output_path=str(output_path)
        )
        
        assert output_path.exists()
        print("[PASS] Multi-line polar plot created")
        plt.close(fig)
    
    return True

def test_csv_processor():
    """Test CSVDataProcessor functionality."""
    print("\nTesting CSVDataProcessor...")
    
    from orcaflex_visualization import CSVDataProcessor
    import pandas as pd
    
    # Create synthetic CSV data
    with tempfile.TemporaryDirectory() as temp_dir:
        csv_path = Path(temp_dir) / "Case003_WD23.8_Hs4.0_Tp6.25_Wdir030_test_results.csv"
        
        # Create test CSV
        test_data = {
            'Floater_ID': range(1, 185),  # 8x23 = 184 floaters
            'Row': [i // 23 for i in range(184)],
            'Column': [i % 23 for i in range(184)],
            'Max_Total_Hydro_Load_Lz_kN': np.random.rand(184) * 100 + 50
        }
        
        df = pd.DataFrame(test_data)
        df.to_csv(csv_path, sep=';', index=False)
        
        processor = CSVDataProcessor()
        
        # Test wave direction extraction
        wave_dir = processor.extract_wave_direction_from_csv_path(csv_path)
        assert wave_dir == 30
        print("[PASS] Wave direction extraction working")
        
        # Test max value extraction
        max_val = processor.extract_max_from_csv(csv_path, 'Max_Total_Hydro_Load_Lz_kN')
        assert not np.isnan(max_val)
        print("[PASS] Max value extraction working")
    
    return True

def test_visualization_manager():
    """Test VisualizationManager functionality."""
    print("\nTesting VisualizationManager...")
    
    from orcaflex_visualization import VisualizationManager
    import pandas as pd
    
    manager = VisualizationManager('word_compatible')
    
    # Create synthetic data for coordinated visualization
    np.random.seed(42)
    data_matrix = np.random.rand(8, 23) * 150 + 50
    wave_directions = [0, 15, 30, 45, 60, 75, 90]
    values = [120.5, 135.2, 150.1, 145.8, 140.3, 130.7, 125.9]
    
    with tempfile.TemporaryDirectory() as temp_dir:
        contour_data = {
            'matrix': data_matrix,
            'title': 'Test Contour',
            'subtitle': 'Synthetic Data',
            'colorbar_label': 'Values [Units]'
        }
        
        polar_data = {
            'wave_directions': wave_directions,
            'values': values,
            'line_labels': ['Test Line'],
            'title': 'Test Polar'
        }
        
        results = manager.create_coordinated_visualization(
            contour_data=contour_data,
            polar_data=polar_data,
            title_prefix="Test - ",
            save_both=False  # Don't save for test
        )
        
        assert 'contour' in results
        assert 'polar' in results
        print("[PASS] Coordinated visualization working")
        
        # Clean up figures
        if 'contour' in results:
            plt.close(results['contour']['figure'])
        if 'polar' in results:
            plt.close(results['polar']['figure'])
    
    return True

def test_quick_functions():
    """Test quick convenience functions."""
    print("\nTesting quick functions...")
    
    from orcaflex_visualization import quick_styled_polar
    import pandas as pd
    
    # Test quick polar function
    wave_directions = [0, 30, 60, 90]
    values = [120, 135, 150, 140]
    
    with tempfile.TemporaryDirectory() as temp_dir:
        plot_path = quick_styled_polar(
            wave_directions=wave_directions,
            values=values,
            title="Quick Test Polar",
            output_folder=temp_dir
        )
        
        assert Path(plot_path).exists()
        print("[PASS] Quick polar function working")
    
    return True

def test_error_handling():
    """Test error handling and edge cases."""
    print("\nTesting error handling...")
    
    from orcaflex_visualization import ContourPlotStyler, CSVDataProcessor
    
    # Test with invalid data
    styler = ContourPlotStyler('word_compatible')
    
    # Test with NaN data
    data_with_nans = np.full((8, 23), np.nan)
    data_with_nans[0, 0] = 100  # At least one valid value
    
    try:
        fig, ax = styler.create_styled_contour_plot(
            data_matrix=data_with_nans,
            title="Test NaN Handling"
        )
        plt.close(fig)
        print("[PASS] NaN handling working")
    except Exception as e:
        print(f"[FAIL] NaN handling failed: {e}")
        return False
    
    # Test CSV processor with missing file
    processor = CSVDataProcessor()
    max_val = processor.extract_max_from_csv("nonexistent_file.csv")
    assert np.isnan(max_val)
    print("[PASS] Missing file handling working")
    
    return True

def run_all_tests():
    """Run all tests and report results."""
    print("OrcaFlex Visualization Skill - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("SharedStyleConfig", test_shared_config),
        ("ContourPlotStyler", test_contour_styler),
        ("PolarPlotStyler", test_polar_styler),
        ("CSVDataProcessor", test_csv_processor),
        ("VisualizationManager", test_visualization_manager),
        ("Quick Functions", test_quick_functions),
        ("Error Handling", test_error_handling)
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                failed += 1
                print(f"[FAIL] {test_name} failed")
        except Exception as e:
            failed += 1
            print(f"[FAIL] {test_name} failed with exception: {e}")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("[SUCCESS] All tests passed! Skill is working correctly.")
    else:
        print("[WARNING] Some tests failed. Check the output above for details.")
    
    return failed == 0

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)