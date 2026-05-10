"""
Core Time History Extraction Engine

Optimized extraction with lazy loading, caching, and minimal overhead.
Based on analysis of Final_library Post_Processing patterns.
"""

import OrcFxAPI
import numpy as np
import pandas as pd
from pathlib import Path
from functools import lru_cache
from typing import List, Dict, Union, Optional, Tuple

from .variable_catalog import (
    get_variables_by_object_type, 
    get_common_variables,
    get_extraction_profile,
    validate_variables
)


class TimeHistoryExtractor:
    """
    Fast time history extraction with lazy loading and caching.
    Optimized for speed and minimal token usage.
    """
    
    def __init__(self, model_path: Union[str, Path] = None, model: OrcFxAPI.Model = None):
        """Initialize with model path or existing model object."""
        if model is not None:
            self._model = model
            self.model_path = getattr(model, 'modelPath', str(model_path))
        elif model_path is not None:
            self._model = None
            self.model_path = str(model_path)
        else:
            raise ValueError("Either model_path or model must be provided")
        
        self._object_cache = {}
        self._time_cache = {}
    
    @property
    def model(self) -> OrcFxAPI.Model:
        """Lazy load model only when needed."""
        if self._model is None:
            self._model = OrcFxAPI.Model(self.model_path)
        return self._model
    
    @lru_cache(maxsize=16)
    def _get_time_period(self, t_start: float = None, t_end: float = None) -> Tuple[OrcFxAPI.Period, np.ndarray]:
        """Cached time period calculation."""
        if t_start is None:
            t_start = self.model.simulationStartTime
        if t_end is None:
            t_end = self.model.simulationStopTime
        
        period = OrcFxAPI.SpecifiedPeriod(t_start, t_end)
        times = self.model.SampleTimes(period)
        return period, times
    
    @lru_cache(maxsize=64)
    def _get_objects_by_type(self, obj_type: str) -> List:
        """Cached object lookup by type."""
        type_map = {
            'vessel': OrcFxAPI.ObjectType.Vessel,
            'line': OrcFxAPI.ObjectType.Line,
            'constraint': OrcFxAPI.ObjectType.Constraint,
            'buoy': OrcFxAPI.ObjectType.Buoy6D
        }
        
        if obj_type not in type_map:
            return []
        
        return [obj for obj in self.model.objects if obj.type == type_map[obj_type]]
    
    def extract_bulk(self, obj_type: str, variables: List[str], 
                    obj_names: List[str] = None, t_start: float = None, 
                    t_end: float = None, **kwargs) -> pd.DataFrame:
        """
        Core bulk extraction method. 
        Uses GetMultipleTimeHistories for maximum efficiency.
        """
        period, times = self._get_time_period(t_start, t_end)
        df = pd.DataFrame({'Time': times})
        
        # Get objects
        if obj_names is None:
            objects = self._get_objects_by_type(obj_type)
        else:
            objects = []
            for name in obj_names:
                try:
                    objects.append(self.model[name])
                except KeyError:
                    continue
        
        if not objects:
            return df
        
        # Build specifications
        specs = []
        column_names = []
        
        for obj in objects:
            for var in variables:
                # Handle optional spatial specifications
                obj_extra = kwargs.get('obj_extra', None)
                if obj_extra is not None:
                    specs.append(OrcFxAPI.TimeHistorySpecification(obj, var, obj_extra))
                    column_names.append(f"{obj.Name}_{var.replace(' ', '_')}_extra")
                else:
                    specs.append(OrcFxAPI.TimeHistorySpecification(obj, var))
                    column_names.append(f"{obj.Name}_{var.replace(' ', '_')}")
        
        # Bulk extraction
        if specs:
            try:
                values = OrcFxAPI.GetMultipleTimeHistories(specs, period)
                for i, col_name in enumerate(column_names):
                    df[col_name] = values[:, i]
            except Exception as e:
                print(f"Extraction error: {e}")
        
        return df
    
    def extract_profile(self, profile_name: str, obj_names: List[str] = None,
                       t_start: float = None, t_end: float = None) -> pd.DataFrame:
        """Extract using predefined profile for common workflows."""
        profile = get_extraction_profile(profile_name)
        if not profile:
            raise ValueError(f"Unknown profile: {profile_name}")
        
        return self.extract_bulk(
            obj_type=profile['object_type'],
            variables=profile['variables'],
            obj_names=obj_names,
            t_start=t_start,
            t_end=t_end
        )
    
    def quick_vessel_motion(self, vessel_names: List[str] = None, 
                           motion_type: str = 'full') -> pd.DataFrame:
        """Quick vessel motion extraction."""
        if motion_type == 'full':
            variables = get_common_variables('full_motion')
        else:
            variables = get_common_variables('basic_motion')
        
        return self.extract_bulk('vessel', variables, vessel_names)
    
    def quick_constraint_forces(self, constraint_names: List[str] = None,
                               coordinate_system: str = 'global') -> pd.DataFrame:
        """Quick constraint force extraction."""
        if coordinate_system == 'global':
            variables = get_variables_by_object_type('constraint', 'forces_global')
        else:
            variables = get_variables_by_object_type('constraint', 'forces_local')
        
        return self.extract_bulk('constraint', variables, constraint_names)
    
    def quick_line_tensions(self, line_names: List[str] = None,
                           position: str = 'both_ends') -> pd.DataFrame:
        """Quick line tension extraction."""
        variables = get_variables_by_object_type('line', 'tension')
        
        if position == 'end_a':
            return self.extract_bulk('line', variables, line_names, obj_extra=OrcFxAPI.oeEndA)
        elif position == 'end_b':
            return self.extract_bulk('line', variables, line_names, obj_extra=OrcFxAPI.oeEndB)
        else:
            # Both ends
            df_a = self.extract_bulk('line', variables, line_names, obj_extra=OrcFxAPI.oeEndA)
            df_b = self.extract_bulk('line', variables, line_names, obj_extra=OrcFxAPI.oeEndB)
            
            # Merge DataFrames
            for col in df_b.columns:
                if col != 'Time':
                    new_col = col.replace('_extra', '_EndB')
                    df_a[new_col] = df_b[col]
            
            # Rename EndA columns
            df_a.columns = [col.replace('_extra', '_EndA') if col != 'Time' else col for col in df_a.columns]
            return df_a
    
    def extract_peaks(self, data: pd.DataFrame) -> pd.DataFrame:
        """Fast peak extraction using vectorized operations."""
        numeric_cols = data.select_dtypes(include=[np.number]).columns.tolist()
        if 'Time' in numeric_cols:
            numeric_cols.remove('Time')
        
        if not numeric_cols:
            return pd.DataFrame()
        
        # Vectorized peak calculations
        values = data[numeric_cols].values
        results = {
            'Variable': numeric_cols,
            'Max': np.max(values, axis=0),
            'Min': np.min(values, axis=0),
            'Max_Abs': np.max(np.abs(values), axis=0),
            'Range': np.ptp(values, axis=0),  # Peak-to-peak
            'Mean': np.mean(values, axis=0),
            'Std': np.std(values, axis=0)
        }
        
        return pd.DataFrame(results)
    
    def export_csv(self, data: pd.DataFrame, filename: str, 
                  folder: str = ".", separator: str = ';') -> str:
        """Export with minimal overhead."""
        output_path = Path(folder) / filename
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        data.to_csv(output_path, sep=separator, index=False)
        return str(output_path)


# =============================================================================
# CONVENIENCE FUNCTIONS FOR COMMON WORKFLOWS
# =============================================================================

def quick_extract(model_path: str, profile: str, obj_names: List[str] = None,
                 output_folder: str = None) -> str:
    """
    One-line extraction for common workflows.
    
    Args:
        model_path: Path to OrcaFlex simulation
        profile: Extraction profile name  
        obj_names: Specific object names (None for all)
        output_folder: Output folder for CSV
    
    Returns:
        Path to CSV file
    """
    extractor = TimeHistoryExtractor(model_path)
    data = extractor.extract_profile(profile, obj_names)
    
    if output_folder is None:
        output_folder = "."
    
    filename = f"{profile}_extraction.csv"
    return extractor.export_csv(data, filename, output_folder)


def extract_array_motion(model_path: str, vessel_names: List[str] = None,
                        output_folder: str = None) -> str:
    """Quick array motion extraction."""
    return quick_extract(model_path, 'array_motion', vessel_names, output_folder)


def extract_constraint_forces(model_path: str, constraint_names: List[str] = None,
                             output_folder: str = None) -> str:
    """Quick constraint force extraction."""  
    return quick_extract(model_path, 'constraint_analysis', constraint_names, output_folder)


def extract_line_loads(model_path: str, line_names: List[str] = None,
                      output_folder: str = None) -> str:
    """Quick line load extraction."""
    return quick_extract(model_path, 'line_loads', line_names, output_folder)


# =============================================================================
# BATCH PROCESSING FUNCTIONS
# =============================================================================

def batch_extract_motion(model_paths: List[str], vessel_names: List[str] = None,
                        output_folder: str = None) -> List[str]:
    """Batch extract vessel motion from multiple models."""
    results = []
    for i, model_path in enumerate(model_paths):
        try:
            case_name = Path(model_path).stem
            output_file = f"{case_name}_motion.csv"
            
            extractor = TimeHistoryExtractor(model_path)
            data = extractor.quick_vessel_motion(vessel_names)
            path = extractor.export_csv(data, output_file, output_folder or ".")
            results.append(path)
            
        except Exception as e:
            print(f"Error processing {model_path}: {e}")
            results.append(None)
    
    return results


def batch_extract_constraints(model_paths: List[str], constraint_names: List[str] = None,
                             output_folder: str = None) -> List[str]:
    """Batch extract constraint forces from multiple models."""
    results = []
    for model_path in model_paths:
        try:
            case_name = Path(model_path).stem
            output_file = f"{case_name}_constraints.csv"
            
            extractor = TimeHistoryExtractor(model_path)
            data = extractor.quick_constraint_forces(constraint_names)
            path = extractor.export_csv(data, output_file, output_folder or ".")
            results.append(path)
            
        except Exception as e:
            print(f"Error processing {model_path}: {e}")
            results.append(None)
    
    return results