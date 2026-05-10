#!/usr/bin/env python3
"""
Organized Output Storage Skill

Intelligent output folder organization system for simulation results.
Auto-detects project types, organizes by wave conditions, and provides
structured result storage across different analysis types.
"""

import os
import sys
from pathlib import Path
from typing import List, Union, Dict, Optional
import logging

# Import simulation naming skill for robust parameter extraction
try:
    sys.path.append(str(Path(__file__).parent.parent / "simulation-naming"))
    from parse_sim_names import parse_simulation_filename as parse_filename_robust
    SIMULATION_NAMING_AVAILABLE = True
except ImportError:
    print("Warning: Simulation naming skill not available. Using fallback parsing.")
    SIMULATION_NAMING_AVAILABLE = False


class OrganizedOutputStorage:
    """
    Intelligent output folder organization system for simulation results.
    """
    
    # Default project mappings - can be extended
    DEFAULT_PROJECT_MAPPINGS = {
        "Load assesment": r"C:\01_Simulations\Load assesment",
        "COB_2026": r"C:\01_Simulations\COB_2026",
        "Complete farm diffraction analysis": r"C:\01_Simulations\Complete farm diffraction analysis",
    }
    
    # Supported result types
    SUPPORTED_RESULT_TYPES = [
        "spatial_contours",
        "polar", 
        "summary_data",
        "time_series",
        "frequency_domain",
        "statistical_analysis",
        "comparison_plots",
        "raw_data"
    ]
    
    def __init__(self, project_mappings: Optional[Dict[str, str]] = None,
                 logger: Optional[logging.Logger] = None):
        """
        Initialize the organized output storage system.
        
        Args:
            project_mappings: Custom project name to path mappings
            logger: Optional logger instance
        """
        self.project_mappings = project_mappings or self.DEFAULT_PROJECT_MAPPINGS.copy()
        self.logger = logger or self._setup_default_logger()
    
    def _setup_default_logger(self) -> logging.Logger:
        """Set up default logger for the storage system."""
        logger = logging.getLogger('OrganizedOutputStorage')
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            logger.setLevel(logging.INFO)
        return logger
    
    def detect_project_from_paths(self, model_paths: List[Union[str, Path]]) -> str:
        """
        Detect project folder based on simulation file paths.
        
        Args:
            model_paths: List of simulation file paths
            
        Returns:
            str: Base project path
        """
        for sim_path in model_paths:
            sim_path_str = str(sim_path)
            for project_key, project_path in self.project_mappings.items():
                if project_key in sim_path_str:
                    self.logger.info(f"Detected project: {project_key} -> {project_path}")
                    return project_path
        
        # Default fallback to first project in mappings
        default_project = list(self.project_mappings.values())[0]
        self.logger.warning(f"No project detected, using default: {default_project}")
        return default_project
    
    def _fallback_parse_filename(self, file_path: Union[str, Path]) -> Dict[str, Optional[float]]:
        """
        Fallback filename parsing when simulation naming skill is unavailable.
        
        Args:
            file_path: Path to simulation file
            
        Returns:
            dict: Extracted parameters with keys 'significant_wave_height', 'peak_period'
        """
        import re
        filename = Path(file_path).name
        
        # Extract Hs and Tp using regex
        hs_match = re.search(r'Hs(\d+(?:\.\d+)?)', filename)
        tp_match = re.search(r'Tp(\d+(?:\.\d+)?)', filename)
        
        return {
            'significant_wave_height': float(hs_match.group(1)) if hs_match else None,
            'peak_period': float(tp_match.group(1)) if tp_match else None
        }
    
    def create_organized_output_folder(self, 
                                     model_paths: List[Union[str, Path]], 
                                     result_type: str = "spatial_contours",
                                     project_path: Optional[str] = None,
                                     custom_subfolder: Optional[str] = None) -> Dict[str, str]:
        """
        Create organized output folder structure aligned with results organization.
        
        Args:
            model_paths: List of simulation file paths
            result_type: Type of results (must be in SUPPORTED_RESULT_TYPES)
            project_path: Override project detection with specific path
            custom_subfolder: Optional custom subfolder name instead of Hs_Tp pattern
            
        Returns:
            dict: Mapping of simulation paths to their organized output folders
        """
        # Validate inputs
        if not model_paths:
            raise ValueError("model_paths cannot be empty")
        
        if result_type not in self.SUPPORTED_RESULT_TYPES:
            raise ValueError(f"result_type '{result_type}' not supported. "
                           f"Supported types: {', '.join(self.SUPPORTED_RESULT_TYPES)}")
        
        # Auto-detect project if not specified
        if project_path is None:
            project_base = self.detect_project_from_paths(model_paths)
        else:
            project_base = project_path
            self.logger.info(f"Using specified project path: {project_base}")
        
        # Create base results path
        results_base = os.path.join(project_base, "results", result_type)
        Path(results_base).mkdir(parents=True, exist_ok=True)
        self.logger.info(f"Created base results directory: {results_base}")
        
        # Organize simulations by wave conditions or custom subfolder
        path_to_output = {}
        
        for sim_path in model_paths:
            try:
                # Use custom subfolder if specified
                if custom_subfolder:
                    output_folder = os.path.join(results_base, custom_subfolder)
                else:
                    # Parse simulation parameters
                    if SIMULATION_NAMING_AVAILABLE:
                        params = parse_filename_robust(sim_path)
                        hs = params.significant_wave_height
                        tp = params.peak_period
                    else:
                        fallback_params = self._fallback_parse_filename(sim_path)
                        hs = fallback_params['significant_wave_height']
                        tp = fallback_params['peak_period']
                    
                    # Create wave condition folder name with correct underscore format
                    if hs is not None and tp is not None:
                        wave_folder = f"Hs_{hs}_Tp_{tp}"
                        output_folder = os.path.join(results_base, wave_folder)
                        self.logger.debug(f"Created wave condition folder: {wave_folder}")
                    else:
                        # Fallback if wave parameters missing
                        output_folder = os.path.join(results_base, "unorganized")
                        self.logger.warning(f"Could not extract wave parameters from {sim_path}, "
                                          f"using unorganized folder")
                
                # Create the folder and validate it's writable
                output_path = Path(output_folder)
                output_path.mkdir(parents=True, exist_ok=True)
                
                # Test write permissions
                test_file = output_path / ".write_test"
                try:
                    test_file.touch()
                    test_file.unlink()
                except PermissionError:
                    self.logger.error(f"No write permission for folder: {output_folder}")
                    raise
                
                path_to_output[str(sim_path)] = str(output_folder)
                self.logger.info(f"Mapped {Path(sim_path).name} -> {output_folder}")
                
            except Exception as e:
                self.logger.error(f"Error processing {sim_path}: {e}")
                # Fallback to generic output folder
                fallback_folder = os.path.join(results_base, "unorganized")
                Path(fallback_folder).mkdir(parents=True, exist_ok=True)
                path_to_output[str(sim_path)] = fallback_folder
        
        self.logger.info(f"Successfully organized {len(path_to_output)} simulation paths")
        return path_to_output
    
    def add_project_mapping(self, project_key: str, project_path: str):
        """
        Add a new project mapping.
        
        Args:
            project_key: Key to search for in simulation paths
            project_path: Base path for the project
        """
        self.project_mappings[project_key] = project_path
        self.logger.info(f"Added project mapping: {project_key} -> {project_path}")
    
    def get_result_types(self) -> List[str]:
        """Get list of supported result types."""
        return self.SUPPORTED_RESULT_TYPES.copy()
    
    def create_result_summary(self, path_mapping: Dict[str, str]) -> str:
        """
        Create a summary of the organized output structure.
        
        Args:
            path_mapping: Output from create_organized_output_folder()
            
        Returns:
            str: Formatted summary string
        """
        if not path_mapping:
            return "No paths organized."
        
        summary_lines = [f"Organized Output Summary ({len(path_mapping)} files):"]
        summary_lines.append("=" * 50)
        
        # Group by output folder
        folder_groups = {}
        for sim_path, output_folder in path_mapping.items():
            if output_folder not in folder_groups:
                folder_groups[output_folder] = []
            folder_groups[output_folder].append(sim_path)
        
        for folder, sim_paths in folder_groups.items():
            summary_lines.append(f"\n[FOLDER] {folder}")
            for sim_path in sim_paths:
                sim_name = Path(sim_path).name
                summary_lines.append(f"   -> {sim_name}")
        
        return "\n".join(summary_lines)


# Convenience functions for backward compatibility and ease of use
def create_organized_output_folder(model_paths: List[Union[str, Path]], 
                                 result_type: str = "spatial_contours",
                                 project_path: Optional[str] = None) -> Dict[str, str]:
    """
    Convenience function that creates an OrganizedOutputStorage instance and 
    calls create_organized_output_folder.
    
    This maintains backward compatibility with the original function signature
    from contour_plot.py.
    """
    storage = OrganizedOutputStorage()
    return storage.create_organized_output_folder(model_paths, result_type, project_path)


def detect_project_from_paths(model_paths: List[Union[str, Path]]) -> str:
    """
    Convenience function for project detection.
    
    Maintains backward compatibility with the original function from contour_plot.py.
    """
    storage = OrganizedOutputStorage()
    return storage.detect_project_from_paths(model_paths)


# Example usage and testing
if __name__ == "__main__":
    # Example usage with sample paths
    sample_paths = [
        r"C:\01_Simulations\COB_2026\Case003_WD23.8_Hs4.0_Tp6.25_Wdir000_Cdir000_Cspeed000_sbd_3h.sim",
        r"C:\01_Simulations\Load assesment\Case107_WD23.8_Hs3.14_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.sim"
    ]
    
    # Create storage instance
    storage = OrganizedOutputStorage()
    
    # Test organization
    try:
        output_mapping = storage.create_organized_output_folder(
            sample_paths, 
            result_type="spatial_contours"
        )
        
        print(storage.create_result_summary(output_mapping))
        
    except Exception as e:
        print(f"Error during testing: {e}")