"""
Time History Core Extraction Skill

High-performance OrcaFlex time history extraction with static variable catalogs.
"""

from .core_extractor import (
    TimeHistoryExtractor,
    quick_extract,
    extract_array_motion,
    extract_constraint_forces, 
    extract_line_loads,
    batch_extract_motion,
    batch_extract_constraints
)

from .variable_catalog import (
    get_variables_by_object_type,
    get_common_variables,
    get_extraction_profile,
    validate_variables,
    list_extraction_profiles
)

from .bulk_operations import (
    chunked_extraction,
    array_motion_bulk,
    spatial_extraction_bulk,
    line_tension_all_positions,
    constraint_delta_analysis,
    memory_efficient_extraction,
    profile_based_extraction
)

__version__ = "1.0.0"
__author__ = "Final_library + Claude Code"

# Quick access to main extraction class
Extractor = TimeHistoryExtractor