#!/usr/bin/env python3
"""
Navigation Map for Final_library Codebase
Provides quick module discovery and navigation assistance.
"""

from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass

@dataclass
class ModuleInfo:
    """Information about a module in the Final_library codebase."""
    path: str
    purpose: str
    status: str  # "safe", "caution", "critical"
    description: str
    key_functions: List[str]
    dependencies: List[str]
    examples: List[str]
    documentation: str

class CodebaseNavigator:
    """Main navigation system for Final_library codebase."""
    
    def __init__(self):
        self.modules = self._build_module_map()
        self.purpose_index = self._build_purpose_index()
        self.function_index = self._build_function_index()
    
    def find_module(self, query: str) -> List[ModuleInfo]:
        """
        Find modules based on purpose, functionality, or keywords.
        
        Args:
            query: Search term for module discovery
            
        Returns:
            List of matching modules with status and guidance
        """
        query_lower = query.lower()
        matches = []
        
        # Direct purpose matching
        if query_lower in self.purpose_index:
            matches.extend(self.purpose_index[query_lower])
        
        # Keyword search in descriptions
        for module in self.modules.values():
            if (query_lower in module.purpose.lower() or 
                query_lower in module.description.lower() or
                any(query_lower in func.lower() for func in module.key_functions)):
                if module not in matches:
                    matches.append(module)
        
        return sorted(matches, key=lambda m: (self._status_priority(m.status), m.path))
    
    def get_module_info(self, module_path: str) -> Optional[ModuleInfo]:
        """Get detailed information about a specific module."""
        return self.modules.get(module_path)
    
    def list_safe_modules(self) -> List[ModuleInfo]:
        """List all modules marked as safe for use."""
        return [m for m in self.modules.values() if m.status == "safe"]
    
    def list_critical_modules(self) -> List[ModuleInfo]:
        """List all modules with critical issues requiring attention."""
        return [m for m in self.modules.values() if m.status == "critical"]
    
    def get_documentation_hierarchy(self) -> Dict[str, str]:
        """Get the documentation structure for navigation."""
        return {
            "Main Entry": "README.md - System overview and critical status",
            "Integration Crisis": "INTEGRATION_GUIDE.md - Critical infrastructure gaps and repair plan", 
            "User Guide": "USER_GUIDE.md - Usage patterns and safety guidance",
            "API Reference": "API_REFERENCE.md - Complete function documentation",
            "Module Overviews": {
                "User-Defined Results": "00_User_Defined_Results/OVERVIEW.md",
                "Utility Functions": "01_Utility_functions/OVERVIEW.md", 
                "Post-Processing": "03_Post_Processing/OVERVIEW.md",
                "Execution": "05_Execution/OVERVIEW.md"
            },
            "Implementation Tracking": {
                "Change Log": "06_Documentation/implementation_log.md",
                "Verification": "06_Documentation/verification_report.md",
                "Status": "DOCUMENTATION_STATUS.md"
            }
        }
    
    def _build_module_map(self) -> Dict[str, ModuleInfo]:
        """Build the complete module mapping from codebase analysis."""
        modules = {}
        
        # 00_User_Defined_Results - IMPROVED STATUS (Post March 2026 Von Mises sessions)
        modules["00_User_Defined_Results"] = ModuleInfo(
            path="00_User_Defined_Results/",
            purpose="Custom OrcaFlex physics calculations",
            status="caution",
            description="Real-time engineering calculations for bending moments, stresses, hydrodynamic forces. Recent Von Mises pipeline development has improved integration. Still contains duplicate utility functions.",
            key_functions=[
                "Bending_moment_udr.py - Governing bending moment calculations",
                "Bending_stress_udr.py - Engineering stress analysis", 
                "Bending_torsion_von_mises_udr.py - Von Mises stress UDR (added Mar 12)",
                "hydro_lz_force_udr.py - Hydrodynamic force decomposition",
                "front_ic_loads_udr.py - Interconnector load aggregation",
                "Torsion_moment_constraints_udr.py - Constraint system monitoring"
            ],
            dependencies=["numpy", "OrcFxAPI", "⚠️ SHOULD import from 01_Utility_functions (not implemented)"],
            examples=["Usage embedded in OrcaFlex simulations"],
            documentation="00_User_Defined_Results/OVERVIEW.md"
        )
        
        # 01_Utility_functions - CRITICAL STATUS  
        modules["01_Utility_functions"] = ModuleInfo(
            path="01_Utility_functions/",
            purpose="Centralized utility functions and configuration",
            status="critical", 
            description="FOUNDATION FAILURE: Created but not adopted. Contains excellent utilities that should be used system-wide but aren't imported anywhere.",
            key_functions=[
                "farm_config.py - Farm geometry and configuration (✅ EXCELLENT)",
                "case_naming.py - Case numbering patterns (✅ VERY GOOD)",
                "auto_output_folder.py - Directory management (✅ GOOD)",
                "❌ MISSING: array_geometry.py (duplicated in 6+ files)",
                "❌ MISSING: model_io.py (needed)",
                "❌ MISSING: batch_processing.py (needed)"
            ],
            dependencies=["Standard library"],
            examples=["05_Execution/ scripts use farm_config and case_naming"],
            documentation="01_Utility_functions/OVERVIEW.md"
        )
        
        # 02_Pre_Processing - MIXED STATUS
        modules["02_Pre_Processing/Meshing"] = ModuleInfo(
            path="02_Pre_Processing/Meshing/",
            purpose="Mesh generation for OrcaFlex/OrcaWave simulations", 
            status="safe",
            description="Comprehensive mesh generation capabilities. Production ready with excellent documentation.",
            key_functions=[
                "generate_single_floater_mesh() - Individual floater meshes",
                "generate_array_damping_lid() - Complex array configurations", 
                "generate_boat_landing_mesh() - Port infrastructure",
                "plot_damping_lid_layout() - Visualization"
            ],
            dependencies=["gmsh", "numpy", "matplotlib"],
            examples=["meshing_examples.py"],
            documentation="02_Pre_Processing/Meshing/README.md"
        )
        
        modules["02_Pre_Processing/Constraint_modeling"] = ModuleInfo(
            path="02_Pre_Processing/Constraint model fitting/",
            purpose="Advanced constraint modeling and calibration",
            status="safe",
            description="World-class constraint modeling. Mode 9 achieves near-perfect calibration (nRMSE = 0.000020).",
            key_functions=[
                "Mode 9 implementation - Production ready",
                "Mode 13 development - 3DOF integration ongoing", 
                "enhanced_mode13_final.py - Advanced 3DOF constraint",
                "polynomial_constraint_fitting.py - Surface fitting"
            ],
            dependencies=["numpy", "OrcFxAPI", "SymPy"],
            examples=["Various constraint fitting examples"],
            documentation="Multiple .md files in subdirectory"
        )
        
        modules["02_Pre_Processing/Orcaflex_API_modelcreator"] = ModuleInfo(
            path="02_Pre_Processing/Orcaflex_API_modelcreator/", 
            purpose="OrcaFlex model creation and configuration",
            status="safe",
            description="Consolidated library for creating complex OrcaFlex models programmatically. Well-organized with unified API.",
            key_functions=[
                "model_utilities.py - Model loading/saving/configuration",
                "vessel_creation.py - Array creation functions",
                "connector_systems.py - Spring/damper systems", 
                "constraint_systems.py - Constraint connectors",
                "mooring_systems.py - Mooring and anchor systems"
            ],
            dependencies=["OrcFxAPI", "numpy"],
            examples=["05_Execution/ farm creation scripts"],
            documentation="02_Pre_Processing/Orcaflex_API_modelcreator/README.md"
        )
        
        # 03_Post_Processing - SAFE STATUS
        modules["03_Post_Processing"] = ModuleInfo(
            path="03_Post_Processing/",
            purpose="Analytics pipeline and visualization",
            status="safe",
            description="World-class analytics capabilities. Excellent RAO analysis, load calculations, professional visualization. Performance optimization needed for large datasets.",
            key_functions=[
                "RAOs_fromtimehistory.py - Comprehensive RAO analysis (⭐⭐⭐⭐⭐)",
                "panel_pressure_analyzer.py - Consolidated pressure analysis (⭐⭐⭐⭐⭐)",
                "spring_method_postprocess.py - Load analysis (1,696 lines, optimization needed)",
                "constraint_method_postprocess.py - Alternative load analysis (1,273 lines)",
                "timehistory_motion_transfer.py - Motion data exchange"
            ],
            dependencies=["numpy", "matplotlib", "pandas", "OrcFxAPI"],
            examples=["Multiple analysis scripts in 05_Execution/"],
            documentation="03_Post_Processing/OVERVIEW.md"
        )
        
        # 05_Execution - IMPROVED STATUS (Post March 2026 updates)
        modules["05_Execution"] = ModuleInfo(
            path="05_Execution/",
            purpose="Workflow orchestration and execution coordination",
            status="safe", 
            description="Enhanced script collection with 85-90% integration maturity. Individual scripts excellent, coordination significantly improved with recent Mode 9B integration and WECO extraction.",
            key_functions=[
                "floaterflex_constraint_farm_creator.py - Primary workflow controller (77× reads → skill)",
                "constraint_analysis_example.py - Analysis workflow template",
                "polar_rao.py - Multi-directional analysis coordination",
                "contour_plot.py - Spatial visualization coordination", 
                "weco_batch02_timehistory_extractor.py - WECO project time history extraction (22× reads → skill)",
                "check_variable_extraction_status.py - Completeness checking (15× reads → skill)",
                "multi_variable_polar_plots_from_csv.py - Multi-polar visualization (added Mar 23)",
                "mode9_constraint_farm_example.py - Mode 9 implementation patterns",
                "test_mode9b_implementation.py - Mode 9B testing and validation"
            ],
            dependencies=["All other modules", "Path management improved with skills integration"],
            examples=["Farm creation examples, WECO workflows, Mode 9B examples, Von Mises pipeline"],
            documentation="05_Execution/OVERVIEW.md"
        )
        
        # WECO Project - NEW PROJECT (Post March 2026)
        modules["WECO_Project"] = ModuleInfo(
            path="C:\\01_Simulations\\WECO\\",
            purpose="WECO project time history extraction and buoy dynamics analysis",
            status="safe",
            description="Self-contained WECO project with unique folder structure, line naming conventions, and batch numbering system.",
            key_functions=[
                "weco_batch01_generator.py - Case generation with WECO conventions",
                "weco_batch02_timehistory_extractor.py - Time history extraction (t_end=3600s)",
                "weco_buoy_dynamics_analysis.py - Buoy dynamics specific analysis"
            ],
            dependencies=["Final_library timehistory-core", "organized-output-storage"],
            examples=["batch01 case generation, batch02 extraction workflows"],
            documentation="WECO project folder documentation"
        )
        
        # Von Mises Stress Pipeline - NEW PIPELINE (Post March 2026)
        modules["Von_Mises_Pipeline"] = ModuleInfo(
            path="00_User_Defined_Results/ + 05_Execution/",
            purpose="Von Mises stress calculation pipeline with OrcaFlex UDR integration",
            status="safe",
            description="Complete pipeline from bending stress + torsion UDR to Von Mises calculation, with CSV processing and visualization integration.",
            key_functions=[
                "Bending_torsion_von_mises_udr.py - OrcaFlex UDR for stress components",
                "von_mises_stress_calculator.py - CSV processing and Von Mises calculation",
                "Integration with contour_plot.py - Spatial Von Mises visualization"
            ],
            dependencies=["numpy", "pandas", "OrcFxAPI (UDR)", "orcaflex-visualization skill"],
            examples=["Von Mises UDR constraints, CSV processing workflows"],
            documentation="UDR constraints documentation + execution examples"
        )
        
        return modules
    
    def _build_purpose_index(self) -> Dict[str, List[ModuleInfo]]:
        """Build index for purpose-based searches."""
        index = {}
        
        # Common search terms mapping
        purpose_mappings = {
            "rao": ["03_Post_Processing"],
            "rao analysis": ["03_Post_Processing"],
            "response amplitude": ["03_Post_Processing"], 
            "analytics": ["03_Post_Processing"],
            "visualization": ["03_Post_Processing"],
            "farm creation": ["05_Execution", "02_Pre_Processing/Orcaflex_API_modelcreator"],
            "model creation": ["02_Pre_Processing/Orcaflex_API_modelcreator"],
            "meshing": ["02_Pre_Processing/Meshing"],
            "mesh generation": ["02_Pre_Processing/Meshing"],
            "constraint": ["02_Pre_Processing/Constraint_modeling"], 
            "constraint modeling": ["02_Pre_Processing/Constraint_modeling"],
            "physics": ["00_User_Defined_Results"],
            "bending moment": ["00_User_Defined_Results"],
            "stress analysis": ["00_User_Defined_Results"],
            "utilities": ["01_Utility_functions"],
            "configuration": ["01_Utility_functions"],
            "workflow": ["05_Execution"],
            "execution": ["05_Execution"],
            "load analysis": ["03_Post_Processing"],
            "post processing": ["03_Post_Processing"],
            "preprocessing": ["02_Pre_Processing/Meshing", "02_Pre_Processing/Orcaflex_API_modelcreator"],
            "weco": ["WECO_Project"],
            "time history": ["WECO_Project", "03_Post_Processing"],
            "buoy dynamics": ["WECO_Project"],
            "von mises": ["Von_Mises_Pipeline"],
            "stress analysis": ["Von_Mises_Pipeline", "00_User_Defined_Results"],
            "udr": ["Von_Mises_Pipeline", "00_User_Defined_Results"],
            "bending stress": ["Von_Mises_Pipeline", "00_User_Defined_Results"],
            "torsion": ["Von_Mises_Pipeline", "00_User_Defined_Results"]
        }
        
        for term, module_paths in purpose_mappings.items():
            index[term] = [self.modules[path] for path in module_paths if path in self.modules]
        
        return index
    
    def _build_function_index(self) -> Dict[str, List[str]]:
        """Build index for function-based searches."""
        function_index = {}
        
        for module_path, module in self.modules.items():
            for func_desc in module.key_functions:
                # Extract function name (first part before " - ")
                func_name = func_desc.split(" - ")[0].split("(")[0].strip()
                if func_name not in function_index:
                    function_index[func_name] = []
                function_index[func_name].append(module_path)
        
        return function_index
    
    def _status_priority(self, status: str) -> int:
        """Priority ordering for status display."""
        priority = {"safe": 1, "caution": 2, "critical": 3}
        return priority.get(status, 4)

def find_module(query: str) -> List[ModuleInfo]:
    """Quick access function for module discovery."""
    navigator = CodebaseNavigator()
    return navigator.find_module(query)

def get_documentation_map() -> Dict[str, str]:
    """Quick access function for documentation hierarchy."""
    navigator = CodebaseNavigator()
    return navigator.get_documentation_hierarchy()

def list_critical_issues() -> List[ModuleInfo]:
    """Quick access function for critical modules requiring attention."""
    navigator = CodebaseNavigator()
    return navigator.list_critical_modules()

if __name__ == "__main__":
    # Test the navigation system
    nav = CodebaseNavigator()
    
    print("=== Final_library Codebase Navigation Test ===\n")
    
    # Test module search
    print("Search for 'RAO':")
    rao_modules = nav.find_module("RAO")
    for module in rao_modules:
        print(f"  {module.path} ({module.status.upper()}) - {module.purpose}")
    
    print("\nSearch for 'farm creation':")
    farm_modules = nav.find_module("farm creation") 
    for module in farm_modules:
        print(f"  {module.path} ({module.status.upper()}) - {module.purpose}")
    
    print("\nCritical modules requiring attention:")
    critical = nav.list_critical_modules()
    for module in critical:
        print(f"  [CRITICAL] {module.path} - {module.purpose}")
    
    print("\nSafe modules for production use:")
    safe = nav.list_safe_modules()
    for module in safe:
        print(f"  [SAFE] {module.path} - {module.purpose}")