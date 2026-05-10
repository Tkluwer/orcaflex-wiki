#!/usr/bin/env python3
"""
Integration Status Tracking for Final_library
Provides safety guidance and status awareness for critical infrastructure issues.
"""

from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import datetime

class SafetyLevel(Enum):
    """Safety levels for module usage."""
    SAFE = "safe"
    CAUTION = "caution" 
    CRITICAL = "critical"
    EMERGENCY = "emergency"

@dataclass
class IntegrationIssue:
    """Information about an integration issue."""
    module: str
    issue_type: str
    severity: SafetyLevel
    description: str
    impact: str
    workaround: Optional[str]
    repair_estimate: str
    blocking_development: bool

@dataclass
class ModuleStatus:
    """Complete status information for a module."""
    path: str
    safety_level: SafetyLevel
    integration_score: int  # 0-100
    issues: List[IntegrationIssue]
    capabilities: List[str]
    recommendations: List[str]
    last_updated: str

class IntegrationStatusTracker:
    """Track and report integration status across Final_library."""
    
    def __init__(self):
        self.modules = self._build_status_map()
        self.critical_issues = self._identify_critical_issues()
        self.last_assessment = "March 7, 2026 (Multi-agent analysis)"
    
    def get_status(self, module_path: str) -> Optional[ModuleStatus]:
        """
        Get comprehensive status for a specific module.
        
        Args:
            module_path: Path to the module
            
        Returns:
            ModuleStatus with safety guidance and recommendations
        """
        return self.modules.get(module_path)
    
    def get_safety_guidance(self, module_path: str) -> Dict[str, any]:
        """Get specific safety guidance for module usage."""
        status = self.get_status(module_path)
        if not status:
            return {"error": f"Module {module_path} not found"}
        
        guidance = {
            "safety_level": status.safety_level.value,
            "safe_to_use": status.safety_level in [SafetyLevel.SAFE, SafetyLevel.CAUTION],
            "recommendations": status.recommendations,
            "warnings": [],
            "workarounds": []
        }
        
        for issue in status.issues:
            if issue.severity in [SafetyLevel.CRITICAL, SafetyLevel.EMERGENCY]:
                guidance["warnings"].append(f"🚨 {issue.issue_type}: {issue.description}")
            if issue.workaround:
                guidance["workarounds"].append(f"Workaround: {issue.workaround}")
        
        return guidance
    
    def list_safe_modules(self) -> List[ModuleStatus]:
        """List all modules that are safe for production use."""
        return [status for status in self.modules.values() 
                if status.safety_level == SafetyLevel.SAFE]
    
    def list_critical_issues(self) -> List[IntegrationIssue]:
        """List all critical integration issues requiring immediate attention."""
        return [issue for issue in self.critical_issues 
                if issue.severity in [SafetyLevel.CRITICAL, SafetyLevel.EMERGENCY]]
    
    def get_emergency_status(self) -> Dict[str, any]:
        """Get emergency status report for critical infrastructure issues."""
        critical_modules = [m for m in self.modules.values() 
                           if m.safety_level in [SafetyLevel.CRITICAL, SafetyLevel.EMERGENCY]]
        
        blocking_issues = [issue for issue in self.critical_issues 
                          if issue.blocking_development]
        
        return {
            "overall_status": "[CRITICAL] CRITICAL INFRASTRUCTURE ISSUES",
            "assessment_date": self.last_assessment,
            "critical_modules": len(critical_modules),
            "blocking_issues": len(blocking_issues),
            "immediate_actions": [
                "DO NOT modify 00_User_Defined_Results until foundation repair",
                "DO NOT create new utility functions until consolidation complete",
                "USE ONLY: 02_Pre_Processing (Meshing, Constraints), 03_Post_Processing analytics"
            ],
            "emergency_workarounds": self._get_emergency_workarounds(),
            "repair_estimate": "1-2 weeks emergency foundation repair"
        }
    
    def get_foundation_repair_roadmap(self) -> Dict[str, any]:
        """Get detailed roadmap for foundation repair."""
        return {
            "phase_1_emergency": {
                "duration": "1-2 weeks",
                "priority": "CRITICAL",
                "tasks": [
                    "Create missing utility modules (array_geometry.py, model_io.py, batch_processing.py)",
                    "Update all 00_User_Defined_Results imports to use centralized utilities",
                    "Remove duplicate function implementations", 
                    "Standardize import patterns across 05_Execution scripts"
                ],
                "success_criteria": "Zero code duplication, all modules use central utilities"
            },
            "phase_2_infrastructure": {
                "duration": "2-4 weeks", 
                "priority": "HIGH",
                "tasks": [
                    "Implement central workflow orchestration",
                    "Create unified error handling system",
                    "Standardize path management across all scripts",
                    "Implement comprehensive testing framework"
                ],
                "success_criteria": "Automated workflows, consistent error handling"
            },
            "phase_3_enhancement": {
                "duration": "4+ weeks",
                "priority": "MEDIUM",
                "tasks": [
                    "Performance optimization for large datasets",
                    "Advanced workflow templates", 
                    "User experience improvements",
                    "Documentation automation"
                ],
                "success_criteria": "Production-ready integrated toolkit"
            }
        }
    
    def _build_status_map(self) -> Dict[str, ModuleStatus]:
        """Build comprehensive status mapping from multi-agent assessment."""
        modules = {}
        
        # 00_User_Defined_Results - CRITICAL STATUS
        modules["00_User_Defined_Results"] = ModuleStatus(
            path="00_User_Defined_Results/",
            safety_level=SafetyLevel.CRITICAL,
            integration_score=25,  # Individual quality high, integration broken
            issues=[
                IntegrationIssue(
                    module="00_User_Defined_Results",
                    issue_type="Foundation Failure", 
                    severity=SafetyLevel.EMERGENCY,
                    description="Contains duplicate utility functions that should be imported from 01_Utility_functions",
                    impact="Maintenance nightmare, inconsistent behavior, testing complexity",
                    workaround="Use existing modules as-is, avoid modifications until repair",
                    repair_estimate="1-2 weeks",
                    blocking_development=True
                ),
                IntegrationIssue(
                    module="00_User_Defined_Results",
                    issue_type="Code Duplication",
                    severity=SafetyLevel.CRITICAL, 
                    description="_side_parameters, _signmap_from_sides, _collect_side_links duplicated in 6+ files",
                    impact="Bug fixes require updates in multiple locations",
                    workaround="Use any single implementation, avoid creating new modules",
                    repair_estimate="1 week",
                    blocking_development=False
                )
            ],
            capabilities=[
                "✅ World-class physics calculations (bending moments, stress analysis)",
                "✅ Production-validated engineering analysis", 
                "✅ Comprehensive OrcaFlex integration",
                "✅ Real-time constraint monitoring"
            ],
            recommendations=[
                "🚨 DO NOT modify until foundation repair complete",
                "✅ Safe to use existing modules for analysis",
                "⚠️ Avoid creating new user-defined results",
                "🔧 Plan consolidation work for utility functions"
            ],
            last_updated="March 7, 2026"
        )
        
        # 01_Utility_functions - CRITICAL STATUS  
        modules["01_Utility_functions"] = ModuleStatus(
            path="01_Utility_functions/",
            safety_level=SafetyLevel.CRITICAL,
            integration_score=40,  # Good individual design, adoption failure
            issues=[
                IntegrationIssue(
                    module="01_Utility_functions",
                    issue_type="Adoption Failure",
                    severity=SafetyLevel.EMERGENCY,
                    description="Utility functions created but NOT USED by other modules",
                    impact="Undermines entire restructuring effort, no centralized utilities", 
                    workaround="Use working utilities (farm_config, case_naming) directly",
                    repair_estimate="2 weeks",
                    blocking_development=True
                ),
                IntegrationIssue(
                    module="01_Utility_functions", 
                    issue_type="Missing Infrastructure",
                    severity=SafetyLevel.CRITICAL,
                    description="Key utility modules not implemented (array_geometry.py, model_io.py, batch_processing.py)",
                    impact="Forces continued code duplication across modules",
                    workaround="Use duplicated functions from 00_User_Defined_Results",
                    repair_estimate="1 week",
                    blocking_development=False
                )
            ],
            capabilities=[
                "✅ Excellent farm_config.py design (⭐⭐⭐⭐⭐)",
                "✅ Very good case_naming.py functionality (⭐⭐⭐⭐⚪)",
                "✅ Good auto_output_folder.py utilities (⭐⭐⭐⭐⚪)",
                "❌ Missing critical array_geometry utilities",
                "❌ Missing model I/O standardization",
                "❌ Missing batch processing utilities"
            ],
            recommendations=[
                "✅ USE: farm_config.py and case_naming.py (working)",
                "🚨 DO NOT create new utilities until adoption fixed",
                "🔧 Priority: Implement missing utility modules",
                "⚠️ Import working utilities only, fix path patterns"
            ],
            last_updated="March 7, 2026"
        )
        
        # 02_Pre_Processing/Meshing - SAFE STATUS
        modules["02_Pre_Processing/Meshing"] = ModuleStatus(
            path="02_Pre_Processing/Meshing/",
            safety_level=SafetyLevel.SAFE,
            integration_score=90,
            issues=[],  # No critical issues
            capabilities=[
                "✅ Production-ready mesh generation (⭐⭐⭐⭐⭐)",
                "✅ Comprehensive floater and array meshes",
                "✅ Complex damping lid configurations", 
                "✅ Excellent documentation and examples",
                "✅ Well-tested with multiple projects"
            ],
            recommendations=[
                "✅ SAFE for all production use",
                "✅ Reference implementation for other modules",
                "✅ Use as template for documentation quality",
                "✅ Excellent performance and reliability"
            ],
            last_updated="March 7, 2026"
        )
        
        # 02_Pre_Processing/Constraint_modeling - SAFE STATUS
        modules["02_Pre_Processing/Constraint_modeling"] = ModuleStatus(
            path="02_Pre_Processing/Constraint model fitting/",
            safety_level=SafetyLevel.SAFE,
            integration_score=95,  # World-class capabilities
            issues=[
                IntegrationIssue(
                    module="02_Pre_Processing/Constraint_modeling",
                    issue_type="Development Completion", 
                    severity=SafetyLevel.CAUTION,
                    description="Mode 13 requires 3DOF integration completion", 
                    impact="Research capabilities limited until completion",
                    workaround="Use Mode 9 for production work (excellent quality)",
                    repair_estimate="4-6 weeks",
                    blocking_development=False
                )
            ],
            capabilities=[
                "🌟 Mode 9: Near-perfect calibration (nRMSE = 0.000020)",
                "✅ World-class constraint modeling capabilities",
                "✅ Production-validated physics implementations",
                "🔧 Mode 13: Advanced 3DOF development (research quality)",
                "✅ Comprehensive validation and benchmarking"
            ],
            recommendations=[
                "✅ SAFE for all production constraint modeling",
                "🌟 Use Mode 9 for critical applications (excellent quality)",
                "🔧 Mode 13 available for research (completion ongoing)",
                "✅ Reference implementation for advanced physics"
            ],
            last_updated="March 7, 2026"
        )
        
        # 03_Post_Processing - SAFE STATUS  
        modules["03_Post_Processing"] = ModuleStatus(
            path="03_Post_Processing/",
            safety_level=SafetyLevel.SAFE,
            integration_score=85,  # Excellent capabilities, optimization needed
            issues=[
                IntegrationIssue(
                    module="03_Post_Processing",
                    issue_type="Performance Optimization",
                    severity=SafetyLevel.CAUTION,
                    description="Large files need vectorization for better performance",
                    impact="Slower processing for large datasets, memory inefficiency",
                    workaround="Use smaller dataset chunks, monitor memory usage",
                    repair_estimate="2-4 weeks", 
                    blocking_development=False
                )
            ],
            capabilities=[
                "🌟 World-class RAO analysis pipeline (⭐⭐⭐⭐⭐)",
                "🌟 Excellent panel pressure consolidation achievement", 
                "✅ Professional visualization and reporting",
                "✅ Dual load analysis methodologies (spring/constraint)",
                "⚠️ Performance optimization needed for large arrays"
            ],
            recommendations=[
                "✅ SAFE for all analytics and visualization work",
                "🌟 Excellent RAO analysis capabilities", 
                "⚠️ Monitor performance with large datasets",
                "✅ Use as reference for visualization quality"
            ],
            last_updated="March 7, 2026"
        )
        
        # 05_Execution - CAUTION STATUS
        modules["05_Execution"] = ModuleStatus(
            path="05_Execution/",
            safety_level=SafetyLevel.CAUTION,
            integration_score=65,  # Good individual scripts, integration gaps
            issues=[
                IntegrationIssue(
                    module="05_Execution",
                    issue_type="Path Management Chaos", 
                    severity=SafetyLevel.CRITICAL,
                    description="15+ different import path patterns across scripts",
                    impact="Import failures, deployment complexity, debugging difficulties",
                    workaround="Use floaterflex_constraint_farm_creator.py pattern (most stable)",
                    repair_estimate="1-2 weeks",
                    blocking_development=False
                ),
                IntegrationIssue(
                    module="05_Execution",
                    issue_type="Manual Coordination Required",
                    severity=SafetyLevel.CAUTION,
                    description="No unified workflow orchestration",
                    impact="Manual multi-stage processes, error-prone coordination",
                    workaround="Follow established example patterns, use configuration utilities",
                    repair_estimate="2-4 weeks",
                    blocking_development=False
                )
            ],
            capabilities=[
                "✅ Excellent individual script quality (⭐⭐⭐⭐⚪)",
                "✅ Good configuration management integration",
                "⚠️ Manual workflow coordination required",
                "✅ Working example templates available",
                "⚠️ Import path management inconsistent"
            ],
            recommendations=[
                "⚠️ CAUTION: Use established working patterns only",
                "✅ Follow floaterflex_constraint_farm_creator.py import pattern",
                "✅ Use farm_config.py and case_naming.py utilities",
                "⚠️ Avoid creating new execution scripts until path patterns fixed"
            ],
            last_updated="March 7, 2026"
        )
        
        return modules
    
    def _identify_critical_issues(self) -> List[IntegrationIssue]:
        """Extract all critical issues for priority tracking."""
        issues = []
        for module_status in self.modules.values():
            issues.extend(module_status.issues)
        return sorted(issues, key=lambda x: (x.severity.value, x.blocking_development))
    
    def _get_emergency_workarounds(self) -> List[str]:
        """Get emergency workarounds for immediate productivity."""
        return [
            "[SAFE] USE SAFE MODULES: 02_Pre_Processing (Meshing, Constraints), 03_Post_Processing",
            "[SAFE] USE WORKING UTILITIES: farm_config.py, case_naming.py from 01_Utility_functions", 
            "[CAUTION] EXECUTION: Follow floaterflex_constraint_farm_creator.py import pattern",
            "[AVOID] AVOID: Modifying 00_User_Defined_Results until foundation repair",
            "[AVOID] AVOID: Creating new utility functions until consolidation complete",
            "[WORKAROUND] WORKAROUND: Use any single implementation of duplicated functions",
            "[SAFE] ANALYSIS: 03_Post_Processing analytics fully functional for production"
        ]

# Quick access functions
def get_status(module_path: str) -> Optional[ModuleStatus]:
    """Quick access function for module status."""
    tracker = IntegrationStatusTracker()
    return tracker.get_status(module_path)

def get_safety_guidance(module_path: str) -> Dict[str, any]:
    """Quick access function for safety guidance."""
    tracker = IntegrationStatusTracker()
    return tracker.get_safety_guidance(module_path)

def get_emergency_status() -> Dict[str, any]:
    """Quick access function for emergency status."""
    tracker = IntegrationStatusTracker()
    return tracker.get_emergency_status()

def list_safe_modules() -> List[ModuleStatus]:
    """Quick access function for safe modules."""
    tracker = IntegrationStatusTracker()
    return tracker.list_safe_modules()

def get_foundation_repair_roadmap() -> Dict[str, any]:
    """Quick access function for repair roadmap."""
    tracker = IntegrationStatusTracker()
    return tracker.get_foundation_repair_roadmap()

if __name__ == "__main__":
    # Test the integration status system
    tracker = IntegrationStatusTracker()
    
    print("=== Final_library Integration Status Test ===\n")
    
    # Emergency status
    emergency = tracker.get_emergency_status()
    print(f"Overall Status: {emergency['overall_status']}")
    print(f"Critical modules: {emergency['critical_modules']}")
    print(f"Blocking issues: {emergency['blocking_issues']}")
    
    print(f"\nImmediate actions:")
    for action in emergency['immediate_actions']:
        print(f"  {action}")
    
    print("\nSafe modules for production:")
    safe_modules = tracker.list_safe_modules()
    for module in safe_modules:
        print(f"  ✅ {module.path} (Score: {module.integration_score}/100)")
    
    print("\nCritical issues requiring attention:")
    critical = tracker.list_critical_issues()
    for issue in critical[:3]:  # Show top 3
        print(f"  🚨 {issue.module}: {issue.issue_type}")
        print(f"     {issue.description}")
    
    print("\nSafety guidance for '00_User_Defined_Results':")
    guidance = tracker.get_safety_guidance("00_User_Defined_Results")
    print(f"  Safe to use: {guidance['safe_to_use']}")
    print(f"  Recommendations: {len(guidance['recommendations'])}")
    print(f"  Warnings: {len(guidance['warnings'])}")