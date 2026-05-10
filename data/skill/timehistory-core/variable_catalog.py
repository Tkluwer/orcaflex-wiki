"""
Static Variable Catalog for OrcaFlex Time History Extraction

Fast lookup dictionaries for common OrcaFlex variables by object type.
Updated annually for new OrcaFlex versions - much faster than Excel parsing.

Based on analysis of Final_library Post_Processing modules.
"""

from typing import Dict, List, Set

# =============================================================================
# VESSEL VARIABLES
# =============================================================================

VESSEL_VARIABLES = {
    'motion': [
        'X', 'Y', 'Z',
        'Rotation 1', 'Rotation 2', 'Rotation 3'
    ],
    'dynamics': [
        'Dynamic X', 'Dynamic Y', 'Dynamic Z',
        'Dynamic Rx', 'Dynamic Ry', 'Dynamic Rz'
    ],
    'forces': [
        'Total hydro force X', 'Total hydro force Y', 'Total hydro force Z',
        'Total hydro force Rx', 'Total hydro force Ry', 'Total hydro force Rz'
    ],
    'loads': [
        'Total Hydro Load Lz',
        'Bending moment governing',
        'Bending stress governing',
        'Bending stress incl Mx governing'
    ],
    'structural': [
        'Von Mises Combined Stress',
        'Bending stress incl Mx governing',
        'Total Hydro Load Lz',
        'Torsion moment',
        'Torsion Stress'
    ],
    'acceleration': [
        'Acceleration X', 'Acceleration Y', 'Acceleration Z',
        'Angular acceleration X', 'Angular acceleration Y', 'Angular acceleration Z'
    ]
}

# =============================================================================
# CONSTRAINT VARIABLES
# =============================================================================

CONSTRAINT_VARIABLES = {
    'forces_global': [
        'In-frame connection GX force',
        'In-frame connection GY force', 
        'In-frame connection GZ force'
    ],
    'forces_local': [
        'In-frame connection Lx force',
        'In-frame connection Ly force',
        'In-frame connection Lz force'
    ],
    'moments_global': [
        'In-frame connection GX moment',
        'In-frame connection GY moment',
        'In-frame connection GZ moment'
    ],
    'moments_local': [
        'In-frame connection Lx moment',
        'In-frame connection Ly moment', 
        'In-frame connection Lz moment'
    ],
    'displacements': [
        'In-frame dynamic X',
        'In-frame dynamic Y',
        'In-frame dynamic Z'
    ]
}

# =============================================================================
# LINE VARIABLES
# =============================================================================

LINE_VARIABLES = {
    'tension': [
        'Effective tension',
        'Total tension',
        'Wall tension'
    ],
    'geometry': [
        'Curvature',
        'Declination',
        'Azimuth'
    ],
    'touchdown': [
        'Touchdown X',
        'Touchdown Y',
        'Touchdown Z'
    ],
    'forces': [
        'Shear force X',
        'Shear force Y',
        'Axial force'
    ],
    'moments': [
        'Bending moment X',
        'Bending moment Y',
        'Torque'
    ],
    'stress': [
        'Bending stress',
        'Torsion stress',
        'Von Mises Combined Stress'
    ]
}

# =============================================================================
# BUOY VARIABLES
# =============================================================================

BUOY_VARIABLES = {
    'motion': [
        'X', 'Y', 'Z',
        'Rotation 1', 'Rotation 2', 'Rotation 3'
    ],
    'forces': [
        'Applied force X', 'Applied force Y', 'Applied force Z',
        'Applied moment X', 'Applied moment Y', 'Applied moment Z'
    ]
}

# =============================================================================
# COMMON VARIABLE GROUPS
# =============================================================================

COMMON_GROUPS = {
    'basic_motion': ['X', 'Y', 'Z'],
    'full_motion': ['X', 'Y', 'Z', 'Rotation 1', 'Rotation 2', 'Rotation 3'],
    'constraint_forces': [
        'In-frame connection GX force',
        'In-frame connection GY force', 
        'In-frame connection GZ force'
    ],
    'line_tensions': ['Effective tension'],
    'vessel_loads': ['Total Hydro Load Lz', 'Bending moment governing']
}

# =============================================================================
# FAST LOOKUP FUNCTIONS
# =============================================================================

def get_variables_by_object_type(obj_type: str, category: str = None) -> List[str]:
    """
    Get variables for object type with optional category filter.
    
    Args:
        obj_type: 'vessel', 'constraint', 'line', 'buoy'
        category: Optional category filter
        
    Returns:
        List of variable names
    """
    catalogs = {
        'vessel': VESSEL_VARIABLES,
        'constraint': CONSTRAINT_VARIABLES,
        'line': LINE_VARIABLES,
        'buoy': BUOY_VARIABLES
    }
    
    if obj_type not in catalogs:
        return []
    
    catalog = catalogs[obj_type]
    
    if category is None:
        # Return all variables for object type
        all_vars = []
        for var_list in catalog.values():
            all_vars.extend(var_list)
        return list(set(all_vars))  # Remove duplicates
    
    return catalog.get(category, [])


def get_common_variables(group: str) -> List[str]:
    """Get variables from common groups."""
    return COMMON_GROUPS.get(group, [])


def validate_variables(obj_type: str, variables: List[str]) -> Dict[str, bool]:
    """
    Validate if variables are available for object type.
    
    Returns:
        Dictionary mapping variable names to validity
    """
    available = get_variables_by_object_type(obj_type)
    return {var: var in available for var in variables}


def get_all_object_types() -> List[str]:
    """Get list of supported object types."""
    return ['vessel', 'constraint', 'line', 'buoy']


def get_categories_for_object_type(obj_type: str) -> List[str]:
    """Get available categories for an object type."""
    catalogs = {
        'vessel': VESSEL_VARIABLES,
        'constraint': CONSTRAINT_VARIABLES, 
        'line': LINE_VARIABLES,
        'buoy': BUOY_VARIABLES
    }
    return list(catalogs.get(obj_type, {}).keys())


# =============================================================================
# EXTRACTION PROFILES
# =============================================================================

EXTRACTION_PROFILES = {
    'array_motion': {
        'object_type': 'vessel',
        'variables': COMMON_GROUPS['full_motion'],
        'description': 'Full motion analysis for vessel arrays'
    },
    'constraint_analysis': {
        'object_type': 'constraint', 
        'variables': COMMON_GROUPS['constraint_forces'],
        'description': 'Constraint force analysis'
    },
    'line_loads': {
        'object_type': 'line',
        'variables': COMMON_GROUPS['line_tensions'],
        'description': 'Line tension analysis'
    },
    'equilibrium_check': {
        'object_type': 'vessel',
        'variables': COMMON_GROUPS['basic_motion'],
        'description': 'Basic position analysis for equilibrium'
    },
    'loads_analysis': {
        'object_type': 'vessel',
        'variables': VESSEL_VARIABLES['loads'],
        'description': 'Structural loads and bending analysis'
    },
    'structural_assessment': {
        'object_type': 'vessel',
        'variables': VESSEL_VARIABLES['structural'],
        'description': 'Von Mises stress assessment (5 variables for Case5xx campaigns)'
    },
    'line_touchdown': {
        'object_type': 'line',
        'variables': LINE_VARIABLES['touchdown'],
        'description': 'Touchdown point tracking (X, Y, Z)'
    }
}


def get_extraction_profile(profile_name: str) -> Dict:
    """Get predefined extraction profile."""
    return EXTRACTION_PROFILES.get(profile_name, {})


def list_extraction_profiles() -> List[str]:
    """List available extraction profiles."""
    return list(EXTRACTION_PROFILES.keys())