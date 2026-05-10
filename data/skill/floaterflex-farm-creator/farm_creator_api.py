#!/usr/bin/env python3
"""
FloaterFlex Farm Creator API - Claude Code Skill

Complete function inventory and API reference for OrcaFlex constraint farm creation.
This module provides quick access to all farm creation functions and their signatures
without requiring file reads of the full implementation.

Based on analysis of:
- floaterflex_constraint_farm_creator.py (77 reads across sessions)
- farm_model_creator.py (19 reads) 
- farm_config.py (10 reads)
- case_naming.py (12 reads)

@author: Claude Code Skill Generator
"""

import sys
from pathlib import Path
from typing import List, Tuple, Dict, Optional, Union

# Add module paths for importing
FINAL_LIBRARY_ROOT = Path(__file__).parent.parent.parent.parent
sys.path.append(str(FINAL_LIBRARY_ROOT / "01_Utility_functions"))
sys.path.append(str(FINAL_LIBRARY_ROOT / "02_Pre_Processing"))
sys.path.append(str(FINAL_LIBRARY_ROOT / "05_Excecution"))

# =============================================================================
# Core API Function Signatures and Quick Reference
# =============================================================================

class FloaterFlexFarmAPI:
    """
    Complete API reference for FloaterFlex constraint farm creation.
    Provides function signatures, parameter explanations, and common usage patterns.
    """
    
    # Standard farm dimensions (Load Assessment configuration)
    FARM_DIMENSIONS = {
        'N_FLOATERS_X': 23,
        'N_FLOATERS_Y': 8,
        'TOTAL_FLOATERS': 184,
        'FLOATER_LENGTH': 9.94,  # m
        'FLOATER_WIDTH': 2.34,   # m
        'GAP_SIZE': 0.3         # m
    }
    
    # Default file paths and configurations
    DEFAULT_PATHS = {
        'input_dat': r"C:\01_Simulations\Load assesment\Case002_WD23.8_Hs2.5_Tp3.75_Wdir000_Cdir000_Cspeed000_dt0.02_NoIC.dat",
        'output_folder': r"C:\01_Simulations\Load assesment"
    }
    
    # Case pattern and extension mappings
    CASE_PATTERNS = {
        'basic_constraints': ['xx2', 'xx3', 'xx4'],
        'enhanced_damping': ['xx5'],
        'model9_studies': ['xx9', 'xx8', 'xx7'],
        'model9b_velocity': ['xx6', '6yz'],
        'multi_project': ['1x5', '2x7', '3x8'],
        'custom_tp_hs': ['3xy', '4xy']
    }
    
    EXTENSIONS = {
        'constraint_floaterflex': '_constraint_floaterflex',
        'model9': '_model9_sbd',
        'model9b': '_model9b_sbd',
        'mbd': '_mbd',
        'sbd': '_sbd',
        'constraint': '_constraint',
        'basic': ''
    }
    
    # Model type support matrix
    MODEL_SUPPORT_MATRIX = {
        'basic_floaterflex': {
            'function': 'create_floaterflex_constraint_farm',
            'patterns': ['xx2', 'xx3', 'xx4'],
            'extensions': ['constraint_floaterflex', 'sbd', 'mbd'],
            'physics': 'Linear 6x6 matrices, Rx DOF free',
            'typical_usage': 'Standard constraint studies'
        },
        'model9_polynomial': {
            'function': 'create_floaterflex_constraint_farm_mode9',
            'patterns': ['xx9', 'xx8', 'xx7'],
            'extensions': ['_model9_sbd', '_model9'],
            'physics': 'Polynomial constraints, rotation-force coupling',
            'typical_usage': 'High-fidelity nonlinear studies'
        },
        'enhanced_damping': {
            'function': 'create_floaterflex_constraint_farm',
            'patterns': ['xx5'],
            'extensions': ['constraint_floaterflex'],
            'physics': 'RX=15.0, [2,2]=5.0 damping matrices',
            'typical_usage': 'Custom damping studies (5xx series)'
        },
        'parameter_studies': {
            'function': 'create_tp_hs_cases',
            'patterns': ['xx1', '1x0'],
            'extensions': ['constraint_floaterflex'],
            'physics': 'Variable Tp/Hs combinations',
            'typical_usage': 'Parametric wave condition studies'
        }
    }

    @staticmethod
    def get_function_signature(function_name: str) -> Dict:
        """
        Get complete function signature and parameter descriptions.
        
        Args:
            function_name: Name of the farm creation function
            
        Returns:
            Dictionary with signature, parameters, and usage info
        """
        signatures = {
            'create_floaterflex_constraint_farm': {
                'signature': '''create_floaterflex_constraint_farm(
    input_dat_file: str,
    output_folder: str,
    wave_directions: Optional[List[int]] = None,
    case_pattern: str = "xx3",
    extension: str = "constraint_floaterflex",
    hs: float = 4.0,
    tp: float = 6.25,
    wd: float = 23.8,
    remove_existing_springs: bool = True,
    verbose: bool = True,
    custom_damping_5xx: bool = False
) -> List[str]''',
                'description': 'Create OrcaFlex models with basic FloaterFlex constraints for multiple wave directions',
                'parameters': {
                    'input_dat_file': 'Path to base NoIC model file (.dat format)',
                    'output_folder': 'Output directory for generated models',
                    'wave_directions': 'List of wave directions in degrees. Default: [0,15,30,45,60,75,90]',
                    'case_pattern': 'Case numbering pattern (xx2, xx3, xx4, xx5, 1x5, etc.)',
                    'extension': 'File extension type (constraint_floaterflex, mbd, sbd, etc.)',
                    'hs': 'Significant wave height (m)',
                    'tp': 'Peak period (s)',
                    'wd': 'Water depth (m)',
                    'remove_existing_springs': 'Remove existing Link objects before creating constraints',
                    'verbose': 'Print detailed progress information',
                    'custom_damping_5xx': 'Use enhanced damping (RX=15.0, [2,2]=5.0) for 5xx series'
                },
                'returns': 'List of created model file paths',
                'common_usage': '''# Standard wave direction study
created_files = create_floaterflex_constraint_farm(
    input_dat_file=base_file,
    output_folder=output_dir,
    case_pattern="xx3",
    extension="constraint_floaterflex"
)''',
                'read_count': 77  # Times read in session history
            },
            
            'create_floaterflex_constraint_farm_mode9': {
                'signature': '''create_floaterflex_constraint_farm_mode9(
    input_dat_file: str,
    output_folder: str,
    polynomial_mode: str = "up_to_3rd_order",
    wave_directions: Optional[List[int]] = None,
    case_pattern: str = "xx9",
    extension: str = "_model9_sbd",
    hs: float = 4.0,
    tp: float = 6.25,
    wd: float = 23.8,
    remove_existing_springs: bool = True,
    verbose: bool = True
) -> Tuple[List[str], Dict]''',
                'description': 'Create OrcaFlex models with Model 9 polynomial constraint physics',
                'parameters': {
                    'polynomial_mode': '"up_to_3rd_order" (full physics) or "2nd_order_max" (faster)',
                    'case_pattern': 'Model 9 patterns: xx9 (basic), xx8 (parametric), xx7 (comparison)',
                    'extension': 'Model 9 extensions: _model9_sbd, _model9, _model9_sympy_sbd'
                },
                'returns': '(created_files, mode9_info) with VDS info and grid details',
                'common_usage': '''# Model 9 polynomial constraint study
created_files, mode9_info = create_floaterflex_constraint_farm_mode9(
    input_dat_file=base_file,
    output_folder=output_dir,
    polynomial_mode="up_to_3rd_order",
    case_pattern="xx9"
)''',
                'physics': {
                    'up_to_3rd_order': ['kz (R²=0.9994)', 'kry, kzry', 'kx, kxry', 'ky, krx, krz'],
                    '2nd_order_max': ['kz, kry, kzry', 'kx, kxry', 'ky, krx, krz']
                }
            },
            
            'create_tp_hs_cases': {
                'signature': '''create_tp_hs_cases(
    input_dat_file: str,
    tp_values: List[float],
    hs_values: List[float],
    wdir_values: List[float],
    output_folder: Optional[str] = None,
    case_pattern: str = "xx1",
    extension: str = "constraint_floaterflex",
    remove_existing_springs: bool = True,
    verbose: bool = True
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, List[str]]''',
                'description': 'Create models for Tp/Hs parameter studies with custom combinations',
                'returns': '(tp_values, hs_values, wdir_values, output_files)',
                'common_usage': '''# Custom Tp/Hs parameter study
tp_values = [3.75, 4.25, 4.75, 5.25, 5.75, 6.25]
hs_values = [1.37, 1.67, 2.00, 2.36, 2.74, 3.14]
wdir_values = [0] * len(tp_values)

tp_out, hs_out, wdir_out, files = create_tp_hs_cases(
    input_dat_file=base_file,
    tp_values=tp_values,
    hs_values=hs_values,
    wdir_values=wdir_values
)'''
            },
            
            'create_custom_tp_hs_study': {
                'signature': '''create_custom_tp_hs_study(
    input_dat_file: Optional[str] = None,
    output_folder: Optional[str] = None,
    preview_only: bool = False,
    auto_confirm: bool = False
) -> List[str]''',
                'description': 'Create Model 9 constraints for 24-case custom Tp/Hs study (6 seastates × 4 directions)',
                'seastate_data': {
                    2: {'tp': 3.75, 'hs': 1.37},
                    3: {'tp': 4.25, 'hs': 1.67},
                    4: {'tp': 4.75, 'hs': 2.00},
                    5: {'tp': 5.25, 'hs': 2.36},
                    6: {'tp': 5.75, 'hs': 2.74},
                    7: {'tp': 6.25, 'hs': 3.14}
                },
                'case_numbering': 'XYZ format: X=3 (Model 9), Y=direction (0→0, 30→3, 60→6, 90→9), Z=seastate',
                'examples': ['Case 302: Seastate 2, 0°', 'Case 397: Seastate 7, 90°']
            },
            
            'create_custom_tp_hs_study_basic': {
                'signature': '''create_custom_tp_hs_study_basic(
    input_dat_file: Optional[str] = None,
    output_folder: Optional[str] = None,
    preview_only: bool = False,
    auto_confirm: bool = False
) -> List[str]''',
                'description': 'Create Basic FloaterFlex constraints for custom Tp/Hs study (8 seastates × 4 directions)',
                'case_numbering': 'XYZ format: X=4 (Basic), Y=direction, Z=seastate (includes seastates 8-9)',
                'extensions': 'Seastates 8: Tp=6.75, Hs=3.55; Seastate 9: Tp=7.25, Hs=4.00'
            }
        }
        
        return signatures.get(function_name, {})

    @staticmethod
    def get_constraint_configuration(model_type: str = "basic") -> Dict:
        """
        Get constraint configuration details for different model types.
        
        Args:
            model_type: "basic", "model9", "enhanced_damping"
            
        Returns:
            Configuration details including physics and matrices
        """
        configurations = {
            'basic': {
                'constraint_model': 'Basic FloaterFlex with constant stiffness matrices',
                'physics': 'Linear stiffness matrices, rotational flexibility enabled',
                'rx_stiffness': '60 kNm/rad (typical)',
                'details': [
                    'Constant 6x6 stiffness matrices for PS-SB and FR-AF connections',
                    'Rx DOF free on floater constraints (torsional flexibility)',
                    'Standard damping matrices'
                ],
                'functions': ['double_constraint_connectors_floaterflex'],
                'matrix_source': 'get_default_floaterflex_stiffness_matrices()'
            },
            
            'model9': {
                'constraint_model': 'Model 9 Polynomial Constraints',
                'physics': 'FEM-calibrated polynomial coefficients, rotation-force coupling',
                'rx_stiffness': 'Variable (polynomial function of displacement/rotation)',
                'polynomial_modes': {
                    'up_to_3rd_order': [
                        'Active 3rd Order Functions: kz (vertical stiffness, R² = 0.9994)',
                        'Active 2nd Order Functions: kry (rotation-Y), kzry (coupling)',
                        'Active 1st Order Functions: kx (axial), kxry (coupling)',
                        'Constant Functions: ky, krx, krz (from Model 7b)',
                        'SymPy analytical derivatives for computational efficiency'
                    ],
                    '2nd_order_max': [
                        'All polynomial functions limited to maximum 2nd order',
                        'Active 2nd Order Functions: kz, kry, kzry',
                        'Active 1st Order Functions: kx, kxry',
                        'Constant Functions: ky, krx, krz',
                        'Faster computation with reduced polynomial complexity'
                    ]
                },
                'functions': ['create_mode9_floaterflex_farm', 'create_mode9_variable_data_source'],
                'matrix_source': 'Mode 9 polynomial Variable Data Sources (VDS)'
            },
            
            'enhanced_damping': {
                'constraint_model': 'Basic FloaterFlex with Enhanced Damping (5xx series)',
                'physics': 'Custom damping configuration for improved stability',
                'rx_stiffness': '60 kNm/rad (standard stiffness)',
                'damping_config': {
                    'RX_AF_FR': 15.0,
                    'constraint_z': 5.0,
                    'others': 1.0
                },
                'details': [
                    'RX_AF/RX_FR damping: 15.0 diagonal',
                    'Constraint [2,2] damping: 5.0 (Z-direction)',
                    'All other damping: 1.0'
                ],
                'matrix_source': 'get_custom_5xx_damping_matrices()'
            }
        }
        
        return configurations.get(model_type, {})

    @staticmethod
    def get_case_pattern_guide() -> Dict:
        """
        Get complete case pattern selection guide with use cases.
        
        Returns:
            Dictionary mapping patterns to their intended use cases
        """
        return {
            'xx2': {
                'usage': 'Basic constraint studies (alternative to xx3)',
                'wave_mapping': {0: '002', 15: '012', 30: '022', 45: '032', 60: '042', 75: '052', 90: '062'},
                'when_to_use': 'When xx3 already used in campaign'
            },
            'xx3': {
                'usage': 'Standard basic constraint studies (most common)',
                'wave_mapping': {0: '003', 15: '013', 30: '023', 45: '033', 60: '043', 75: '053', 90: '063'},
                'when_to_use': 'Default choice for new constraint studies'
            },
            'xx4': {
                'usage': 'Basic constraint studies (alternative)',
                'wave_mapping': {0: '004', 15: '014', 30: '024', 45: '034', 60: '044', 75: '054', 90: '064'},
                'when_to_use': 'When xx2 and xx3 already used'
            },
            'xx5': {
                'usage': 'Enhanced damping studies (5xx series)',
                'wave_mapping': {0: '005', 15: '015', 30: '025', 45: '035', 60: '045', 75: '055', 90: '065'},
                'when_to_use': 'Custom damping with RX=15.0, [2,2]=5.0',
                'special': 'Requires custom_damping_5xx=True parameter'
            },
            'xx9': {
                'usage': 'Model 9 polynomial constraint studies',
                'wave_mapping': {0: '009', 15: '019', 30: '029', 45: '039', 60: '049', 75: '059', 90: '069'},
                'when_to_use': 'Model 9 basic studies with full polynomial physics'
            },
            'xx8': {
                'usage': 'Model 9 parametric studies',
                'wave_mapping': {0: '008', 15: '018', 30: '028', 45: '038', 60: '048', 75: '058', 90: '068'},
                'when_to_use': 'Model 9 parameter sensitivity studies'
            },
            'xx7': {
                'usage': 'Model 9 vs Basic comparison studies',
                'wave_mapping': {0: '007', 15: '017', 30: '027', 45: '037', 60: '047', 75: '057', 90: '067'},
                'when_to_use': 'Comparing Model 9 against basic constraint results'
            },
            'xx6': {
                'usage': 'Model 9B with velocity-dependent damping',
                'wave_mapping': {0: '006', 15: '016', 30: '026', 45: '036', 60: '046', 75: '056', 90: '066'},
                'when_to_use': 'Model 9 with velocity damping improvements'
            },
            '1x5': {
                'usage': 'Multi-project campaign (first-digit = 1)',
                'wave_mapping': {0: '105', 15: '115', 30: '125', 45: '135', 60: '145', 75: '155', 90: '165'},
                'when_to_use': 'When organizing multiple project types in same folder'
            },
            '2x7': {
                'usage': 'Multi-project campaign (first-digit = 2)',
                'wave_mapping': {0: '207', 15: '217', 30: '227', 45: '237', 60: '247', 75: '257', 90: '267'},
                'when_to_use': 'Second project type in multi-project campaign'
            },
            '3xy': {
                'usage': 'Model 9 custom Tp/Hs parameter study (24 cases)',
                'pattern': 'XYZ: X=3, Y=direction digit, Z=seastate',
                'examples': {'302': 'Seastate 2, 0°', '397': 'Seastate 7, 90°'},
                'when_to_use': 'Model 9 with specific 6 seastates × 4 directions'
            },
            '4xy': {
                'usage': 'Basic custom Tp/Hs parameter study (32 cases)',
                'pattern': 'XYZ: X=4, Y=direction digit, Z=seastate',
                'examples': {'402': 'Seastate 2, 0°', '499': 'Seastate 9, 90°'},
                'when_to_use': 'Basic constraints with 8 seastates × 4 directions'
            }
        }

    @staticmethod
    def get_common_error_solutions() -> Dict:
        """
        Get solutions for common questions and error patterns from session history.
        
        Returns:
            Dictionary of questions/errors and their solutions
        """
        return {
            "Is there a function for model 9B?": {
                'solution': 'Use create_floaterflex_constraint_farm_mode9() with case_pattern="xx6"',
                'details': 'Model 9B is Model 9 + velocity-dependent damping',
                'code': '''# Model 9B study
created_files, mode9_info = create_floaterflex_constraint_farm_mode9(
    input_dat_file=base_file,
    output_folder=output_dir,
    case_pattern="xx6",  # Model 9B pattern
    extension="_model9b_sbd"
)'''
            },
            
            "Where do damping values for RX_AF and RX_FR come from?": {
                'solution': 'From constraint_systems.get_default_floaterflex_stiffness_matrices()',
                'details': 'RX damping in damping_matrix_floater[3,3]',
                'code': '''# Get RX damping values
matrices = get_default_floaterflex_stiffness_matrices()
rx_af_damping = matrices['damping_matrix_floater'][3,3]
rx_fr_damping = matrices['damping_matrix_floater'][3,3]  # Same value

# For enhanced 5xx damping
matrices_5xx = get_custom_5xx_damping_matrices()
rx_enhanced = matrices_5xx['damping_matrix_floater'][3,3]  # = 15.0'''
            },
            
            "What case pattern should I use for a new study?": {
                'solution': 'Check what patterns are already used in the output folder',
                'decision_tree': {
                    'Basic constraints': 'xx3 (default), xx2 or xx4 if xx3 used',
                    'Model 9 studies': 'xx9 (default), xx8 for parametric, xx7 for comparison',
                    'Enhanced damping': 'xx5 with custom_damping_5xx=True',
                    'Multi-project': '1x5, 2x7, 3x8 etc.',
                    'Custom Tp/Hs': '3xy (Model 9), 4xy (Basic)'
                }
            },
            
            "Model creation failed with spring/constraint conflict": {
                'solution': 'Set remove_existing_springs=True to clean model first',
                'details': 'NoIC models may have residual spring objects',
                'code': '''# Clean solution
created_files = create_floaterflex_constraint_farm(
    input_dat_file=noic_file,
    output_folder=output_dir,
    remove_existing_springs=True  # Clean springs first
)'''
            },
            
            "Which extension should I use?": {
                'solution': 'Depends on analysis type and downstream processing',
                'guide': {
                    'constraint_floaterflex': 'Standard constraint studies (most common)',
                    '_model9_sbd': 'Model 9 polynomial physics',
                    'sbd': 'Single-body diffraction analysis',
                    'mbd': 'Multi-body diffraction analysis',
                    'constraint': 'Generic constraint (legacy)'
                }
            },
            
            "How many constraint objects will be created?": {
                'solution': 'For 23×8 farm: 2,024 total constraint objects',
                'breakdown': {
                    'floaterflex_constraints': 368,
                    'proxy_buoys': 368,
                    'ps_proxies': 322,
                    'fr_proxies': 322,
                    'sb_constraints': 322,
                    'af_constraints': 322
                },
                'code': 'analysis = analyze_constraint_setup()  # Get detailed breakdown'
            }
        }

    @staticmethod
    def validate_parameters(hs: float, tp: float, case_pattern: str, extension: str) -> Tuple[bool, List[str]]:
        """
        Validate farm creation parameters.
        
        Args:
            hs: Significant wave height
            tp: Peak period  
            case_pattern: Case numbering pattern
            extension: File extension
            
        Returns:
            (is_valid, warnings)
        """
        warnings = []
        is_valid = True
        
        # Wave parameter validation
        if not (0.1 <= hs <= 20.0):
            is_valid = False
            warnings.append(f"Hs={hs}m outside valid range [0.1-20.0]")
        
        if not (1.0 <= tp <= 25.0):
            is_valid = False
            warnings.append(f"Tp={tp}s outside valid range [1.0-25.0]")
            
        if hs > 0:
            ratio = tp / hs
            if ratio < 1.5 or ratio > 10:
                warnings.append(f"Tp/Hs ratio {ratio:.1f} may be unrealistic (typical range 2-8)")
        
        # Pattern validation
        all_patterns = sum(FloaterFlexFarmAPI.CASE_PATTERNS.values(), [])
        if case_pattern not in all_patterns:
            is_valid = False
            warnings.append(f"Unknown case pattern '{case_pattern}'. Available: {all_patterns}")
        
        # Extension validation
        if extension not in FloaterFlexFarmAPI.EXTENSIONS:
            warnings.append(f"Extension '{extension}' not in standard list: {list(FloaterFlexFarmAPI.EXTENSIONS.keys())}")
        
        return is_valid, warnings


def quick_reference_guide():
    """
    Print quick reference guide for common farm creation tasks.
    """
    print("="*80)
    print("FLOATERFLEX FARM CREATOR - QUICK REFERENCE")
    print("="*80)
    
    api = FloaterFlexFarmAPI()
    
    print("\n🔧 COMMON FUNCTIONS:")
    print("  create_floaterflex_constraint_farm()           - Basic constraints (most common)")
    print("  create_floaterflex_constraint_farm_mode9()     - Model 9 polynomial physics")
    print("  create_tp_hs_cases()                           - Parameter studies")
    print("  create_custom_tp_hs_study()                    - Model 9 with preset seastates")
    print("  create_custom_tp_hs_study_basic()              - Basic with preset seastates")
    
    print("\n📊 CASE PATTERN QUICK GUIDE:")
    patterns = api.get_case_pattern_guide()
    for pattern, info in list(patterns.items())[:6]:  # Show first 6
        print(f"  {pattern:4} - {info['usage']}")
    
    print("\n🎯 QUICK ANSWERS:")
    errors = api.get_common_error_solutions()
    for question in list(errors.keys())[:3]:  # Show first 3
        print(f"  Q: {question}")
        print(f"     → {errors[question]['solution']}")
    
    print("\n📁 DEFAULT PATHS:")
    print(f"  Input:  {api.DEFAULT_PATHS['input_dat']}")
    print(f"  Output: {api.DEFAULT_PATHS['output_folder']}")
    
    print("\n⚙️  FARM DIMENSIONS:")
    dims = api.FARM_DIMENSIONS
    print(f"  Grid: {dims['N_FLOATERS_X']}×{dims['N_FLOATERS_Y']} = {dims['TOTAL_FLOATERS']} floaters")
    print(f"  Size: {dims['FLOATER_LENGTH']}m × {dims['FLOATER_WIDTH']}m")
    
    print("="*80)


if __name__ == "__main__":
    # Show quick reference when run directly
    quick_reference_guide()
    
    # Example usage
    print(f"\nExample: Get function signature")
    api = FloaterFlexFarmAPI()
    sig = api.get_function_signature('create_floaterflex_constraint_farm')
    print(f"Function: {sig.get('description', 'N/A')}")
    print(f"Read count in sessions: {sig.get('read_count', 'N/A')}")
    
    print(f"\nExample: Validate parameters")
    valid, warnings = api.validate_parameters(4.0, 6.25, "xx3", "constraint_floaterflex")
    print(f"Parameters valid: {valid}")
    if warnings:
        for warning in warnings:
            print(f"  Warning: {warning}")