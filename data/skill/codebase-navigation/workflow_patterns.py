#!/usr/bin/env python3
"""
Workflow Patterns for Final_library
Task-based templates and examples for common offshore wind engineering workflows.
"""

from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass

@dataclass
class WorkflowStep:
    """A single step in a workflow."""
    step: int
    action: str
    module: str
    safety_level: str
    command: str
    notes: str
    dependencies: List[str]

@dataclass
class WorkflowTemplate:
    """Complete workflow template for a specific task."""
    name: str
    purpose: str
    difficulty: str  # "beginner", "intermediate", "advanced"
    estimated_time: str
    prerequisites: List[str]
    steps: List[WorkflowStep]
    expected_outputs: List[str]
    troubleshooting: Dict[str, str]
    example_files: List[str]

class WorkflowPatterns:
    """Collection of workflow templates for common engineering tasks."""
    
    def __init__(self):
        self.workflows = self._build_workflow_templates()
        self.safety_patterns = self._build_safety_patterns()
    
    def show_workflow(self, task: str) -> Optional[WorkflowTemplate]:
        """
        Get workflow template for a specific task.
        
        Args:
            task: Description of the task to accomplish
            
        Returns:
            WorkflowTemplate with step-by-step guidance
        """
        task_lower = task.lower()
        
        # Direct task matching
        for workflow in self.workflows.values():
            if (task_lower in workflow.name.lower() or 
                task_lower in workflow.purpose.lower()):
                return workflow
        
        # Keyword matching
        keyword_map = {
            "rao": "rao_analysis",
            "farm": "create_farm_model", 
            "model": "create_farm_model",
            "analysis": "rao_analysis",
            "mesh": "generate_mesh",
            "constraint": "constraint_analysis",
            "load": "load_analysis"
        }
        
        for keyword, workflow_key in keyword_map.items():
            if keyword in task_lower and workflow_key in self.workflows:
                return self.workflows[workflow_key]
        
        return None
    
    def list_workflows(self) -> List[str]:
        """List all available workflow templates."""
        return [f"{name}: {template.purpose}" 
                for name, template in self.workflows.items()]
    
    def get_safety_pattern(self, module: str) -> Dict[str, str]:
        """Get safety patterns for working with specific modules."""
        return self.safety_patterns.get(module, {"error": "Module not found"})
    
    def get_beginner_workflows(self) -> List[WorkflowTemplate]:
        """Get workflows suitable for beginners."""
        return [w for w in self.workflows.values() if w.difficulty == "beginner"]
    
    def _build_workflow_templates(self) -> Dict[str, WorkflowTemplate]:
        """Build comprehensive workflow template collection."""
        workflows = {}
        
        # RAO Analysis Workflow
        workflows["rao_analysis"] = WorkflowTemplate(
            name="RAO Analysis", 
            purpose="Analyze Response Amplitude Operators from simulation results",
            difficulty="intermediate",
            estimated_time="30-60 minutes",
            prerequisites=[
                "Completed OrcaFlex simulations (.sim files)",
                "Understanding of RAO analysis concepts",
                "Basic Python knowledge"
            ],
            steps=[
                WorkflowStep(
                    step=1,
                    action="Verify simulation files and setup",
                    module="File validation",
                    safety_level="safe",
                    command="# Verify your .sim files are accessible and complete",
                    notes="Check that simulations completed successfully",
                    dependencies=["OrcaFlex simulation files"]
                ),
                WorkflowStep(
                    step=2,
                    action="Import RAO analysis functions",
                    module="03_Post_Processing", 
                    safety_level="safe",
                    command="""# Working import pattern:
import sys
from pathlib import Path
sys.path.append(str(Path.cwd() / "03_Post_Processing"))
from RAOs_fromtimehistory import rao_seastate_comparison_singlemodel""",
                    notes="[SAFE] This module is production-ready and safe",
                    dependencies=["numpy", "matplotlib", "OrcFxAPI"]
                ),
                WorkflowStep(
                    step=3,
                    action="Run single model RAO analysis",
                    module="03_Post_Processing",
                    safety_level="safe", 
                    command="""# Example RAO analysis:
result_df = rao_seastate_comparison_singlemodel(
    model=model,
    ic_name="139",                           # Vessel/object name
    variable="Bending moment governing",     # Variable to analyze
    specdensfreq=0.02,                      # Spectral density frequency
    xlimit=(0.0, 0.8),                      # Frequency range
    output_path="./rao_results"
)""",
                    notes="Common variables: 'Bending moment governing', 'Tension', 'Total Hydro Load Lz'",
                    dependencies=["Completed simulation"]
                ),
                WorkflowStep(
                    step=4,
                    action="Generate visualization and reports",
                    module="03_Post_Processing",
                    safety_level="safe",
                    command="""# Multi-floater comparison (if applicable):
from RAOs_fromtimehistory import plot_multi_floater_raos_and_responses

plot_multi_floater_raos_and_responses(
    folder="./rao_results",
    floater_names=["139", "140", "162"],
    variable="Bending_moment_governing",
    savefig=True
)""",
                    notes="Generates publication-quality plots automatically",
                    dependencies=["RAO data from step 3"]
                )
            ],
            expected_outputs=[
                "RAO vs frequency plots (.png)",
                "Response amplitude data (.xlsx)", 
                "Statistical analysis results",
                "Publication-quality visualizations"
            ],
            troubleshooting={
                "Import errors": "Check that 03_Post_Processing path is correct and OrcFxAPI is installed",
                "No RAO data": "Verify object name exists in model and variable name is correct",
                "Memory issues": "Use smaller frequency ranges or reduce simulation data size"
            },
            example_files=[
                "05_Execution/example_rao_analysis.py",
                "05_Execution/simple_rao_example.py"
            ]
        )
        
        # Farm Model Creation Workflow
        workflows["create_farm_model"] = WorkflowTemplate(
            name="Create Farm Model",
            purpose="Create floating offshore wind farm models with various configurations",
            difficulty="intermediate", 
            estimated_time="45-90 minutes",
            prerequisites=[
                "Base OrcaFlex model or template",
                "Understanding of farm geometry", 
                "Configuration parameters defined"
            ],
            steps=[
                WorkflowStep(
                    step=1,
                    action="Setup configuration and imports",
                    module="01_Utility_functions",
                    safety_level="safe",
                    command="""# Working configuration pattern:
from pathlib import Path
import sys

# Add utility paths (established working pattern)
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent / "01_Utility_functions"))

# Import working utilities
from farm_config import DEFAULT_CONFIG
from case_naming import generate_case_name, preview_output_files""",
                    notes="✅ farm_config.py and case_naming.py are production-ready",
                    dependencies=["01_Utility_functions access"]
                ),
                WorkflowStep(
                    step=2,
                    action="Configure farm parameters",
                    module="01_Utility_functions",
                    safety_level="safe",
                    command="""# Setup farm configuration:
config = DEFAULT_CONFIG.copy()
config.update({
    'input_dat_file': 'base_model.dat',
    'output_folder': './farm_models',
    'case_pattern': 'xx3',                    # Case numbering pattern
    'extension': 'constraint_floaterflex',     # Analysis type
    'wave_directions': [0, 15, 30, 45, 60, 75, 90],
    'dry_run': True                           # Preview mode first
})

# Preview what will be created:
preview = preview_output_files(config)
print("Files to be created:", preview)""",
                    notes="Always preview first with dry_run=True",
                    dependencies=["Base model file"]
                ),
                WorkflowStep(
                    step=3,
                    action="Use established execution script",
                    module="05_Execution",
                    safety_level="caution",
                    command="""# Use the proven workflow controller:
python floaterflex_constraint_farm_creator.py \\
    --input base_model.dat \\
    --output ./farm_models \\
    --case-pattern xx3 \\
    --extension constraint_floaterflex \\
    --preview-only  # First run in preview mode""",
                    notes="⚠️ Use established script, don't create new execution patterns",
                    dependencies=["floaterflex_constraint_farm_creator.py"]
                ),
                WorkflowStep(
                    step=4,
                    action="Execute farm creation", 
                    module="05_Execution",
                    safety_level="caution",
                    command="""# After preview validation, run actual creation:
python floaterflex_constraint_farm_creator.py \\
    --input base_model.dat \\
    --output ./farm_models \\
    --case-pattern xx3 \\
    --extension constraint_floaterflex
# Remove --preview-only flag for actual execution""",
                    notes="⚠️ Monitor for import errors, follow established patterns",
                    dependencies=["Validated configuration"]
                )
            ],
            expected_outputs=[
                "Multiple .dat/.sim files for different wave directions",
                "Organized folder structure by case pattern",
                "Configuration log files",
                "Ready-to-run simulation models"
            ],
            troubleshooting={
                "Import path errors": "Use the established pattern from floaterflex_constraint_farm_creator.py",
                "Configuration errors": "Validate base model exists and parameters are correct",
                "Path not found": "Ensure all directories exist and permissions are correct"
            },
            example_files=[
                "05_Execution/floaterflex_constraint_farm_creator.py",
                "05_Execution/basic_farm_example.py",
                "05_Execution/constraint_farm_example.py"
            ]
        )
        
        # Mesh Generation Workflow
        workflows["generate_mesh"] = WorkflowTemplate(
            name="Generate Mesh",
            purpose="Create meshes for OrcaFlex/OrcaWave simulations",
            difficulty="beginner",
            estimated_time="15-30 minutes",
            prerequisites=[
                "GMSH installed",
                "Python packages: gmsh, numpy, matplotlib",
                "Floater dimensions known"
            ],
            steps=[
                WorkflowStep(
                    step=1,
                    action="Import meshing functions",
                    module="02_Pre_Processing/Meshing",
                    safety_level="safe", 
                    command="""# Meshing module is production-ready:
import sys
sys.path.append("02_Pre_Processing/Meshing")

# Import mesh generation functions:
from floater_mesh_generator import generate_single_floater_mesh
from damping_lid_generator import generate_array_damping_lid""",
                    notes="✅ Meshing module is fully production-ready and well-tested",
                    dependencies=["gmsh", "numpy", "matplotlib"]
                ),
                WorkflowStep(
                    step=2,
                    action="Generate single floater mesh",
                    module="02_Pre_Processing/Meshing",
                    safety_level="safe",
                    command="""# Single floater mesh example:
generate_single_floater_mesh(
    length=9.94,           # Floater length (m)
    breadth=2.34,          # Floater width (m) 
    draft=0.12,            # Draft depth (m)
    edge_offset=0.25,      # Inner refinement offset
    mesh_size_outer=0.1,   # Outer mesh size
    mesh_size_inner=0.05,  # Inner refinement size
    filename="floater_mesh.msh"
)""",
                    notes="Adjust mesh sizes based on wavelength requirements (λ/8 rule)",
                    dependencies=["Floater geometry parameters"]
                ),
                WorkflowStep(
                    step=3,
                    action="Generate array damping lid (if needed)",
                    module="02_Pre_Processing/Meshing",
                    safety_level="safe",
                    command="""# Complex array configuration:
generate_array_damping_lid(
    nx=5, ny=5,                    # Main array dimensions
    floater_length=9.94,           # Floater dimensions
    floater_breadth=2.34,
    spacing=0.3,                   # Inter-floater spacing
    mesh_size_lid=0.425,           # Mesh resolution
    filename="array_damping_lid.msh"
)""",
                    notes="For arrays with multiple floater types, use advanced configuration",
                    dependencies=["Array layout parameters"]
                )
            ],
            expected_outputs=[
                "GMSH .msh files ready for simulation",
                "Layout visualization plots (.png)",
                "Mesh statistics and validation",
                "Compatible with OrcaFlex/OrcaWave"
            ],
            troubleshooting={
                "GMSH errors": "Check GMSH installation and file permissions",
                "Mesh quality": "Adjust mesh sizes, ensure proper transitions",
                "Memory issues": "Reduce array size or increase mesh size"
            },
            example_files=[
                "05_Execution/meshing_examples.py",
                "02_Pre_Processing/Meshing/README.md"
            ]
        )
        
        # Load Analysis Workflow
        workflows["load_analysis"] = WorkflowTemplate(
            name="Load Analysis",
            purpose="Analyze structural loads and forces from simulation results",
            difficulty="advanced",
            estimated_time="60-120 minutes", 
            prerequisites=[
                "Completed simulations with load data",
                "Understanding of load analysis principles",
                "Experience with 03_Post_Processing module"
            ],
            steps=[
                WorkflowStep(
                    step=1,
                    action="Choose analysis method",
                    module="03_Post_Processing",
                    safety_level="safe",
                    command="""# Two methods available:
# 1. Spring method (physical spring-damper models):
#    from spring_method_postprocess import Local_shearz

# 2. Constraint method (mathematical constraints):  
#    from constraint_method_postprocess import constraint_forces_analysis

# Both are production-ready but have different applications""",
                    notes="✅ Both methods validated, choose based on model type",
                    dependencies=["Simulation results with force data"]
                ),
                WorkflowStep(
                    step=2,
                    action="Import and setup analysis",
                    module="03_Post_Processing", 
                    safety_level="safe",
                    command="""# Working import pattern:
import sys
sys.path.append("03_Post_Processing")

# For spring method:
from spring_method_postprocess import Local_shearz, save_plot

# For constraint method:
from constraint_method_postprocess import new_Bendingstress_contourplot

# Load your simulation model:
import OrcFxAPI
model = OrcFxAPI.Model("simulation_results.sim")""",
                    notes="⚠️ Large files - monitor memory usage for big arrays",
                    dependencies=["OrcFxAPI", "simulation files"]
                ),
                WorkflowStep(
                    step=3,
                    action="Run load analysis",
                    module="03_Post_Processing",
                    safety_level="safe",
                    command="""# Spring method example:
forces = Local_shearz(model, floater_nr=139)
save_plot(forces, "spring_forces_analysis.png")

# Constraint method example:
new_Bendingstress_contourplot(
    model_paths=["sim1.sim", "sim2.sim"],
    output_path="./load_analysis_results"
)""",
                    notes="Results include statistical analysis and visualization",
                    dependencies=["Validated model with force data"]
                ),
                WorkflowStep(
                    step=4,
                    action="Generate load reports",
                    module="03_Post_Processing",
                    safety_level="safe",
                    command="""# Advanced reporting and visualization:
# Results are automatically saved as:
# - Load contour plots (.png)
# - Statistical analysis (.xlsx)  
# - Time series data (.csv)
# - Engineering reports (automated)""",
                    notes="Publication-quality outputs with proper engineering units",
                    dependencies=["Analysis results from step 3"]
                )
            ],
            expected_outputs=[
                "Load distribution contour plots",
                "Statistical load analysis data",
                "Time series force/moment data", 
                "Engineering load assessment reports"
            ],
            troubleshooting={
                "Performance issues": "Use smaller datasets or reduce time resolution",
                "Memory errors": "Process arrays in smaller chunks",
                "No force data": "Verify simulation includes User-Defined Results for loads"
            },
            example_files=[
                "05_Execution/constraint_analysis_example.py",
                "03_Post_Processing/load_analysis/ (modular components)"
            ]
        )
        
        return workflows
    
    def _build_safety_patterns(self) -> Dict[str, Dict[str, str]]:
        """Build safety patterns for working with different modules."""
        patterns = {}
        
        patterns["00_User_Defined_Results"] = {
            "status": "🚨 CRITICAL - Use with caution",
            "do": "Use existing modules for analysis",
            "dont": "Modify or create new modules until foundation repair",
            "import_pattern": "# Use existing implementations as-is",
            "notes": "Individual modules work well, but contain duplicate utility functions"
        }
        
        patterns["01_Utility_functions"] = {
            "status": "⚠️ PARTIAL - Use working utilities only",
            "do": "Import farm_config.py and case_naming.py",
            "dont": "Create new utility functions until adoption fixed",
            "import_pattern": """from farm_config import DEFAULT_CONFIG
from case_naming import generate_case_name""",
            "notes": "farm_config and case_naming work well, other utilities not adopted"
        }
        
        patterns["02_Pre_Processing"] = {
            "status": "✅ SAFE - Production ready",
            "do": "Use all meshing and constraint modeling features",
            "dont": "No restrictions - fully production ready",
            "import_pattern": """from meshing_module import generate_mesh_function
from constraint_modeling import mode_9_implementation""",
            "notes": "World-class capabilities, use as reference implementation"
        }
        
        patterns["03_Post_Processing"] = {
            "status": "[SAFE] SAFE - Excellent analytics",
            "do": "Use for all analysis and visualization work", 
            "dont": "No major restrictions, monitor memory with large datasets",
            "import_pattern": """from RAOs_fromtimehistory import rao_analysis_function
from panel_pressure_analyzer import analyze_panel_pressure""",
            "notes": "Performance optimization opportunities, but fully functional"
        }
        
        patterns["05_Execution"] = {
            "status": "⚠️ CAUTION - Use established patterns",
            "do": "Follow floaterflex_constraint_farm_creator.py import pattern",
            "dont": "Create new execution scripts with different import patterns",
            "import_pattern": """# Use established working pattern:
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent / "target_module"))""",
            "notes": "Individual scripts good, but path management inconsistent"
        }
        
        return patterns

# Quick access functions  
def show_workflow(task: str) -> Optional[WorkflowTemplate]:
    """Quick access function for workflow templates."""
    patterns = WorkflowPatterns()
    return patterns.show_workflow(task)

def list_workflows() -> List[str]:
    """Quick access function for workflow list."""
    patterns = WorkflowPatterns()
    return patterns.list_workflows()

def get_safety_pattern(module: str) -> Dict[str, str]:
    """Quick access function for safety patterns.""" 
    patterns = WorkflowPatterns()
    return patterns.get_safety_pattern(module)

def get_beginner_workflows() -> List[WorkflowTemplate]:
    """Quick access function for beginner workflows."""
    patterns = WorkflowPatterns()
    return patterns.get_beginner_workflows()

if __name__ == "__main__":
    # Test the workflow patterns system
    patterns = WorkflowPatterns()
    
    print("=== Final_library Workflow Patterns Test ===\n")
    
    # List available workflows
    print("Available workflows:")
    for workflow_desc in patterns.list_workflows():
        print(f"  {workflow_desc}")
    
    print("\nRAO Analysis workflow steps:")
    rao_workflow = patterns.show_workflow("RAO analysis")
    if rao_workflow:
        print(f"  Purpose: {rao_workflow.purpose}")
        print(f"  Difficulty: {rao_workflow.difficulty}")
        print(f"  Time: {rao_workflow.estimated_time}")
        print(f"  Steps: {len(rao_workflow.steps)}")
        
        for step in rao_workflow.steps[:2]:  # Show first 2 steps
            print(f"\n  Step {step.step}: {step.action}")
            print(f"    Module: {step.module} ({step.safety_level})")
            print(f"    Notes: {step.notes}")
    
    print("\nSafety pattern for '01_Utility_functions':")
    safety = patterns.get_safety_pattern("01_Utility_functions")
    print(f"  Status: {safety['status']}")
    print(f"  Do: {safety['do']}")
    print(f"  Don't: {safety['dont']}")
    
    print("\nBeginner workflows:")
    beginner = patterns.get_beginner_workflows()
    for workflow in beginner:
        print(f"  {workflow.name}: {workflow.purpose}")