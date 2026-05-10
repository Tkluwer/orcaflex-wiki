#!/usr/bin/env python3
"""
Test script for organized output storage skill.
Uses actual paths from contour_plot.py to verify functionality.
"""

from organized_storage import OrganizedOutputStorage, create_organized_output_folder

# Test paths from contour_plot.py
cob_sbd_model_paths = [
    r"C:\01_Simulations\COB_2026\Case003_WD23.8_Hs4.0_Tp6.25_Wdir000_Cdir000_Cspeed000_sbd_3h.sim",
    r"C:\01_Simulations\COB_2026\Case043_WD23.8_Hs4.0_Tp6.25_Wdir060_Cdir000_Cspeed000_sbd_3h.sim",
    r"C:\01_Simulations\COB_2026\Case033_WD23.8_Hs4.0_Tp6.25_Wdir045_Cdir000_Cspeed000_sbd_3h.sim",
]

mbd_model_paths = [
    r"C:\01_Simulations\Complete farm diffraction analysis\Case003_WD23.8_Hs4_Tp6.25_Wdir000_Cdir000_Cspeed000_mbd_lc_0.85_constraint_floaterflex.sim",
    r"C:\01_Simulations\Complete farm diffraction analysis\Case023_WD23.8_Hs4_Tp6.25_Wdir030_Cdir000_Cspeed000_mbd_lc_0.85_constraint_floaterflex.sim",
]

sbd_new_range_model_paths = [
    r"C:\01_Simulations\Load assesment\Case102_WD23.8_Hs1.37_Tp3.75_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.sim",
    r"C:\01_Simulations\Load assesment\Case107_WD23.8_Hs3.14_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.sim",
]

def test_organized_storage():
    """Test the organized storage system with various path types."""
    print("=" * 60)
    print("Testing Organized Output Storage Skill")
    print("=" * 60)
    
    storage = OrganizedOutputStorage()
    
    # Test 1: COB_2026 project
    print("\n1. Testing COB_2026 project (spatial_contours):")
    try:
        output_mapping = storage.create_organized_output_folder(
            cob_sbd_model_paths, 
            result_type="spatial_contours"
        )
        print(storage.create_result_summary(output_mapping))
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 2: Complete farm diffraction analysis project  
    print("\n2. Testing Complete farm diffraction analysis project (polar):")
    try:
        output_mapping = storage.create_organized_output_folder(
            mbd_model_paths,
            result_type="polar"
        )
        print(storage.create_result_summary(output_mapping))
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 3: Load assessment project
    print("\n3. Testing Load assesment project (summary_data):")
    try:
        output_mapping = storage.create_organized_output_folder(
            sbd_new_range_model_paths,
            result_type="summary_data" 
        )
        print(storage.create_result_summary(output_mapping))
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 4: Backward compatibility function
    print("\n4. Testing backward compatibility function:")
    try:
        output_mapping = create_organized_output_folder(
            cob_sbd_model_paths,
            result_type="spatial_contours"
        )
        print(f"Backward compatibility test: {len(output_mapping)} paths organized")
        for sim_path, output_folder in output_mapping.items():
            print(f"  {Path(sim_path).name} -> {output_folder}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 5: Mixed projects (should detect first project)
    print("\n5. Testing mixed projects:")
    mixed_paths = cob_sbd_model_paths[:1] + sbd_new_range_model_paths[:1]
    try:
        output_mapping = storage.create_organized_output_folder(
            mixed_paths,
            result_type="comparison_plots"
        )
        print(storage.create_result_summary(output_mapping))
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)
    print("Testing completed!")
    print("=" * 60)

if __name__ == "__main__":
    from pathlib import Path
    test_organized_storage()