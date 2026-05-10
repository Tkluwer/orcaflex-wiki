#!/usr/bin/env python3
"""
Utility Functions Map for Final_library
Comprehensive tracking of utility functions - available, missing, duplicated.
"""

from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum

class UtilityStatus(Enum):
    """Status of utility functions in the codebase."""
    AVAILABLE = "available"
    MISSING = "missing" 
    DUPLICATED = "duplicated"
    BROKEN = "broken"

@dataclass
class UtilityFunction:
    """Information about a utility function."""
    name: str
    purpose: str
    status: UtilityStatus
    locations: List[str]
    should_be_in: str
    parameters: List[str]
    return_type: str
    usage_example: str
    dependencies: List[str]

class UtilityFunctionsMap:
    """Complete mapping of utility functions in Final_library."""
    
    def __init__(self):
        self.functions = self._build_function_map()
        self.modules = self._build_module_map()
    
    def find_utility(self, function_name: str) -> Optional[UtilityFunction]:
        """
        Find a utility function by name.
        
        Args:
            function_name: Name of the function to locate
            
        Returns:
            UtilityFunction info or None if not found
        """
        # Direct name match
        if function_name in self.functions:
            return self.functions[function_name]
        
        # Partial name match
        matches = [func for name, func in self.functions.items() 
                  if function_name.lower() in name.lower()]
        return matches[0] if matches else None
    
    def get_utility_status(self, function_name: str) -> Dict[str, any]:
        """Get comprehensive status of a utility function."""
        func = self.find_utility(function_name)
        if not func:
            return {"found": False, "suggestion": "Function not in utility mapping"}
        
        return {
            "found": True,
            "name": func.name,
            "status": func.status.value,
            "locations": func.locations,
            "should_be_in": func.should_be_in,
            "issue_description": self._get_status_description(func),
            "action_needed": self._get_action_needed(func),
            "usage_example": func.usage_example
        }
    
    def list_available_utilities(self) -> List[UtilityFunction]:
        """List all available and working utility functions."""
        return [func for func in self.functions.values() 
                if func.status == UtilityStatus.AVAILABLE]
    
    def list_missing_utilities(self) -> List[UtilityFunction]:
        """List utility functions that should exist but don't."""
        return [func for func in self.functions.values()
                if func.status == UtilityStatus.MISSING]
    
    def list_duplicated_utilities(self) -> List[UtilityFunction]:
        """List utility functions that exist in multiple locations."""
        return [func for func in self.functions.values()
                if func.status == UtilityStatus.DUPLICATED]
    
    def get_import_guidance(self, module_path: str) -> Dict[str, str]:
        """Get import pattern guidance for a specific module."""
        if module_path not in self.modules:
            return {"error": f"Module {module_path} not found in utility mapping"}
        
        module_info = self.modules[module_path]
        return {
            "current_status": module_info["status"],
            "recommended_imports": module_info["recommended_imports"],
            "working_pattern": module_info["working_pattern"],
            "issues": module_info["issues"],
            "examples": module_info["examples"]
        }
    
    def get_foundation_repair_status(self) -> Dict[str, any]:
        """Get comprehensive status of foundation repair needs."""
        available = len(self.list_available_utilities())
        missing = len(self.list_missing_utilities()) 
        duplicated = len(self.list_duplicated_utilities())
        
        repair_tasks = []
        for func in self.list_duplicated_utilities():
            repair_tasks.append({
                "task": f"Consolidate {func.name}",
                "priority": "CRITICAL",
                "locations": func.locations,
                "target": func.should_be_in
            })
        
        for func in self.list_missing_utilities():
            repair_tasks.append({
                "task": f"Create {func.name}",
                "priority": "HIGH",
                "target": func.should_be_in,
                "purpose": func.purpose
            })
        
        return {
            "summary": {
                "available": available,
                "missing": missing, 
                "duplicated": duplicated,
                "completion_percentage": (available / (available + missing + duplicated)) * 100
            },
            "critical_issues": [task for task in repair_tasks if task["priority"] == "CRITICAL"],
            "repair_tasks": repair_tasks,
            "estimated_effort": f"{len(repair_tasks) * 2} developer-days"
        }
    
    def _build_function_map(self) -> Dict[str, UtilityFunction]:
        """Build comprehensive mapping of all utility functions."""
        functions = {}
        
        # AVAILABLE UTILITIES - Working and in use
        functions["DEFAULT_CONFIG"] = UtilityFunction(
            name="DEFAULT_CONFIG",
            purpose="Default configuration for farm creation workflows",
            status=UtilityStatus.AVAILABLE,
            locations=["01_Utility_functions/farm_config.py"],
            should_be_in="01_Utility_functions/farm_config.py",
            parameters=["Configuration dictionary with farm parameters"],
            return_type="Dict[str, any]",
            usage_example="from farm_config import DEFAULT_CONFIG; config = DEFAULT_CONFIG.copy()",
            dependencies=["pathlib"]
        )
        
        functions["generate_case_name"] = UtilityFunction(
            name="generate_case_name",
            purpose="Generate consistent case names for parameter studies",
            status=UtilityStatus.AVAILABLE,
            locations=["01_Utility_functions/case_naming.py"],
            should_be_in="01_Utility_functions/case_naming.py",
            parameters=["wave_direction: int", "pattern: str", "extension: str"],
            return_type="str",
            usage_example="from case_naming import generate_case_name; name = generate_case_name(30, 'xx3', 'mbd')",
            dependencies=["Standard library"]
        )
        
        functions["preview_output_files"] = UtilityFunction(
            name="preview_output_files",
            purpose="Preview file creation without actually creating files",
            status=UtilityStatus.AVAILABLE,
            locations=["01_Utility_functions/case_naming.py"],
            should_be_in="01_Utility_functions/case_naming.py",
            parameters=["config: Dict", "wave_directions: List[int]"],
            return_type="Dict[str, List[str]]",
            usage_example="preview = preview_output_files(config, [0, 30, 60, 90])",
            dependencies=["Standard library"]
        )
        
        functions["create_output_directory"] = UtilityFunction(
            name="create_output_directory",
            purpose="Create organized output directory structures",
            status=UtilityStatus.AVAILABLE,
            locations=["01_Utility_functions/auto_output_folder.py"],
            should_be_in="01_Utility_functions/auto_output_folder.py", 
            parameters=["base_path: str", "pattern: str"],
            return_type="pathlib.Path",
            usage_example="from auto_output_folder import create_output_directory",
            dependencies=["pathlib", "os"]
        )
        
        # MISSING UTILITIES - Should exist but don't
        functions["_side_parameters"] = UtilityFunction(
            name="_side_parameters",
            purpose="Calculate array side parameters for geometry calculations",
            status=UtilityStatus.DUPLICATED,
            locations=[
                "00_User_Defined_Results/Bending_moment_udr.py",
                "00_User_Defined_Results/Bending_stress_udr.py",
                "00_User_Defined_Results/Bending_stress_Lz_my_mx_udr.py",
                "00_User_Defined_Results/Torsion_moment_constraints_udr.py",
                "00_User_Defined_Results/Torsion_moment_springs_udr.py",
                "00_User_Defined_Results/front_ic_loads_udr.py"
            ],
            should_be_in="01_Utility_functions/array_geometry.py",
            parameters=["array_width: int"],
            return_type="Tuple[List[str], Dict[str, int]]",
            usage_example="side_order, side_offsets = _side_parameters(23)",
            dependencies=["Standard library"]
        )
        
        functions["_signmap_from_sides"] = UtilityFunction(
            name="_signmap_from_sides", 
            purpose="Force sign mapping for array sides in physics calculations",
            status=UtilityStatus.DUPLICATED,
            locations=[
                "00_User_Defined_Results/Bending_moment_udr.py",
                "00_User_Defined_Results/Bending_stress_udr.py", 
                "00_User_Defined_Results/Bending_stress_Lz_my_mx_udr.py",
                "00_User_Defined_Results/Torsion_moment_constraints_udr.py",
                "00_User_Defined_Results/Torsion_moment_springs_udr.py"
            ],
            should_be_in="01_Utility_functions/array_geometry.py",
            parameters=["array_width: int", "axis: str"],
            return_type="Dict[str, int]",
            usage_example="sign_map = _signmap_from_sides(23, 'vertical')",
            dependencies=["Standard library"]
        )
        
        functions["_collect_side_links"] = UtilityFunction(
            name="_collect_side_links",
            purpose="Collect link objects by array side for force calculations", 
            status=UtilityStatus.DUPLICATED,
            locations=[
                "00_User_Defined_Results/Bending_moment_udr.py",
                "00_User_Defined_Results/Bending_stress_udr.py",
                "00_User_Defined_Results/Bending_stress_Lz_my_mx_udr.py",
                "00_User_Defined_Results/Torsion_moment_constraints_udr.py"
            ],
            should_be_in="01_Utility_functions/array_geometry.py",
            parameters=["model", "floaternr: int", "side_order: List[str]", "side_offsets: Dict[str, int]"],
            return_type="Dict[str, List]",
            usage_example="side_links = _collect_side_links(model, 139, side_order, side_offsets)",
            dependencies=["OrcFxAPI"]
        )
        
        functions["load_model"] = UtilityFunction(
            name="load_model",
            purpose="Standardized OrcaFlex model loading with error handling",
            status=UtilityStatus.MISSING,
            locations=[],
            should_be_in="01_Utility_functions/model_io.py",
            parameters=["file_path: str", "validate: bool = True"],
            return_type="OrcFxAPI.Model",
            usage_example="from model_io import load_model; model = load_model('simulation.sim')",
            dependencies=["OrcFxAPI", "pathlib"]
        )
        
        functions["save_model"] = UtilityFunction(
            name="save_model",
            purpose="Standardized model saving with validation and backup",
            status=UtilityStatus.MISSING,
            locations=[],
            should_be_in="01_Utility_functions/model_io.py", 
            parameters=["model", "output_path: str", "backup: bool = True"],
            return_type="bool",
            usage_example="from model_io import save_model; success = save_model(model, 'output.dat')",
            dependencies=["OrcFxAPI", "pathlib", "shutil"]
        )
        
        functions["collect_vesseltypes"] = UtilityFunction(
            name="collect_vesseltypes",
            purpose="Standard vessel type collection from OrcaFlex models",
            status=UtilityStatus.MISSING,
            locations=[],
            should_be_in="01_Utility_functions/model_io.py",
            parameters=["model"],
            return_type="List[OrcFxAPI.VesselType]",
            usage_example="vessel_types = collect_vesseltypes(model)",
            dependencies=["OrcFxAPI"]
        )
        
        functions["filter_files_by_extension"] = UtilityFunction(
            name="filter_files_by_extension",
            purpose="Standard file filtering for batch processing operations", 
            status=UtilityStatus.MISSING,
            locations=[],
            should_be_in="01_Utility_functions/batch_processing.py",
            parameters=["directory: str", "extension: str", "recursive: bool = False"],
            return_type="List[pathlib.Path]",
            usage_example="sim_files = filter_files_by_extension('./models', '.sim')",
            dependencies=["pathlib", "glob"]
        )
        
        functions["timing_decorator"] = UtilityFunction(
            name="timing_decorator",
            purpose="Performance timing decorator for optimization work",
            status=UtilityStatus.MISSING,
            locations=[],
            should_be_in="01_Utility_functions/batch_processing.py",
            parameters=["func: Callable"],
            return_type="Callable",
            usage_example="@timing_decorator\ndef slow_function(): ...",
            dependencies=["time", "functools"]
        )
        
        return functions
    
    def _build_module_map(self) -> Dict[str, Dict[str, any]]:
        """Build mapping of modules and their import status."""
        modules = {}
        
        modules["01_Utility_functions"] = {
            "status": "❌ CRITICAL - Created but not adopted",
            "recommended_imports": [
                "from farm_config import DEFAULT_CONFIG, DEFAULT_WAVE_CONDITIONS",
                "from case_naming import generate_case_name, preview_output_files",
                "from auto_output_folder import create_output_directory",
                "# MISSING: from array_geometry import _side_parameters, _signmap_from_sides",
                "# MISSING: from model_io import load_model, save_model",
                "# MISSING: from batch_processing import filter_files_by_extension"
            ],
            "working_pattern": "Only farm_config.py and case_naming.py are actually used",
            "issues": "Foundation failure - utilities exist but modules don't import them",
            "examples": ["05_Execution/floaterflex_constraint_farm_creator.py uses farm_config"]
        }
        
        modules["00_User_Defined_Results"] = {
            "status": "❌ CRITICAL - Contains duplicate utility functions",
            "recommended_imports": [
                "# SHOULD BE:",
                "from utility_functions.array_geometry import _side_parameters",
                "from utility_functions.array_geometry import _signmap_from_sides", 
                "from utility_functions.array_geometry import _collect_side_links",
                "# CURRENT REALITY:",
                "# Each file contains identical copies of these functions"
            ],
            "working_pattern": "Each module implements its own utility functions",
            "issues": "Massive code duplication - same functions in 6+ files",
            "examples": ["Every *_udr.py file contains duplicate utility implementations"]
        }
        
        modules["05_Execution"] = {
            "status": "⚠️ CAUTION - Path management chaos",
            "recommended_imports": [
                "# WORKING PATTERN (most stable):",
                "from pathlib import Path",
                "current_dir = Path(__file__).parent", 
                "sys.path.append(str(current_dir.parent / '01_Utility_functions'))",
                "sys.path.append(str(current_dir.parent / '03_Post_Processing'))",
                "# THEN:",
                "from farm_config import DEFAULT_CONFIG",
                "from case_naming import generate_case_name"
            ],
            "working_pattern": "15+ different import patterns across scripts",
            "issues": "No centralized import management, inconsistent path handling",
            "examples": ["floaterflex_constraint_farm_creator.py has working pattern"]
        }
        
        modules["03_Post_Processing"] = {
            "status": "✅ GOOD - Analytics modules work well",
            "recommended_imports": [
                "# STANDARD PATTERN:",
                "sys.path.append(str(post_processing_dir))",
                "from constraint_method_postprocess import analysis_function",
                "from RAOs_fromtimehistory import rao_seastate_comparison_singlemodel"
            ],
            "working_pattern": "Individual scripts have good internal organization", 
            "issues": "Some path dependencies, but generally reliable",
            "examples": ["RAOs_fromtimehistory.py excellent self-contained design"]
        }
        
        return modules
    
    def _get_status_description(self, func: UtilityFunction) -> str:
        """Get human-readable status description."""
        if func.status == UtilityStatus.AVAILABLE:
            return f"[AVAILABLE] Available and working in {func.locations[0]}"
        elif func.status == UtilityStatus.MISSING:
            return f"[MISSING] Missing - should be created in {func.should_be_in}"
        elif func.status == UtilityStatus.DUPLICATED:
            return f"[CRITICAL] Duplicated in {len(func.locations)} files, should be centralized in {func.should_be_in}"
        elif func.status == UtilityStatus.BROKEN:
            return f"[BROKEN] Broken - exists but has issues"
        else:
            return "Unknown status"
    
    def _get_action_needed(self, func: UtilityFunction) -> str:
        """Get specific action needed for this function."""
        if func.status == UtilityStatus.AVAILABLE:
            return "No action needed - use as documented"
        elif func.status == UtilityStatus.MISSING:
            return f"CREATE: Implement {func.name} in {func.should_be_in}"
        elif func.status == UtilityStatus.DUPLICATED:
            return f"CONSOLIDATE: Move to {func.should_be_in}, update {len(func.locations)} import statements, remove duplicates"
        elif func.status == UtilityStatus.BROKEN:
            return "FIX: Debug and repair existing implementation"
        else:
            return "INVESTIGATE: Determine correct action"

# Quick access functions
def find_utility(function_name: str) -> Optional[UtilityFunction]:
    """Quick access function for utility function lookup."""
    mapper = UtilityFunctionsMap()
    return mapper.find_utility(function_name)

def get_utility_status(function_name: str) -> Dict[str, any]:
    """Quick access function for utility function status."""
    mapper = UtilityFunctionsMap()
    return mapper.get_utility_status(function_name)

def get_foundation_repair_status() -> Dict[str, any]:
    """Quick access function for foundation repair status."""
    mapper = UtilityFunctionsMap()
    return mapper.get_foundation_repair_status()

def get_import_solution(module_path: str) -> Dict[str, str]:
    """Quick access function for import pattern guidance."""
    mapper = UtilityFunctionsMap()
    return mapper.get_import_guidance(module_path)

if __name__ == "__main__":
    # Test the utility mapping system
    mapper = UtilityFunctionsMap()
    
    print("=== Final_library Utility Functions Map Test ===\n")
    
    # Test function lookup
    print("Status of '_side_parameters':")
    status = mapper.get_utility_status("_side_parameters")
    print(f"  Status: {status['status']}")
    print(f"  Locations: {len(status['locations'])} files")
    print(f"  Issue: {status['issue_description']}")
    print(f"  Action: {status['action_needed']}")
    
    print("\nStatus of 'generate_case_name':")
    status = mapper.get_utility_status("generate_case_name")
    print(f"  Status: {status['status']}")
    print(f"  Usage: {status['usage_example']}")
    
    print("\nFoundation repair status:")
    repair = mapper.get_foundation_repair_status()
    print(f"  Available: {repair['summary']['available']}")
    print(f"  Missing: {repair['summary']['missing']}")
    print(f"  Duplicated: {repair['summary']['duplicated']}")
    print(f"  Completion: {repair['summary']['completion_percentage']:.1f}%")
    print(f"  Critical issues: {len(repair['critical_issues'])}")
    
    print("\nImport guidance for '01_Utility_functions':")
    guidance = mapper.get_import_guidance("01_Utility_functions")
    print(f"  Status: {guidance['current_status']}")
    print(f"  Issues: {guidance['issues']}")