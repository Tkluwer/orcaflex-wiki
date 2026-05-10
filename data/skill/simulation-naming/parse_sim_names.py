"""
Simulation File Naming Convention Parser

This module provides flexible parsing of simulation filenames to extract
parameters like case number, water depth, wave conditions, and current conditions.
Handles variations in parameter order, decimal formats, and unknown text.
"""

import re
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional, Union
import os


@dataclass
class SimulationParameters:
    """Data class to store parsed simulation parameters."""
    case_number: Optional[int] = None
    water_depth: Optional[float] = None
    significant_wave_height: Optional[float] = None
    peak_period: Optional[float] = None
    wave_direction: Optional[float] = None
    current_direction: Optional[float] = None
    current_speed: Optional[float] = None
    wave_number: Optional[int] = None
    wave_spreading: Optional[float] = None
    analysis_type: Optional[str] = None
    additional_descriptors: List[str] = None
    filename: str = ""
    
    def __post_init__(self):
        if self.additional_descriptors is None:
            self.additional_descriptors = []


def parse_simulation_filename(filename: str) -> SimulationParameters:
    """
    Parse a simulation filename to extract parameters.
    
    Args:
        filename: The simulation filename to parse
        
    Returns:
        SimulationParameters object with extracted values
    """
    # Remove file extension and path
    basename = os.path.basename(filename)
    name_without_ext = os.path.splitext(basename)[0]
    
    # Initialize parameters
    params = SimulationParameters(filename=basename)
    
    # Define regex patterns for each parameter (order independent)
    patterns = {
        'case_number': r'[Cc]ase(\d+)',
        'water_depth': r'WD(\d+[,.]?\d*)',
        'significant_wave_height': r'Hs(\d+[,.]?\d*)',
        'peak_period': r'Tp(\d+[,.]?\d*)',
        'wave_direction': r'Wdir(\d+[,.]?\d*)',
        'current_direction': r'Cdir(\d+[,.]?\d*)',
        'current_speed': r'Cspeed(\d+[,.]?\d*)',
        'wave_number': r'Wn(\d+)',
        'wave_spreading': r'Wspr(?:ead)?(\d+[,.]?\d*)',
        'analysis_type': r'(sbd|mbd)'
    }
    
    # Extract each parameter
    for param_name, pattern in patterns.items():
        match = re.search(pattern, name_without_ext, re.IGNORECASE)
        if match:
            value_str = match.group(1)
            
            # Handle decimal separators (comma to period)
            value_str = value_str.replace(',', '.')
            
            # Convert to appropriate type
            if param_name in ['case_number', 'wave_number']:
                setattr(params, param_name, int(value_str))
            elif param_name == 'analysis_type':
                setattr(params, param_name, value_str.lower())
            else:
                setattr(params, param_name, float(value_str))
    
    # Extract additional descriptors
    # Remove known parameters and extract remaining meaningful words
    cleaned_name = name_without_ext
    for pattern in patterns.values():
        cleaned_name = re.sub(pattern, '', cleaned_name, flags=re.IGNORECASE)
    
    # Remove numbers, underscores, and extract words
    descriptors = []
    words = re.findall(r'[a-zA-Z]+', cleaned_name)
    
    # Filter out common prefixes and keep meaningful descriptors
    meaningful_words = []
    skip_words = {'x', 'case', 'wd', 'hs', 'tp', 'wdir', 'cdir', 'cspeed'}
    
    for word in words:
        if len(word) > 1 and word.lower() not in skip_words:
            meaningful_words.append(word)
    
    params.additional_descriptors = meaningful_words
    
    return params


def validate_parameters(params: SimulationParameters) -> Tuple[bool, List[str]]:
    """
    Validate simulation parameters and return warnings for unusual values.
    
    Args:
        params: SimulationParameters object to validate
        
    Returns:
        Tuple of (is_valid, list_of_warnings)
    """
    warnings = []
    is_valid = True
    
    # Define reasonable ranges
    ranges = {
        'case_number': (1, 999),
        'water_depth': (10, 300),  # meters
        'significant_wave_height': (0.1, 20),  # meters
        'peak_period': (2, 25),  # seconds
        'wave_direction': (0, 360),  # degrees
        'current_direction': (0, 360),  # degrees
        'current_speed': (0, 5),  # m/s
        'wave_number': (1, 50),  # typical range for wave numbers
        'wave_spreading': (1, 100)  # typical range for spreading parameters
    }
    
    for param_name, (min_val, max_val) in ranges.items():
        value = getattr(params, param_name)
        if value is not None:
            if value < min_val or value > max_val:
                warnings.append(f"{param_name}: {value} is outside typical range [{min_val}-{max_val}]")
                is_valid = False
    
    # Check for missing critical parameters
    critical_params = ['case_number', 'water_depth', 'significant_wave_height']
    for param_name in critical_params:
        if getattr(params, param_name) is None:
            warnings.append(f"Missing critical parameter: {param_name}")
    
    # Check for valid analysis types
    if params.analysis_type is not None:
        if params.analysis_type not in ['sbd', 'mbd']:
            warnings.append(f"Unknown analysis type: {params.analysis_type} (expected: sbd or mbd)")
    
    return is_valid, warnings


def format_parameters(params: SimulationParameters, format_type: str = 'dict') -> Union[Dict, str]:
    """
    Format simulation parameters for output.
    
    Args:
        params: SimulationParameters object
        format_type: 'dict', 'string', or 'csv'
        
    Returns:
        Formatted parameters
    """
    if format_type == 'dict':
        return {
            'case_number': params.case_number,
            'water_depth': params.water_depth,
            'significant_wave_height': params.significant_wave_height,
            'peak_period': params.peak_period,
            'wave_direction': params.wave_direction,
            'current_direction': params.current_direction,
            'current_speed': params.current_speed,
            'wave_number': params.wave_number,
            'wave_spreading': params.wave_spreading,
            'analysis_type': params.analysis_type,
            'descriptors': ', '.join(params.additional_descriptors),
            'filename': params.filename
        }
    
    elif format_type == 'string':
        lines = [f"File: {params.filename}"]
        if params.case_number is not None:
            lines.append(f"Case: {params.case_number}")
        if params.water_depth is not None:
            lines.append(f"Water Depth: {params.water_depth} m")
        if params.significant_wave_height is not None:
            lines.append(f"Significant Wave Height: {params.significant_wave_height} m")
        if params.peak_period is not None:
            lines.append(f"Peak Period: {params.peak_period} s")
        if params.wave_direction is not None:
            lines.append(f"Wave Direction: {params.wave_direction}°")
        if params.current_direction is not None:
            lines.append(f"Current Direction: {params.current_direction}°")
        if params.current_speed is not None:
            lines.append(f"Current Speed: {params.current_speed} m/s")
        if params.wave_number is not None:
            lines.append(f"Wave Number: {params.wave_number}")
        if params.wave_spreading is not None:
            lines.append(f"Wave Spreading: {params.wave_spreading}")
        if params.analysis_type is not None:
            lines.append(f"Analysis Type: {params.analysis_type}")
        if params.additional_descriptors:
            lines.append(f"Descriptors: {', '.join(params.additional_descriptors)}")
        
        return '\n'.join(lines)
    
    elif format_type == 'csv':
        return (f"{params.case_number},{params.water_depth},{params.significant_wave_height},"
                f"{params.peak_period},{params.wave_direction},{params.current_direction},"
                f"{params.current_speed},{params.wave_number},{params.wave_spreading},"
                f"{params.analysis_type},\"{'; '.join(params.additional_descriptors)}\","
                f"{params.filename}")
    
    else:
        raise ValueError("format_type must be 'dict', 'string', or 'csv'")


def compare_cases(params_list: List[SimulationParameters]) -> Dict:
    """
    Compare multiple simulation cases and identify differences.
    
    Args:
        params_list: List of SimulationParameters objects
        
    Returns:
        Dictionary with comparison results
    """
    if not params_list:
        return {}
    
    comparison = {
        'total_cases': len(params_list),
        'parameter_ranges': {},
        'unique_descriptors': set(),
        'missing_parameters': {}
    }
    
    # Collect all values for each parameter
    param_values = {
        'case_number': [],
        'water_depth': [],
        'significant_wave_height': [],
        'peak_period': [],
        'wave_direction': [],
        'current_direction': [],
        'current_speed': [],
        'wave_number': [],
        'wave_spreading': [],
        'analysis_type': []
    }
    
    missing_counts = {param: 0 for param in param_values.keys()}
    
    for params in params_list:
        for param_name in param_values.keys():
            value = getattr(params, param_name)
            if value is not None:
                param_values[param_name].append(value)
            else:
                missing_counts[param_name] += 1
        
        comparison['unique_descriptors'].update(params.additional_descriptors)
    
    # Calculate ranges
    for param_name, values in param_values.items():
        if values:
            comparison['parameter_ranges'][param_name] = {
                'min': min(values),
                'max': max(values),
                'count': len(values),
                'unique_values': len(set(values))
            }
    
    comparison['missing_parameters'] = missing_counts
    comparison['unique_descriptors'] = list(comparison['unique_descriptors'])
    
    return comparison


def generate_filename(params: SimulationParameters, template: str = "standard") -> str:
    """
    Generate a standardized filename from parameters.
    
    Args:
        params: SimulationParameters object
        template: Template type ('standard', 'short', 'descriptive')
        
    Returns:
        Generated filename
    """
    if template == "standard":
        parts = []
        if params.case_number is not None:
            parts.append(f"Case{params.case_number:03d}")
        if params.water_depth is not None:
            parts.append(f"WD{params.water_depth}")
        if params.significant_wave_height is not None:
            parts.append(f"Hs{params.significant_wave_height}")
        if params.peak_period is not None:
            parts.append(f"Tp{params.peak_period}")
        if params.wave_direction is not None:
            parts.append(f"Wdir{params.wave_direction:03.0f}")
        if params.current_direction is not None:
            parts.append(f"Cdir{params.current_direction:03.0f}")
        if params.current_speed is not None:
            parts.append(f"Cspeed{params.current_speed}")
        
        if params.additional_descriptors:
            parts.extend(params.additional_descriptors)
        
        return '_'.join(parts)
    
    elif template == "short":
        parts = []
        if params.case_number is not None:
            parts.append(f"C{params.case_number}")
        if params.significant_wave_height is not None:
            parts.append(f"H{params.significant_wave_height}")
        if params.wave_direction is not None:
            parts.append(f"D{params.wave_direction:03.0f}")
        
        return '_'.join(parts)
    
    else:
        raise ValueError("Template must be 'standard', 'short', or 'descriptive'")


# Example usage and testing
if __name__ == "__main__":
    # Test with example filenames
    test_files = [
        "Case107_WD23.8_Hs3.14_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.sim",
        "Case207_WD23.8_Hs3.14_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex_Wn15_Wspread10.sim",
        "Case003_sbd_WD23.8_Hs4.0_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.dat",
        "Case013_WD23.8_Hs4.0_Tp6.25_Wdir015_Cdir000_Cspeed000_mbd.dat",
        "125x125 case01_WD26_Hs7,3_Tp11,5_Wdir22.5_Cdir0_Cspeed1.7_NoQTF_results.csv",
        "Case101_WD23.8_Hs0.8_Tp3.00_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.png"
    ]
    
    parsed_params = []
    for filename in test_files:
        params = parse_simulation_filename(filename)
        parsed_params.append(params)
        
        print(f"\n=== {filename} ===")
        print(format_parameters(params, 'string'))
        
        is_valid, warnings = validate_parameters(params)
        if warnings:
            print("Warnings:")
            for warning in warnings:
                print(f"  - {warning}")
    
    # Compare all cases
    print("\n=== COMPARISON ===")
    comparison = compare_cases(parsed_params)
    for key, value in comparison.items():
        print(f"{key}: {value}")