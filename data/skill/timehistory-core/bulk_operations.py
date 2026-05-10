"""
Bulk Operations Module

Advanced bulk extraction patterns with memory optimization and chunking.
Handles large-scale arrays and memory-constrained environments.
"""

import OrcFxAPI
import numpy as np
import pandas as pd
from typing import List, Dict, Tuple, Generator, Optional
from pathlib import Path

from .variable_catalog import get_variables_by_object_type


def chunked_extraction(specs: List[OrcFxAPI.TimeHistorySpecification], 
                      period: OrcFxAPI.Period,
                      chunk_size: int = 50) -> Generator[np.ndarray, None, None]:
    """
    Extract time histories in chunks to manage memory usage.
    
    Args:
        specs: List of TimeHistorySpecification objects
        period: Time period for extraction
        chunk_size: Number of specifications per chunk
        
    Yields:
        Arrays of time history data for each chunk
    """
    for i in range(0, len(specs), chunk_size):
        chunk = specs[i:i+chunk_size]
        try:
            yield OrcFxAPI.GetMultipleTimeHistories(chunk, period)
        except Exception as e:
            print(f"Error in chunk {i//chunk_size}: {e}")
            yield None


def array_motion_bulk(model: OrcFxAPI.Model, vessel_names: List[str],
                     variables: List[str], t_start: float = None, 
                     t_end: float = None) -> pd.DataFrame:
    """
    Optimized bulk extraction for vessel arrays.
    Based on constraint_method_postprocess.py patterns.
    """
    if t_start is None:
        t_start = model.simulationStartTime
    if t_end is None:
        t_end = model.simulationStopTime
    
    period = OrcFxAPI.SpecifiedPeriod(t_start, t_end)
    times = model.SampleTimes(period)
    df = pd.DataFrame({'Time': times})
    
    # Build all specifications at once
    vessels = []
    for name in vessel_names:
        try:
            vessels.append(model[name])
        except KeyError:
            print(f"Warning: Vessel '{name}' not found")
            continue
    
    if not vessels:
        return df
    
    # Create specifications in vessel order
    specs = []
    column_names = []
    
    for vessel in vessels:
        for var in variables:
            specs.append(OrcFxAPI.TimeHistorySpecification(vessel, var))
            column_names.append(f"{vessel.Name}_{var.replace(' ', '_')}")
    
    # Bulk extraction
    try:
        values = OrcFxAPI.GetMultipleTimeHistories(specs, period)
        
        # Add columns in order
        for i, col_name in enumerate(column_names):
            df[col_name] = values[:, i]
            
    except Exception as e:
        print(f"Bulk extraction failed: {e}")
        return df
    
    return df


def spatial_extraction_bulk(model: OrcFxAPI.Model, obj_type: str, obj_names: List[str],
                          variables: List[str], spatial_specs: List,
                          t_start: float = None, t_end: float = None) -> pd.DataFrame:
    """
    Bulk extraction with spatial specifications (vessel positions, arc lengths).
    Based on constraint_method_postprocess.py IC position patterns.
    """
    if t_start is None:
        t_start = model.simulationStartTime
    if t_end is None:
        t_end = model.simulationStopTime
    
    period = OrcFxAPI.SpecifiedPeriod(t_start, t_end)
    times = model.SampleTimes(period)
    df = pd.DataFrame({'Time': times})
    
    # Get objects
    objects = []
    for name in obj_names:
        try:
            objects.append(model[name])
        except KeyError:
            continue
    
    if not objects or not spatial_specs:
        return df
    
    # Build specifications with spatial positions
    specs = []
    column_names = []
    
    for obj, spatial in zip(objects, spatial_specs):
        for var in variables:
            specs.append(OrcFxAPI.TimeHistorySpecification(obj, var, spatial))
            spatial_id = getattr(spatial, 'name', str(spatial))
            column_names.append(f"{obj.Name}_{var.replace(' ', '_')}_{spatial_id}")
    
    # Bulk extraction
    try:
        values = OrcFxAPI.GetMultipleTimeHistories(specs, period)
        
        for i, col_name in enumerate(column_names):
            df[col_name] = values[:, i]
            
    except Exception as e:
        print(f"Spatial extraction failed: {e}")
    
    return df


def line_tension_all_positions(model: OrcFxAPI.Model, line_names: List[str],
                              arc_positions: List[float] = None,
                              t_start: float = None, t_end: float = None) -> pd.DataFrame:
    """
    Extract line tensions at multiple arc length positions.
    Based on line_tension_analyzer.py patterns.
    """
    if arc_positions is None:
        arc_positions = [0.0, 0.5, 1.0]  # Start, middle, end
    
    if t_start is None:
        t_start = model.simulationStartTime
    if t_end is None:
        t_end = model.simulationStopTime
    
    period = OrcFxAPI.SpecifiedPeriod(t_start, t_end)
    times = model.SampleTimes(period)
    df = pd.DataFrame({'Time': times})
    
    # Get line objects
    lines = []
    for name in line_names:
        try:
            lines.append(model[name])
        except KeyError:
            continue
    
    if not lines:
        return df
    
    # Build specifications for all positions
    specs = []
    column_names = []
    
    for line in lines:
        # EndA and EndB
        specs.append(OrcFxAPI.TimeHistorySpecification(line, "Effective tension", OrcFxAPI.oeEndA))
        specs.append(OrcFxAPI.TimeHistorySpecification(line, "Effective tension", OrcFxAPI.oeEndB))
        column_names.extend([f"{line.Name}_Tension_EndA", f"{line.Name}_Tension_EndB"])
        
        # Arc length positions (if line has length)
        try:
            line_length = line.Length[OrcFxAPI.PeriodNum.StaticState]
            for arc_pos in arc_positions:
                arc_length = arc_pos * line_length
                specs.append(OrcFxAPI.TimeHistorySpecification(line, "Effective tension", 
                                                             OrcFxAPI.oeArcLength(arc_length)))
                column_names.append(f"{line.Name}_Tension_Arc_{arc_pos:.1f}")
        except:
            # Skip arc length positions if not available
            continue
    
    # Bulk extraction
    if specs:
        try:
            values = OrcFxAPI.GetMultipleTimeHistories(specs, period)
            
            for i, col_name in enumerate(column_names):
                df[col_name] = values[:, i]
                
        except Exception as e:
            print(f"Line tension extraction failed: {e}")
    
    return df


def constraint_delta_analysis(model: OrcFxAPI.Model, floater_pairs: List[Tuple[str, str]],
                             IC_positions: List[Dict], t_start: float = None, 
                             t_end: float = None) -> pd.DataFrame:
    """
    Extract relative motions between floater pairs for constraint analysis.
    Based on constraint_method_postprocess.py IC_end_positions function.
    """
    if t_start is None:
        t_start = model.simulationStartTime
    if t_end is None:
        t_end = model.simulationStopTime
    
    period = OrcFxAPI.SpecifiedPeriod(t_start, t_end)
    times = model.SampleTimes(period)
    df = pd.DataFrame({'Time': times})
    
    motion_vars = ["X", "Y", "Z", "Rotation 1", "Rotation 2", "Rotation 3"]
    
    for i, (floater1, floater2) in enumerate(floater_pairs):
        try:
            vessel1 = model[floater1]
            vessel2 = model[floater2]
            
            # Get IC positions for this pair
            ic_config = IC_positions[i] if i < len(IC_positions) else {}
            ic_pos1 = ic_config.get('pos1', [0, 0, 0])
            ic_pos2 = ic_config.get('pos2', [0, 0, 0])
            
            # Create vessel position specifications
            pos1_spec = [OrcFxAPI.oeVessel(*ic_pos1)] * len(motion_vars)
            pos2_spec = [OrcFxAPI.oeVessel(*ic_pos2)] * len(motion_vars)
            
            # Build specifications
            specs = []
            specs.extend([OrcFxAPI.TimeHistorySpecification(vessel1, var, pos) 
                         for var, pos in zip(motion_vars, pos1_spec)])
            specs.extend([OrcFxAPI.TimeHistorySpecification(vessel2, var, pos) 
                         for var, pos in zip(motion_vars, pos2_spec)])
            
            # Extract data
            values = OrcFxAPI.GetMultipleTimeHistories(specs, period)
            
            # Calculate deltas
            vessel1_data = values[:, :len(motion_vars)]
            vessel2_data = values[:, len(motion_vars):]
            deltas = vessel1_data - vessel2_data
            
            # Add to DataFrame
            for j, var in enumerate(motion_vars):
                col_name = f"{floater1}_{floater2}_delta_{var.replace(' ', '_')}"
                df[col_name] = deltas[:, j]
                
        except Exception as e:
            print(f"Error processing pair {floater1}-{floater2}: {e}")
            continue
    
    return df


def memory_efficient_extraction(model: OrcFxAPI.Model, obj_type: str,
                              variables: List[str], chunk_size: int = 25,
                              t_start: float = None, t_end: float = None) -> pd.DataFrame:
    """
    Extract all objects of a type with memory management for large arrays.
    """
    if t_start is None:
        t_start = model.simulationStartTime
    if t_end is None:
        t_end = model.simulationStopTime
    
    period = OrcFxAPI.SpecifiedPeriod(t_start, t_end)
    times = model.SampleTimes(period)
    df = pd.DataFrame({'Time': times})
    
    # Get all objects of type
    type_map = {
        'vessel': OrcFxAPI.ObjectType.Vessel,
        'line': OrcFxAPI.ObjectType.Line,
        'constraint': OrcFxAPI.ObjectType.Constraint
    }
    
    if obj_type not in type_map:
        return df
    
    objects = [obj for obj in model.objects if obj.type == type_map[obj_type]]
    
    if not objects:
        return df
    
    # Build all specifications
    all_specs = []
    all_columns = []
    
    for obj in objects:
        for var in variables:
            all_specs.append(OrcFxAPI.TimeHistorySpecification(obj, var))
            all_columns.append(f"{obj.Name}_{var.replace(' ', '_')}")
    
    # Extract in chunks
    col_index = 0
    for chunk_data in chunked_extraction(all_specs, period, chunk_size):
        if chunk_data is not None:
            chunk_cols = min(chunk_size, len(all_columns) - col_index)
            for i in range(chunk_cols):
                df[all_columns[col_index + i]] = chunk_data[:, i]
            col_index += chunk_cols
    
    return df


def profile_based_extraction(model: OrcFxAPI.Model, profile_config: Dict) -> pd.DataFrame:
    """
    Extract based on predefined profile configuration.
    
    Args:
        model: OrcaFlex model
        profile_config: Dictionary with extraction configuration
                       {'obj_type': str, 'variables': list, 'obj_names': list, etc.}
    """
    obj_type = profile_config.get('obj_type')
    variables = profile_config.get('variables', [])
    obj_names = profile_config.get('obj_names')
    t_start = profile_config.get('t_start')
    t_end = profile_config.get('t_end')
    spatial_specs = profile_config.get('spatial_specs')
    
    if not obj_type or not variables:
        return pd.DataFrame()
    
    # Handle spatial specifications
    if spatial_specs:
        return spatial_extraction_bulk(model, obj_type, obj_names, variables, 
                                     spatial_specs, t_start, t_end)
    
    # Standard bulk extraction
    if t_start is None:
        t_start = model.simulationStartTime
    if t_end is None:
        t_end = model.simulationStopTime
    
    period = OrcFxAPI.SpecifiedPeriod(t_start, t_end)
    times = model.SampleTimes(period)
    df = pd.DataFrame({'Time': times})
    
    # Get objects
    if obj_names is None:
        type_map = {
            'vessel': OrcFxAPI.ObjectType.Vessel,
            'line': OrcFxAPI.ObjectType.Line,
            'constraint': OrcFxAPI.ObjectType.Constraint
        }
        objects = [obj for obj in model.objects if obj.type == type_map.get(obj_type)]
    else:
        objects = []
        for name in obj_names:
            try:
                objects.append(model[name])
            except KeyError:
                continue
    
    if not objects:
        return df
    
    # Build specifications
    specs = []
    column_names = []
    
    for obj in objects:
        for var in variables:
            specs.append(OrcFxAPI.TimeHistorySpecification(obj, var))
            column_names.append(f"{obj.Name}_{var.replace(' ', '_')}")
    
    # Extract
    if specs:
        try:
            values = OrcFxAPI.GetMultipleTimeHistories(specs, period)
            for i, col_name in enumerate(column_names):
                df[col_name] = values[:, i]
        except Exception as e:
            print(f"Profile extraction failed: {e}")
    
    return df